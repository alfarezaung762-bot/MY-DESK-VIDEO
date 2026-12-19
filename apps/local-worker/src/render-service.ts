import { spawn, type ChildProcess } from "node:child_process";
import { randomBytes } from "node:crypto";
import { existsSync, mkdirSync, writeFileSync } from "node:fs";
import path from "node:path";
import { getEngine, resolveCatalog } from "@mydesk/catalog-resolver";
import { RenderJobSchema, type Project, type RenderJob } from "@mydesk/contracts";
import { buildQaReport } from "@mydesk/media-qa";
import type { ProjectStore } from "@mydesk/project-core";
import type { JobStore } from "./job-store";

export const SMOKE_EXPECTED = {
  width: 720,
  height: 1280,
  fps: 30,
  durationSec: 5,
  toleranceSec: 0.35,
} as const;

const RENDER_TIMEOUT_MS = 8 * 60 * 1000;
const MAX_LOG_CHARS = 16000;

interface CommandResult {
  code: number | null;
  timedOut: boolean;
}

function killProcessTree(pid: number | undefined): void {
  if (!pid) return;
  if (process.platform === "win32") {
    try {
      spawn("taskkill", ["/pid", String(pid), "/T", "/F"], { windowsHide: true, stdio: "ignore" });
    } catch {
      // Biarkan timeout proses induk menangani.
    }
    return;
  }
  try {
    process.kill(pid, "SIGKILL");
  } catch {
    // Proses mungkin sudah berhenti.
  }
}

function runShellCommand(
  commandLine: string,
  cwd: string,
  onOutput: (chunk: string) => void,
  timeoutMs: number = RENDER_TIMEOUT_MS,
): Promise<CommandResult> {
  return new Promise((resolve) => {
    const child: ChildProcess = spawn(commandLine, {
      cwd,
      shell: true,
      windowsHide: true,
      env: {
        ...process.env,
        HYPERFRAMES_NO_TELEMETRY: "1",
        DO_NOT_TRACK: "1",
        CI: "1",
        FORCE_COLOR: "0",
        NO_COLOR: "1",
      },
    });

    let settled = false;
    let timedOut = false;

    const finish = (code: number | null) => {
      if (settled) return;
      settled = true;
      clearTimeout(timer);
      resolve({ code, timedOut });
    };

    const timer = setTimeout(() => {
      timedOut = true;
      onOutput(`\n[worker] Render melewati batas waktu ${Math.round(timeoutMs / 1000)} detik; menghentikan proses...\n`);
      killProcessTree(child.pid);
      setTimeout(() => finish(null), 4000);
    }, timeoutMs);

    child.stdout?.on("data", (data: Buffer) => onOutput(data.toString("utf8")));
    child.stderr?.on("data", (data: Buffer) => onOutput(data.toString("utf8")));
    child.on("error", (error) => {
      onOutput(`\n[worker] Gagal menjalankan proses: ${error.message}\n`);
      finish(null);
    });
    child.on("close", (code) => finish(code));
  });
}

/**
 * Sequential render queue. Only allowlisted engines and the pinned runtime
 * `render:smoke` npm script are invoked; callers cannot pass shell commands.
 */
export class RenderService {
  private readonly queue: string[] = [];
  private draining = false;
  private readonly repoRoot: string;
  private readonly jobs: JobStore;
  private readonly store: ProjectStore;

  constructor(options: { repoRoot: string; jobs: JobStore; store: ProjectStore }) {
    this.repoRoot = options.repoRoot;
    this.jobs = options.jobs;
    this.store = options.store;
  }

  enqueue(project: Project): RenderJob {
    if (project.engine !== "hyperframes" && project.engine !== "remotion") {
      throw new Error(`Engine ${project.engine} belum mendukung render smoke.`);
    }
    const catalog = resolveCatalog(this.repoRoot);
    const engine = getEngine(catalog, project.engine);
    if (!engine?.runtimeReady) {
      throw new Error(`Runtime ${project.engine} belum siap: ${engine?.runtimeNote ?? "engine tidak dikenal"}.`);
    }

    const job = RenderJobSchema.parse({
      id: `smoke-${Date.now().toString(36)}-${randomBytes(3).toString("hex")}`,
      projectId: project.id,
      engine: project.engine,
      styleId: project.styleId,
      mode: "smoke",
      status: "queued",
      createdAt: new Date().toISOString(),
      startedAt: null,
      finishedAt: null,
      outputFile: null,
      outputUrl: null,
      contactSheetUrl: null,
      qa: null,
      error: null,
      logs: "",
    });
    this.jobs.save(job);
    this.queue.push(job.id);
    setImmediate(() => void this.drain());
    return job;
  }

  private async drain(): Promise<void> {
    if (this.draining) return;
    this.draining = true;
    try {
      while (this.queue.length > 0) {
        const id = this.queue.shift();
        if (id) await this.process(id);
      }
    } finally {
      this.draining = false;
      if (this.queue.length > 0) setImmediate(() => void this.drain());
    }
  }

  private async process(jobId: string): Promise<void> {
    const job = this.jobs.get(jobId);
    if (!job) return;

    let logs = "Menjalankan render smoke...\n";
    const appendLog = (chunk: string) => {
      logs = (logs + chunk).slice(-MAX_LOG_CHARS);
    };

    const runningJob = this.jobs.save({
      ...job,
      status: "running",
      startedAt: new Date().toISOString(),
      logs,
    });

    try {
      const project = this.store.getProject(job.projectId);
      const catalog = resolveCatalog(this.repoRoot);
      const engine = getEngine(catalog, job.engine);
      if (!engine?.runtimeReady) {
        throw new Error(`Runtime ${job.engine} belum siap: ${engine?.runtimeNote ?? "engine tidak dikenal"}.`);
      }

      const runtimeDir = path.join(this.repoRoot, engine.runtimeDir);
      const projectDir = this.store.projectDir(project.id);
      const rendersDir = path.join(projectDir, "renders");
      mkdirSync(rendersDir, { recursive: true });

      const outputFile = `smoke-${job.engine}-${job.id}.mp4`;
      const outputPath = path.join(rendersDir, outputFile);
      const commandLine = `npm run render:smoke -- --output "${outputPath}"`;

      const result = await runShellCommand(commandLine, runtimeDir, appendLog);
      appendLog(`\n[worker] Proses selesai (kode ${result.code ?? "null"}${result.timedOut ? ", timeout" : ""}).\n`);

      if (result.timedOut) {
        throw new Error(`Render melewati batas waktu ${Math.round(RENDER_TIMEOUT_MS / 1000)} detik.`);
      }
      if (result.code !== 0) {
        throw new Error(`Render gagal (exit code ${result.code ?? "tidak diketahui"}).`);
      }
      if (!existsSync(outputPath)) {
        throw new Error("Render selesai tetapi file output tidak ditemukan.");
      }

      const qaResult = await buildQaReport(outputPath, rendersDir, {
        contactSheetName: `contact-sheet-${job.id}.png`,
      });
      const probe = qaResult.report.probe;
      const warnings = [...qaResult.report.warnings];
      if (probe.width !== SMOKE_EXPECTED.width || probe.height !== SMOKE_EXPECTED.height) {
        warnings.push(
          `Resolusi ${probe.width ?? "?"}x${probe.height ?? "?"} di luar ekspektasi smoke ${SMOKE_EXPECTED.width}x${SMOKE_EXPECTED.height}.`,
        );
      }
      if (probe.fps === null || Math.abs(probe.fps - SMOKE_EXPECTED.fps) > 0.05) {
        warnings.push(`FPS ${probe.fps ?? "?"} di luar ekspektasi smoke ${SMOKE_EXPECTED.fps}.`);
      }
      if (
        probe.durationSec === null ||
        Math.abs(probe.durationSec - SMOKE_EXPECTED.durationSec) > SMOKE_EXPECTED.toleranceSec
      ) {
        warnings.push(
          `Durasi ${probe.durationSec ?? "?"} dtk di luar ekspektasi smoke ±${SMOKE_EXPECTED.durationSec} dtk.`,
        );
      }
      const qa = { ...qaResult.report, warnings };

      try {
        writeFileSync(
          path.join(projectDir, "reports", `smoke-${job.id}.json`),
          `${JSON.stringify({ jobId: job.id, projectId: project.id, engine: job.engine, ...qa }, null, 2)}\n`,
          "utf8",
        );
      } catch {
        // Laporan JSON tambahan; kegagalan menulisnya tidak menggagalkan render.
      }

      const encodedProject = encodeURIComponent(project.id);
      const outputUrl = `/api/projects/${encodedProject}/renders/${encodeURIComponent(outputFile)}`;
      const contactSheetUrl = qa.contactSheet
        ? `/api/projects/${encodedProject}/renders/${encodeURIComponent(qa.contactSheet)}`
        : null;

      this.jobs.save({
        ...runningJob,
        status: "succeeded",
        finishedAt: new Date().toISOString(),
        outputFile,
        outputUrl,
        contactSheetUrl,
        qa,
        error: null,
        logs,
      });
    } catch (error) {
      const message = error instanceof Error ? error.message : String(error);
      appendLog(`\n[worker] GAGAL: ${message}\n`);
      this.jobs.save({
        ...runningJob,
        status: "failed",
        finishedAt: new Date().toISOString(),
        error: message,
        logs,
      });
    }
  }
}
