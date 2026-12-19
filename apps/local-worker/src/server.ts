import { randomBytes } from "node:crypto";
import {
  createReadStream,
  existsSync,
  mkdirSync,
  renameSync,
  rmSync,
  statSync,
  writeFileSync,
} from "node:fs";
import { createServer, type IncomingMessage, type Server, type ServerResponse } from "node:http";
import path from "node:path";
import { getDefaultRepoRoot, isCombinationEnabled, resolveCatalog } from "@mydesk/catalog-resolver";
import {
  AudioAssetSchema,
  CreateProjectInputSchema,
  CreateRevisionInputSchema,
  ProjectDetailSchema,
  UpdateProjectInputSchema,
  UpdateRevisionInputSchema,
  type HealthResponse,
  type RenderJob,
} from "@mydesk/contracts";
import { ffmpegCommand, ffprobeCommand, getToolVersion, probeMedia } from "@mydesk/media-qa";
import {
  InvalidProjectIdError,
  ProjectDataError,
  ProjectNotFoundError,
  ProjectStore,
  RevisionNotFoundError,
} from "@mydesk/project-core";
import { JobStore } from "./job-store";
import { RenderService } from "./render-service";

const WORKER_VERSION = "0.1.0";
const MAX_JSON_BYTES = 1024 * 1024;
const MAX_AUDIO_BYTES = 50 * 1024 * 1024;
const DEFAULT_ALLOWED_ORIGINS = "http://localhost:3000,http://127.0.0.1:3000";

const AUDIO_MIME_BY_EXT: Record<string, string> = {
  ".wav": "audio/wav",
  ".mp3": "audio/mpeg",
  ".m4a": "audio/mp4",
  ".aac": "audio/aac",
  ".ogg": "audio/ogg",
  ".flac": "audio/flac",
  ".webm": "audio/webm",
};

const RENDER_MIME_BY_EXT: Record<string, string> = {
  ".mp4": "video/mp4",
  ".webm": "video/webm",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".json": "application/json; charset=utf-8",
};

const RENDER_FILE_PATTERN = /^[A-Za-z0-9][A-Za-z0-9._-]{0,120}$/;

class HttpError extends Error {
  readonly status: number;
  constructor(status: number, message: string) {
    super(message);
    this.name = "HttpError";
    this.status = status;
  }
}

export interface WorkerOptions {
  dataDir?: string;
  repoRoot?: string;
  allowedOrigins?: string[];
  env?: NodeJS.ProcessEnv;
}

export interface WorkerHandle {
  server: Server;
  info: {
    dataDir: string;
    repoRoot: string;
    allowedOrigins: string[];
  };
}

function sendJson(res: ServerResponse, status: number, payload: unknown): void {
  const body = JSON.stringify(payload);
  res.writeHead(status, {
    "Content-Type": "application/json; charset=utf-8",
    "Content-Length": Buffer.byteLength(body),
    "Cache-Control": "no-store",
  });
  res.end(body);
}

function sendError(
  res: ServerResponse,
  status: number,
  error: string,
  issues?: Array<{ path: string; message: string }>,
): void {
  sendJson(res, status, issues ? { error, issues } : { error });
}

function zodIssues(error: unknown): Array<{ path: string; message: string }> | null {
  if (typeof error === "object" && error !== null && "issues" in error) {
    const issues = (error as { issues?: Array<{ path?: PropertyKey[]; message?: string }> }).issues;
    if (
      Array.isArray(issues) &&
      issues.every((issue) => typeof issue === "object" && issue !== null && "message" in issue)
    ) {
      return issues.map((issue) => ({
        path: (issue.path ?? []).map(String).join("."),
        message: issue.message ?? "tidak valid",
      }));
    }
  }
  return null;
}

function readBody(req: IncomingMessage, limitBytes: number): Promise<Buffer> {
  return new Promise((resolve, reject) => {
    const chunks: Buffer[] = [];
    let total = 0;
    let settled = false;

    const fail = (error: Error) => {
      if (settled) return;
      settled = true;
      reject(error);
    };

    req.on("data", (chunk: Buffer) => {
      if (settled) return;
      total += chunk.length;
      if (total > limitBytes) {
        req.pause();
        fail(new HttpError(413, `Payload melebihi batas ${Math.round(limitBytes / (1024 * 1024))} MB.`));
        return;
      }
      chunks.push(chunk);
    });
    req.on("end", () => {
      if (settled) return;
      settled = true;
      resolve(Buffer.concat(chunks));
    });
    req.on("error", (error) => fail(error instanceof Error ? error : new Error(String(error))));
  });
}

async function readJson(req: IncomingMessage): Promise<unknown> {
  const body = await readBody(req, MAX_JSON_BYTES);
  if (body.length === 0) return {};
  try {
    return JSON.parse(body.toString("utf8")) as unknown;
  } catch {
    throw new HttpError(400, "Body JSON tidak valid.");
  }
}

function serveFile(req: IncomingMessage, res: ServerResponse, filePath: string, contentType: string): void {
  const stats = statSync(filePath);
  res.setHeader("Accept-Ranges", "bytes");
  res.setHeader("Cache-Control", "no-store");
  res.setHeader("Content-Type", contentType);
  res.setHeader("X-Content-Type-Options", "nosniff");

  const range = req.headers.range;
  if (range) {
    const match = /^bytes=(\d*)-(\d*)$/.exec(range);
    if (match) {
      const [, startRaw = "", endRaw = ""] = match;
      let start: number;
      let end: number;
      if (startRaw === "" && endRaw !== "") {
        const suffixLength = Number(endRaw);
        start = Math.max(0, stats.size - suffixLength);
        end = stats.size - 1;
      } else {
        start = Number(startRaw);
        end = endRaw === "" ? stats.size - 1 : Math.min(Number(endRaw), stats.size - 1);
      }
      if (!Number.isFinite(start) || !Number.isFinite(end) || start > end || start >= stats.size) {
        res.writeHead(416, { "Content-Range": `bytes */${stats.size}` });
        res.end();
        return;
      }
      res.writeHead(206, {
        "Content-Range": `bytes ${start}-${end}/${stats.size}`,
        "Content-Length": end - start + 1,
      });
      if (req.method === "HEAD") {
        res.end();
        return;
      }
      createReadStream(filePath, { start, end }).pipe(res);
      return;
    }
  }

  res.writeHead(200, { "Content-Length": stats.size });
  if (req.method === "HEAD") {
    res.end();
    return;
  }
  createReadStream(filePath).pipe(res);
}

function audioFilePath(projectDir: string, filename: string): string {
  return path.join(projectDir, "media", path.basename(filename));
}

function removeFileQuietly(filePath: string): void {
  try {
    rmSync(filePath, { force: true });
  } catch {
    // File mungkin sudah tidak ada atau sedang dipakai; bukan alasan menggagalkan request.
  }
}

export function createWorker(options: WorkerOptions = {}): WorkerHandle {
  const env = options.env ?? process.env;
  const repoRoot = options.repoRoot ?? getDefaultRepoRoot();
  const allowedOrigins = (
    options.allowedOrigins ??
    (env.MOTION_DESK_UI_ORIGINS?.trim() || DEFAULT_ALLOWED_ORIGINS).split(",")
  )
    .map((origin) => origin.trim())
    .filter(Boolean);
  const allowedOriginSet = new Set(allowedOrigins);

  const store = new ProjectStore(options.dataDir ? { dataDir: options.dataDir } : {});
  store.ensureRoot();
  const jobStore = new JobStore(store.dataDir);
  jobStore.recoverInterrupted();
  const renderService = new RenderService({ repoRoot, jobs: jobStore, store });

  async function toolStatus(name: string, command: string): Promise<HealthResponse["tools"]["ffmpeg"]> {
    const line = await getToolVersion(command, ["-version"]);
    const version = line?.match(/version\s+(\S+)/i)?.[1] ?? line;
    return { name, available: line !== null, version: version ?? null };
  }

  function getProjectDetail(id: string) {
    const project = store.getProject(id);
    const revisions = store.listRevisions(id);
    const jobs = jobStore.listByProject(id);
    return ProjectDetailSchema.parse({ project, revisions, jobs });
  }

  async function handleAudioUpload(
    req: IncomingMessage,
    res: ServerResponse,
    projectId: string,
    url: URL,
  ): Promise<void> {
    const project = store.getProject(projectId);
    const rawName = url.searchParams.get("filename") ?? "";
    const baseOriginal = path.basename(rawName.replace(/\\/g, "/")).slice(0, 120);
    const ext = path.extname(baseOriginal).toLowerCase();
    const mimeType = AUDIO_MIME_BY_EXT[ext];
    if (!mimeType) {
      throw new HttpError(
        415,
        "Format audio tidak didukung. Gunakan WAV, MP3, M4A, AAC, OGG, FLAC, atau WebM.",
      );
    }
    const declaredType = (req.headers["content-type"] ?? "").split(";")[0]?.trim().toLowerCase() ?? "";
    if (
      declaredType &&
      !declaredType.startsWith("audio/") &&
      declaredType !== "application/octet-stream"
    ) {
      throw new HttpError(415, "Content-Type harus audio/* atau application/octet-stream.");
    }

    const body = await readBody(req, MAX_AUDIO_BYTES);
    if (body.length === 0) throw new HttpError(400, "File audio kosong.");

    const projectDir = store.projectDir(projectId);
    const mediaDir = path.join(projectDir, "media");
    mkdirSync(mediaDir, { recursive: true });

    const stemRaw = baseOriginal.slice(0, baseOriginal.length - ext.length) || "audio";
    const stem =
      stemRaw
        .replace(/[^a-zA-Z0-9._-]/g, "_")
        .replace(/^\.+/, "")
        .slice(0, 60) || "audio";
    const finalName = `${stem}${ext}`;
    const tempName = `upload-${randomBytes(6).toString("hex")}${ext}`;
    const tempPath = path.join(mediaDir, tempName);
    const finalPath = path.join(mediaDir, finalName);
    writeFileSync(tempPath, body);

    let probe;
    try {
      probe = await probeMedia(tempPath);
    } catch {
      removeFileQuietly(tempPath);
      throw new HttpError(422, "File tidak dapat dibaca sebagai audio (ffprobe gagal).");
    }
    if (!probe.audioCodec) {
      removeFileQuietly(tempPath);
      throw new HttpError(422, "File tidak memiliki stream audio.");
    }

    const oldFilename = project.audio?.filename ?? null;
    if (existsSync(finalPath)) removeFileQuietly(finalPath);
    renameSync(tempPath, finalPath);
    if (oldFilename && oldFilename !== finalName) {
      removeFileQuietly(audioFilePath(projectDir, oldFilename));
    }

    const asset = AudioAssetSchema.parse({
      filename: finalName,
      originalName: baseOriginal || finalName,
      mimeType,
      sizeBytes: body.length,
      durationSec: probe.durationSec,
      uploadedAt: new Date().toISOString(),
    });
    store.setAudio(projectId, asset);
    const updated = store.updateProject(projectId, { audioMode: "user-recording" });
    sendJson(res, 201, { project: updated, audio: updated.audio });
  }

  async function handleRequest(req: IncomingMessage, res: ServerResponse): Promise<void> {
    const method = req.method ?? "GET";
    const origin = req.headers.origin;

    if (origin && !allowedOriginSet.has(origin)) {
      res.setHeader("Vary", "Origin");
      sendError(res, 403, "Origin tidak diizinkan memanggil worker lokal.");
      return;
    }
    if (origin) {
      res.setHeader("Access-Control-Allow-Origin", origin);
      res.setHeader("Vary", "Origin");
      res.setHeader("Access-Control-Expose-Headers", "Content-Range, Content-Length, Accept-Ranges");
    }
    if (method === "OPTIONS") {
      res.setHeader("Access-Control-Allow-Methods", "GET, HEAD, POST, PATCH, DELETE, OPTIONS");
      res.setHeader("Access-Control-Allow-Headers", "Content-Type");
      res.setHeader("Access-Control-Max-Age", "600");
      res.writeHead(204);
      res.end();
      return;
    }

    let url: URL;
    try {
      url = new URL(req.url ?? "/", "http://127.0.0.1");
    } catch {
      throw new HttpError(400, "URL tidak valid.");
    }
    let segments: string[];
    try {
      segments = url.pathname
        .split("/")
        .filter(Boolean)
        .map((part) => decodeURIComponent(part));
    } catch {
      throw new HttpError(400, "Path tidak valid.");
    }

    // GET /health
    if (method === "GET" && segments.length === 1 && segments[0] === "health") {
      const [ffmpeg, ffprobe] = await Promise.all([
        toolStatus("ffmpeg", ffmpegCommand()),
        toolStatus("ffprobe", ffprobeCommand()),
      ]);
      const catalog = resolveCatalog(repoRoot);
      const health: HealthResponse = {
        ok: true,
        service: "motion-desk-local-worker",
        version: WORKER_VERSION,
        time: new Date().toISOString(),
        uptimeSec: Math.round(process.uptime()),
        dataDir: store.dataDir,
        tools: { ffmpeg, ffprobe },
        runtimes: catalog.engines.map((engine) => ({ engine: engine.id, ready: engine.runtimeReady })),
      };
      sendJson(res, 200, health);
      return;
    }

    // GET /api/catalog
    if (method === "GET" && segments.length === 2 && segments[0] === "api" && segments[1] === "catalog") {
      sendJson(res, 200, resolveCatalog(repoRoot));
      return;
    }

    if (segments[0] === "api" && segments[1] === "projects") {
      const projectId = segments[2];

      // /api/projects
      if (!projectId && segments.length === 2) {
        if (method === "GET" || method === "HEAD") {
          sendJson(res, 200, { projects: store.listProjects() });
          return;
        }
        if (method === "POST") {
          const catalog = resolveCatalog(repoRoot);
          const input = CreateProjectInputSchema.parse(await readJson(req));
          const style = catalog.styles.find((item) => item.id === input.styleId);
          if (!style) throw new HttpError(400, `Style tidak dikenal: ${input.styleId}`);
          if (!style.available) {
            throw new HttpError(409, `Style "${style.name}" belum tersedia (status kandidat/opsional).`);
          }
          if (!isCombinationEnabled(catalog, input.styleId, input.engine)) {
            throw new HttpError(
              409,
              `Engine "${input.engine}" tidak diaktifkan untuk style "${style.name}".`,
            );
          }
          const project = store.createProject(input);
          sendJson(res, 201, { project });
          return;
        }
      }

      if (projectId) {
        // /api/projects/:id
        if (segments.length === 3) {
          if (method === "GET" || method === "HEAD") {
            sendJson(res, 200, getProjectDetail(projectId));
            return;
          }
          if (method === "PATCH") {
            const existing = store.getProject(projectId);
            const patch = UpdateProjectInputSchema.parse(await readJson(req));
            const nextStyleId = patch.styleId ?? existing.styleId;
            const nextEngine = patch.engine ?? existing.engine;
            if (patch.styleId !== undefined || patch.engine !== undefined) {
              const catalog = resolveCatalog(repoRoot);
              const style = catalog.styles.find((item) => item.id === nextStyleId);
              if (!style) throw new HttpError(400, `Style tidak dikenal: ${nextStyleId}`);
              if (!isCombinationEnabled(catalog, nextStyleId, nextEngine)) {
                throw new HttpError(
                  409,
                  `Kombinasi style "${style.name}" + engine "${nextEngine}" tidak diizinkan.`,
                );
              }
            }
            let project = store.updateProject(projectId, patch);
            if (patch.audioMode === "none" && project.audio) {
              removeFileQuietly(audioFilePath(store.projectDir(projectId), project.audio.filename));
              project = store.setAudio(projectId, null);
            }
            sendJson(res, 200, { project });
            return;
          }
        }

        // /api/projects/:id/audio
        if (segments.length === 4 && segments[3] === "audio") {
          if (method === "POST") {
            await handleAudioUpload(req, res, projectId, url);
            return;
          }
          if (method === "GET" || method === "HEAD") {
            const project = store.getProject(projectId);
            if (!project.audio) throw new HttpError(404, "Proyek belum memiliki audio.");
            const filePath = audioFilePath(store.projectDir(projectId), project.audio.filename);
            if (!existsSync(filePath)) throw new HttpError(404, "File audio tidak ditemukan di folder proyek.");
            serveFile(req, res, filePath, project.audio.mimeType);
            return;
          }
          if (method === "DELETE") {
            const project = store.getProject(projectId);
            if (project.audio) {
              removeFileQuietly(audioFilePath(store.projectDir(projectId), project.audio.filename));
              store.setAudio(projectId, null);
            }
            const updated =
              project.audioMode === "user-recording"
                ? store.updateProject(projectId, { audioMode: "none" })
                : store.getProject(projectId);
            sendJson(res, 200, { project: updated });
            return;
          }
        }

        // /api/projects/:id/revisions
        if (segments.length === 4 && segments[3] === "revisions" && method === "POST") {
          const input = CreateRevisionInputSchema.parse(await readJson(req));
          store.getProject(projectId);
          const revision = store.addRevision(projectId, input);
          sendJson(res, 201, { revision });
          return;
        }

        // /api/projects/:id/revisions/:revisionId
        if (segments.length === 5 && segments[3] === "revisions" && segments[4]) {
          const revisionId = segments[4];
          if (method === "PATCH") {
            const patch = UpdateRevisionInputSchema.parse(await readJson(req));
            const revision = store.updateRevision(projectId, revisionId, patch);
            sendJson(res, 200, { revision });
            return;
          }
          if (method === "DELETE") {
            store.deleteRevision(projectId, revisionId);
            sendJson(res, 200, { ok: true });
            return;
          }
        }

        // /api/projects/:id/render
        if (segments.length === 4 && segments[3] === "render" && method === "POST") {
          const project = store.getProject(projectId);
          if (project.engine !== "hyperframes" && project.engine !== "remotion") {
            throw new HttpError(409, `Engine ${project.engine} belum mendukung render smoke.`);
          }
          const activeJob = jobStore
            .listByProject(projectId)
            .some((job) => job.status === "queued" || job.status === "running");
          if (activeJob) {
            throw new HttpError(409, "Masih ada render yang berjalan untuk proyek ini.");
          }
          const catalog = resolveCatalog(repoRoot);
          const engine = catalog.engines.find((item) => item.id === project.engine);
          if (!engine?.runtimeReady) {
            throw new HttpError(
              409,
              `Runtime ${project.engine} belum siap: ${engine?.runtimeNote ?? "engine tidak dikenal"}.`,
            );
          }
          if (!isCombinationEnabled(catalog, project.styleId, project.engine)) {
            throw new HttpError(409, "Kombinasi style dan engine proyek ini tidak diizinkan.");
          }
          const job: RenderJob = renderService.enqueue(project);
          sendJson(res, 202, { job });
          return;
        }

        // /api/projects/:id/renders/:filename
        if (
          segments.length === 5 &&
          segments[3] === "renders" &&
          segments[4] &&
          (method === "GET" || method === "HEAD")
        ) {
          const filename = segments[4];
          if (!RENDER_FILE_PATTERN.test(filename) || filename.includes("..")) {
            throw new HttpError(400, "Nama file render tidak valid.");
          }
          const mimeType = RENDER_MIME_BY_EXT[path.extname(filename).toLowerCase()];
          if (!mimeType) throw new HttpError(415, "Tipe file render tidak didukung.");
          const projectDir = store.projectDir(projectId);
          const filePath = path.join(projectDir, "renders", filename);
          if (!existsSync(filePath)) throw new HttpError(404, "File render tidak ditemukan.");
          serveFile(req, res, filePath, mimeType);
          return;
        }
      }
    }

    // GET /api/jobs/:jobId
    if (
      segments[0] === "api" &&
      segments[1] === "jobs" &&
      segments.length === 3 &&
      segments[2] &&
      (method === "GET" || method === "HEAD")
    ) {
      const job = jobStore.get(segments[2]);
      if (!job) throw new HttpError(404, "Job render tidak ditemukan.");
      sendJson(res, 200, { job });
      return;
    }

    throw new HttpError(404, "Endpoint tidak ditemukan.");
  }

  const server = createServer((req, res) => {
    handleRequest(req, res).catch((error: unknown) => {
      if (res.headersSent) {
        res.destroy();
        return;
      }
      const issues = zodIssues(error);
      if (issues) {
        sendError(res, 400, "Validasi gagal.", issues);
        return;
      }
      if (error instanceof HttpError) {
        sendError(res, error.status, error.message);
        return;
      }
      if (error instanceof ProjectNotFoundError || error instanceof RevisionNotFoundError) {
        sendError(res, 404, error.message);
        return;
      }
      if (error instanceof InvalidProjectIdError) {
        sendError(res, 400, error.message);
        return;
      }
      if (error instanceof ProjectDataError) {
        sendError(res, 500, error.message);
        return;
      }
      console.error("[local-worker] unhandled error:", error);
      sendError(res, 500, "Terjadi kesalahan internal pada worker.");
    });
  });

  return {
    server,
    info: {
      dataDir: store.dataDir,
      repoRoot,
      allowedOrigins,
    },
  };
}
