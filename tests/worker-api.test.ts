import { mkdtempSync, rmSync } from "node:fs";
import type { AddressInfo } from "node:net";
import os from "node:os";
import path from "node:path";
import { afterAll, beforeAll, describe, expect, it } from "vitest";
import type { Project, ProjectDetail, RenderJob, RevisionRequest } from "@mydesk/contracts";
import { createWorker, type WorkerHandle } from "../apps/local-worker/src/server";
import { hasCommand, makeWav, writeRepoFixture } from "./helpers";

const ffprobeAvailable = hasCommand("ffprobe");
const tempDirs: string[] = [];
const allowedOrigin = "http://localhost:3000";

function tempDir(): string {
  const dir = mkdtempSync(path.join(os.tmpdir(), "mydesk-worker-"));
  tempDirs.push(dir);
  return dir;
}

let worker: WorkerHandle;
let baseUrl = "";
let projectId = "";

async function requestJson<T = unknown>(
  pathname: string,
  init: RequestInit = {},
): Promise<{ response: Response; body: T }> {
  const headers = new Headers(init.headers);
  if (typeof init.body === "string" && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }
  const response = await fetch(`${baseUrl}${pathname}`, { ...init, headers });
  const text = await response.text();
  let body: unknown = null;
  if (text.length > 0) {
    try {
      body = JSON.parse(text);
    } catch {
      body = text;
    }
  }
  return { response, body: body as T };
}

beforeAll(async () => {
  const repoRoot = writeRepoFixture(tempDir());
  const dataDir = tempDir();
  worker = createWorker({
    dataDir,
    repoRoot,
    allowedOrigins: [allowedOrigin],
    env: process.env,
  });
  await new Promise<void>((resolve, reject) => {
    worker.server.once("error", reject);
    worker.server.listen(0, "127.0.0.1", () => resolve());
  });
  const address = worker.server.address() as AddressInfo;
  baseUrl = `http://127.0.0.1:${address.port}`;

  const { response, body } = await requestJson<{ project: Project }>("/api/projects", {
    method: "POST",
    body: JSON.stringify({
      title: "Proyek integrasi worker",
      styleId: "flat-explainer",
      engine: "hyperframes",
      aspectRatio: "9:16",
      targetResolution: "1080p",
      targetFps: 60,
      durationSec: 15,
      language: "id-ID",
      script: "Kalimat pertama. Kalimat kedua.",
    }),
  });
  if (!response.ok) throw new Error(`Gagal menyiapkan proyek uji: ${response.status}`);
  projectId = body.project.id;
});

afterAll(async () => {
  if (worker) {
    await new Promise<void>((resolve) => {
      worker.server.close(() => resolve());
      worker.server.closeAllConnections?.();
    });
  }
  while (tempDirs.length > 0) {
    const dir = tempDirs.pop();
    if (dir) rmSync(dir, { recursive: true, force: true });
  }
});

describe("local worker API", () => {
  it("reports health and enforces the CORS origin allowlist", async () => {
    const allowed = await fetch(`${baseUrl}/health`, { headers: { Origin: allowedOrigin } });
    expect(allowed.status).toBe(200);
    expect(allowed.headers.get("access-control-allow-origin")).toBe(allowedOrigin);
    const health = (await allowed.json()) as {
      ok: boolean;
      service: string;
      dataDir: string;
      tools: { ffprobe: { name: string } };
      runtimes: Array<{ engine: string; ready: boolean }>;
    };
    expect(health.ok).toBe(true);
    expect(health.service).toBe("motion-desk-local-worker");
    expect(health.dataDir).toBe(path.resolve(worker.info.dataDir));
    expect(health.tools.ffprobe.name).toBe("ffprobe");
    expect(health.runtimes.find((item) => item.engine === "hyperframes")?.ready).toBe(false);

    const forbidden = await fetch(`${baseUrl}/health`, {
      headers: { Origin: "https://evil.example" },
    });
    expect(forbidden.status).toBe(403);
    expect(await forbidden.text()).toContain("Origin tidak diizinkan");

    const preflight = await fetch(`${baseUrl}/api/projects`, {
      method: "OPTIONS",
      headers: {
        Origin: allowedOrigin,
        "Access-Control-Request-Method": "POST",
      },
    });
    expect(preflight.status).toBe(204);
    expect(preflight.headers.get("access-control-allow-methods")).toContain("PATCH");
  });

  it("serves the fixture catalog", async () => {
    const { response, body } = await requestJson<{
      styles: Array<{ id: string; available: boolean; enabledEngines: string[] }>;
      engines: Array<{ id: string; runtimeReady: boolean }>;
    }>("/api/catalog");
    expect(response.status).toBe(200);
    expect(body.styles).toHaveLength(1);
    expect(body.styles[0]).toMatchObject({
      id: "flat-explainer",
      available: true,
      enabledEngines: ["hyperframes"],
    });
    expect(body.engines.find((engine) => engine.id === "hyperframes")?.runtimeReady).toBe(false);
  });

  it("creates, lists, and opens projects", async () => {
    const created = await requestJson<{ project: Project }>("/api/projects", {
      method: "POST",
      body: JSON.stringify({ title: "Proyek default" }),
    });
    expect(created.response.status).toBe(201);
    expect(created.body.project).toMatchObject({
      title: "Proyek default",
      styleId: "flat-explainer",
      engine: "hyperframes",
      aspectRatio: "9:16",
      targetResolution: "1080p",
      targetFps: 60,
      durationSec: 15,
      language: "id-ID",
      audioMode: "none",
      audio: null,
    });

    const list = await requestJson<{ projects: Project[] }>("/api/projects");
    expect(list.response.status).toBe(200);
    expect(list.body.projects.map((project) => project.id)).toEqual(
      expect.arrayContaining([projectId, created.body.project.id]),
    );

    const detail = await requestJson<ProjectDetail>(`/api/projects/${projectId}`);
    expect(detail.response.status).toBe(200);
    expect(detail.body.project.id).toBe(projectId);
    expect(detail.body.revisions).toEqual([]);
    expect(detail.body.jobs).toEqual([]);
  });

  it("validates create input and blocks disabled combinations", async () => {
    const invalid = await requestJson<{ error: string; issues: Array<{ path: string }> }>(
      "/api/projects",
      { method: "POST", body: JSON.stringify({ title: "" }) },
    );
    expect(invalid.response.status).toBe(400);
    expect(invalid.body.error).toBe("Validasi gagal.");
    expect(invalid.body.issues.some((issue) => issue.path === "title")).toBe(true);

    const unknownStyle = await requestJson<{ error: string }>("/api/projects", {
      method: "POST",
      body: JSON.stringify({ title: "Gaya asing", styleId: "not-a-style" }),
    });
    expect(unknownStyle.response.status).toBe(400);
    expect(unknownStyle.body.error).toContain("Style tidak dikenal");

    const disabledEngine = await requestJson<{ error: string }>("/api/projects", {
      method: "POST",
      body: JSON.stringify({ title: "Remotion nonaktif", engine: "remotion" }),
    });
    expect(disabledEngine.response.status).toBe(409);
    expect(disabledEngine.body.error).toContain("tidak diaktifkan");

    const badJson = await fetch(`${baseUrl}/api/projects`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: "{broken",
    });
    expect(badJson.status).toBe(400);
  });

  it("patches project settings and persists them", async () => {
    const patched = await requestJson<{ project: Project }>(`/api/projects/${projectId}`, {
      method: "PATCH",
      body: JSON.stringify({
        title: "Judul setelah patch",
        script: "Naskah baru untuk integrasi.",
        durationSec: 21,
        aspectRatio: "16:9",
      }),
    });
    expect(patched.response.status).toBe(200);
    expect(patched.body.project).toMatchObject({
      title: "Judul setelah patch",
      durationSec: 21,
      aspectRatio: "16:9",
    });

    const detail = await requestJson<ProjectDetail>(`/api/projects/${projectId}`);
    expect(detail.body.project.script).toBe("Naskah baru untuk integrasi.");
  });

  it("adds, resolves, and deletes timestamped revisions", async () => {
    const first = await requestJson<{ revision: RevisionRequest }>(
      `/api/projects/${projectId}/revisions`,
      {
        method: "POST",
        body: JSON.stringify({ timestampSec: 7.4, note: "Perbesar teks judul", scope: "text" }),
      },
    );
    expect(first.response.status).toBe(201);
    expect(first.body.revision).toMatchObject({ timestampSec: 7.4, status: "open", scope: "text" });

    const second = await requestJson<{ revision: RevisionRequest }>(
      `/api/projects/${projectId}/revisions`,
      {
        method: "POST",
        body: JSON.stringify({ timestampSec: 2.2, note: "Ganti warna latar", scope: "visual" }),
      },
    );
    expect(second.response.status).toBe(201);

    const detail = await requestJson<ProjectDetail>(`/api/projects/${projectId}`);
    expect(detail.body.revisions.map((revision) => revision.id)).toEqual([
      second.body.revision.id,
      first.body.revision.id,
    ]);

    const resolved = await requestJson<{ revision: RevisionRequest }>(
      `/api/projects/${projectId}/revisions/${first.body.revision.id}`,
      { method: "PATCH", body: JSON.stringify({ status: "resolved" }) },
    );
    expect(resolved.response.status).toBe(200);
    expect(resolved.body.revision.status).toBe("resolved");

    const deleted = await requestJson<{ ok: boolean }>(
      `/api/projects/${projectId}/revisions/${second.body.revision.id}`,
      { method: "DELETE" },
    );
    expect(deleted.response.status).toBe(200);
    expect(deleted.body.ok).toBe(true);

    const after = await requestJson<ProjectDetail>(`/api/projects/${projectId}`);
    expect(after.body.revisions.map((revision) => revision.id)).toEqual([first.body.revision.id]);
  });

  it("refuses to render when the engine runtime is not installed", async () => {
    const render = await requestJson<{ error: string }>(`/api/projects/${projectId}/render`, {
      method: "POST",
    });
    expect(render.response.status).toBe(409);
    expect(render.body.error).toContain("Runtime hyperframes belum siap");

    const unknownJob = await requestJson<{ error: string }>("/api/jobs/smoke-missing");
    expect(unknownJob.response.status).toBe(404);
  });

  it.skipIf(!ffprobeAvailable)("uploads, ranges, and deletes local audio", async () => {
    const wav = makeWav(1.25);
    const uploadUrl = `${baseUrl}/api/projects/${projectId}/audio?filename=${encodeURIComponent(
      "Voice Test.wav",
    )}`;
    const upload = await fetch(uploadUrl, {
      method: "POST",
      headers: { "Content-Type": "audio/wav" },
      body: new Uint8Array(wav),
    });
    expect(upload.status).toBe(201);
    const uploaded = (await upload.json()) as { project: Project };
    expect(uploaded.project.audioMode).toBe("user-recording");
    expect(uploaded.project.audio).toMatchObject({
      originalName: "Voice Test.wav",
      mimeType: "audio/wav",
      sizeBytes: wav.length,
    });
    expect(uploaded.project.audio?.durationSec).toBeCloseTo(1.25, 1);

    const range = await fetch(uploadUrl, { headers: { Range: "bytes=0-15" } });
    expect(range.status).toBe(206);
    expect(range.headers.get("content-range")).toMatch(/^bytes 0-15\/\d+$/);
    const bytes = Buffer.from(await range.arrayBuffer());
    expect(bytes).toHaveLength(16);
    expect(bytes.toString("ascii", 0, 4)).toBe("RIFF");

    const head = await fetch(uploadUrl, { method: "HEAD" });
    expect(head.status).toBe(200);
    expect(Number(head.headers.get("content-length"))).toBe(wav.length);

    const deleted = await fetch(uploadUrl, { method: "DELETE" });
    expect(deleted.status).toBe(200);
    const afterDelete = (await deleted.json()) as { project: Project };
    expect(afterDelete.project.audio).toBeNull();
    expect(afterDelete.project.audioMode).toBe("none");
    expect((await fetch(uploadUrl)).status).toBe(404);

    const secondUpload = await fetch(uploadUrl, {
      method: "POST",
      headers: { "Content-Type": "audio/wav" },
      body: new Uint8Array(makeWav(0.5)),
    });
    expect(secondUpload.status).toBe(201);
    const cleared = await requestJson<{ project: Project }>(`/api/projects/${projectId}`, {
      method: "PATCH",
      body: JSON.stringify({ audioMode: "none" }),
    });
    expect(cleared.response.status).toBe(200);
    expect(cleared.body.project.audio).toBeNull();
    expect((await fetch(uploadUrl)).status).toBe(404);
  });

  it("rejects unsupported audio extensions and unknown endpoints", async () => {
    const badAudio = await fetch(
      `${baseUrl}/api/projects/${projectId}/audio?filename=${encodeURIComponent("notes.txt")}`,
      {
        method: "POST",
        headers: { "Content-Type": "audio/wav" },
        body: new Uint8Array([1, 2, 3]),
      },
    );
    expect(badAudio.status).toBe(415);
    expect(await badAudio.text()).toContain("Format audio tidak didukung");

    const missing = await requestJson<{ error: string }>("/api/does-not-exist");
    expect(missing.response.status).toBe(404);
    expect(missing.body.error).toBe("Endpoint tidak ditemukan.");
  });

  it("returns 404 for an unknown project", async () => {
    const { response, body } = await requestJson<{ error: string }>("/api/projects/tidak-ada-123");
    expect(response.status).toBe(404);
    expect(body.error).toContain("Proyek tidak ditemukan");
  });
});
