import { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import os from "node:os";
import path from "node:path";
import { afterEach, describe, expect, it } from "vitest";
import {
  getDefaultDataDir,
  InvalidProjectIdError,
  isValidProjectId,
  ProjectDataError,
  ProjectNotFoundError,
  ProjectStore,
  RevisionNotFoundError,
} from "@mydesk/project-core";

const tempDirs: string[] = [];

function tempDir(): string {
  const dir = mkdtempSync(path.join(os.tmpdir(), "mydesk-project-"));
  tempDirs.push(dir);
  return dir;
}

afterEach(() => {
  while (tempDirs.length > 0) {
    const dir = tempDirs.pop();
    if (dir) rmSync(dir, { recursive: true, force: true });
  }
});

describe("project store", () => {
  it("creates a project with the default local-first settings", () => {
    const store = new ProjectStore({ dataDir: tempDir() });
    const project = store.createProject({
      title: "Tips hemat listrik",
      styleId: "flat-explainer",
      engine: "hyperframes",
      aspectRatio: "9:16",
      targetResolution: "1080p",
      targetFps: 60,
      durationSec: 15,
      language: "id-ID",
      script: "Baris pertama.\nBaris kedua.",
    });

    expect(project.id).toMatch(/^tips-hemat-listrik-[a-f0-9]{6}$/);
    expect(project.audioMode).toBe("none");
    expect(project.audio).toBeNull();
    expect(project.formatVersion).toBe(1);
    expect(isValidProjectId(project.id)).toBe(true);

    const dir = path.join(store.projectsDir, project.id);
    for (const file of ["project.json", "script.md", "selection.yaml", "edit-requests.json"]) {
      expect(existsSync(path.join(dir, file))).toBe(true);
    }
    for (const sub of ["media", "renders", "reports"]) {
      expect(existsSync(path.join(dir, sub))).toBe(true);
    }
    expect(readFileSync(path.join(dir, "script.md"), "utf8")).toContain("Baris kedua.");
    expect(readFileSync(path.join(dir, "selection.yaml"), "utf8")).toContain("engine: hyperframes");
    expect(JSON.parse(readFileSync(path.join(dir, "edit-requests.json"), "utf8"))).toEqual([]);
  });

  it("lists, loads, and updates projects atomically", () => {
    const store = new ProjectStore({ dataDir: tempDir() });
    const first = store.createProject({ title: "Pertama", script: "Halo." });
    const second = store.createProject({ title: "Kedua", script: "" });

    const listed = store.listProjects();
    expect(listed).toHaveLength(2);
    expect(listed.map((project) => project.id)).toEqual(
      expect.arrayContaining([first.id, second.id]),
    );

    const updated = store.updateProject(first.id, {
      title: "Pertama diperbarui",
      script: "Naskah baru.",
      durationSec: 42,
      audioMode: "user-recording",
    });
    expect(updated.title).toBe("Pertama diperbarui");
    expect(updated.durationSec).toBe(42);
    expect(updated.audioMode).toBe("user-recording");
    expect(updated.createdAt).toBe(first.createdAt);
    expect(updated.updatedAt >= first.updatedAt).toBe(true);

    expect(store.getProject(first.id).title).toBe("Pertama diperbarui");
    expect(readFileSync(path.join(store.projectDir(first.id), "project.json"), "utf8")).toContain(
      "Pertama diperbarui",
    );
  });

  it("stores and clears an audio asset without touching unrelated fields", () => {
    const store = new ProjectStore({ dataDir: tempDir() });
    const project = store.createProject({ title: "Audio" });
    const asset = {
      filename: "voice.wav",
      originalName: "Voice.wav",
      mimeType: "audio/wav",
      sizeBytes: 1234,
      durationSec: 1.5,
      uploadedAt: new Date().toISOString(),
    };
    const withAudio = store.setAudio(project.id, asset);
    expect(withAudio.audio).toMatchObject({ filename: "voice.wav", durationSec: 1.5 });
    expect(withAudio.title).toBe(project.title);

    const cleared = store.setAudio(project.id, null);
    expect(cleared.audio).toBeNull();
  });

  it("manages timestamped revisions in sorted order", () => {
    const store = new ProjectStore({ dataDir: tempDir() });
    const project = store.createProject({ title: "Revisi" });
    const later = store.addRevision(project.id, { timestampSec: 8, note: "Perbesar judul", scope: "text" });
    const earlier = store.addRevision(project.id, { timestampSec: 2.5, note: "Ganti warna", scope: "visual" });

    expect(store.listRevisions(project.id).map((item) => item.id)).toEqual([earlier.id, later.id]);
    expect(earlier.status).toBe("open");

    const resolved = store.updateRevision(project.id, earlier.id, { status: "resolved" });
    expect(resolved.status).toBe("resolved");
    expect(store.listRevisions(project.id).find((item) => item.id === earlier.id)?.status).toBe(
      "resolved",
    );

    store.deleteRevision(project.id, later.id);
    expect(store.listRevisions(project.id).map((item) => item.id)).toEqual([earlier.id]);
    expect(() => store.deleteRevision(project.id, later.id)).toThrowError(RevisionNotFoundError);
  });

  it("rejects invalid ids, missing projects, and broken JSON", () => {
    const dataDir = tempDir();
    const store = new ProjectStore({ dataDir });
    store.ensureRoot();

    expect(() => store.projectDir("../escape")).toThrowError(InvalidProjectIdError);
    expect(() => store.getProject("missing-project")).toThrowError(ProjectNotFoundError);

    const project = store.createProject({ title: "Rusak" });
    const projectFile = path.join(store.projectDir(project.id), "project.json");
    writeFileSync(projectFile, "{not json", "utf8");
    expect(() => store.getProject(project.id)).toThrowError(ProjectDataError);
  });

  it("resolves the default data folder from an override or LOCALAPPDATA", () => {
    const override = tempDir();
    expect(getDefaultDataDir({ MY_DESK_DATA_DIR: override })).toBe(path.resolve(override));
    const localAppData = tempDir();
    const fallback = getDefaultDataDir({ LOCALAPPDATA: localAppData });
    if (process.platform === "win32") {
      expect(fallback).toBe(path.join(localAppData, "MY-DESK-VIDEO"));
    } else {
      expect(fallback).toContain("MY-DESK-VIDEO");
    }
  });
});
