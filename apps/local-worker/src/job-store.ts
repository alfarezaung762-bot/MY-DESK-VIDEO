import { existsSync, mkdirSync, readdirSync, readFileSync, renameSync, writeFileSync } from "node:fs";
import path from "node:path";
import { RenderJobSchema, type RenderJob } from "@mydesk/contracts";

/**
 * Durable job records under <dataDir>/jobs/<job-id>.json plus an in-memory cache.
 * Job execution is in-memory/sequential; a worker restart marks unfinished jobs failed.
 */
export class JobStore {
  private readonly jobs = new Map<string, RenderJob>();
  private readonly dir: string;

  constructor(dataDir: string) {
    this.dir = path.join(dataDir, "jobs");
    mkdirSync(this.dir, { recursive: true });
    this.load();
  }

  private load(): void {
    if (!existsSync(this.dir)) return;
    for (const entry of readdirSync(this.dir)) {
      if (!entry.endsWith(".json")) continue;
      try {
        const job = RenderJobSchema.parse(JSON.parse(readFileSync(path.join(this.dir, entry), "utf8")));
        this.jobs.set(job.id, job);
      } catch {
        // Abaikan job JSON yang rusak; jangan jatuhkan worker.
      }
    }
  }

  save(job: RenderJob): RenderJob {
    const parsed = RenderJobSchema.parse(job);
    this.jobs.set(parsed.id, parsed);
    const file = path.join(this.dir, `${parsed.id}.json`);
    const temp = `${file}.${process.pid}.tmp`;
    writeFileSync(temp, `${JSON.stringify(parsed, null, 2)}\n`, "utf8");
    renameSync(temp, file);
    return structuredClone(parsed);
  }

  get(id: string): RenderJob | null {
    const job = this.jobs.get(id);
    return job ? structuredClone(job) : null;
  }

  listByProject(projectId: string): RenderJob[] {
    return [...this.jobs.values()]
      .filter((job) => job.projectId === projectId)
      .sort((a, b) => b.createdAt.localeCompare(a.createdAt))
      .map((job) => structuredClone(job));
  }

  /** Jobs left queued/running by a previous process cannot resume automatically. */
  recoverInterrupted(): void {
    for (const job of this.jobs.values()) {
      if (job.status === "queued" || job.status === "running") {
        this.save({
          ...job,
          status: "failed",
          finishedAt: new Date().toISOString(),
          error: "Worker berhenti sebelum job selesai. Jalankan ulang render.",
        });
      }
    }
  }
}
