import { randomBytes, randomUUID } from "node:crypto";
import {
  existsSync,
  mkdirSync,
  readdirSync,
  readFileSync,
  renameSync,
  writeFileSync,
} from "node:fs";
import os from "node:os";
import path from "node:path";
import { stringify as stringifyYaml } from "yaml";
import {
  AudioAssetSchema,
  CreateProjectInputSchema,
  CreateRevisionInputSchema,
  ProjectSchema,
  RevisionListSchema,
  RevisionRequestSchema,
  UpdateProjectInputSchema,
  UpdateRevisionInputSchema,
  type AudioAsset,
  type CreateProjectInput,
  type CreateRevisionInput,
  type Project,
  type RevisionRequest,
  type UpdateProjectInput,
  type UpdateRevisionInput,
} from "@mydesk/contracts";

const PROJECT_ID_PATTERN = /^[a-z0-9][a-z0-9-]{2,63}$/;

export class ProjectNotFoundError extends Error {
  constructor(id: string) {
    super(`Proyek tidak ditemukan: ${id}`);
    this.name = "ProjectNotFoundError";
  }
}

export class InvalidProjectIdError extends Error {
  constructor(id: string) {
    super(`ID proyek tidak valid: ${id}`);
    this.name = "InvalidProjectIdError";
  }
}

export class RevisionNotFoundError extends Error {
  constructor(id: string) {
    super(`Revisi tidak ditemukan: ${id}`);
    this.name = "RevisionNotFoundError";
  }
}

export class ProjectDataError extends Error {
  constructor(message: string) {
    super(message);
    this.name = "ProjectDataError";
  }
}

export function isValidProjectId(id: string): boolean {
  return PROJECT_ID_PATTERN.test(id);
}

/** Default data folder: %LOCALAPPDATA%\MY-DESK-VIDEO on Windows, ~/.local/share elsewhere. */
export function getDefaultDataDir(env: NodeJS.ProcessEnv = process.env): string {
  const override = env.MY_DESK_DATA_DIR?.trim();
  if (override) return path.resolve(override);
  if (process.platform === "win32") {
    const localAppData = env.LOCALAPPDATA?.trim() || path.join(os.homedir(), "AppData", "Local");
    return path.join(localAppData, "MY-DESK-VIDEO");
  }
  const base = env.XDG_DATA_HOME?.trim() || path.join(os.homedir(), ".local", "share");
  return path.join(base, "MY-DESK-VIDEO");
}

function writeFileAtomic(filePath: string, content: string): void {
  const tempPath = `${filePath}.${process.pid}.${randomBytes(4).toString("hex")}.tmp`;
  writeFileSync(tempPath, content, "utf8");
  renameSync(tempPath, filePath);
}

function slugifyTitle(title: string): string {
  const slug = title
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 28)
    .replace(/-+$/g, "");
  return slug || "proyek";
}

function selectionToYaml(project: Project): string {
  return stringifyYaml({
    formatVersion: 1,
    projectId: project.id,
    styleId: project.styleId,
    engine: project.engine,
    aspectRatio: project.aspectRatio,
    targetResolution: project.targetResolution,
    targetFps: project.targetFps,
    durationSec: project.durationSec,
    language: project.language,
    audioMode: project.audioMode,
  });
}

function scriptToMarkdown(project: Project): string {
  return `# ${project.title}\n\n${project.script.trim().length > 0 ? project.script : "_Belum ada naskah._"}\n`;
}

/**
 * File-based project store. Each project lives in its own folder:
 * <dataDir>/projects/<project-id>/
 *   project.json, script.md, selection.yaml, edit-requests.json
 *   media/, renders/, reports/
 */
export class ProjectStore {
  readonly dataDir: string;
  readonly projectsDir: string;

  constructor(options: { dataDir?: string } = {}) {
    this.dataDir = path.resolve(options.dataDir ?? getDefaultDataDir());
    this.projectsDir = path.join(this.dataDir, "projects");
  }

  ensureRoot(): void {
    mkdirSync(this.projectsDir, { recursive: true });
  }

  projectDir(id: string): string {
    if (!isValidProjectId(id)) throw new InvalidProjectIdError(id);
    const dir = path.join(this.projectsDir, id);
    if (!existsSync(dir)) throw new ProjectNotFoundError(id);
    return dir;
  }

  private generateId(title: string): string {
    const base = slugifyTitle(title);
    for (let attempt = 0; attempt < 20; attempt += 1) {
      const id = `${base}-${randomBytes(3).toString("hex")}`;
      if (!existsSync(path.join(this.projectsDir, id))) return id;
    }
    return `${base}-${randomBytes(6).toString("hex")}`;
  }

  private persistProject(project: Project): void {
    const dir = this.projectDir(project.id);
    for (const sub of ["media", "renders", "reports"]) {
      mkdirSync(path.join(dir, sub), { recursive: true });
    }
    writeFileAtomic(path.join(dir, "project.json"), `${JSON.stringify(project, null, 2)}\n`);
    writeFileAtomic(path.join(dir, "script.md"), scriptToMarkdown(project));
    writeFileAtomic(path.join(dir, "selection.yaml"), selectionToYaml(project));
  }

  private persistRevisions(id: string, revisions: RevisionRequest[]): void {
    const file = path.join(this.projectDir(id), "edit-requests.json");
    writeFileAtomic(file, `${JSON.stringify(revisions, null, 2)}\n`);
  }

  listProjects(): Project[] {
    if (!existsSync(this.projectsDir)) return [];
    const projects: Project[] = [];
    for (const entry of readdirSync(this.projectsDir, { withFileTypes: true })) {
      if (!entry.isDirectory()) continue;
      const file = path.join(this.projectsDir, entry.name, "project.json");
      if (!existsSync(file)) continue;
      try {
        projects.push(ProjectSchema.parse(JSON.parse(readFileSync(file, "utf8"))));
      } catch {
        // Folder rusak tidak boleh menjatuhkan seluruh daftar proyek.
      }
    }
    return projects.sort((a, b) => b.updatedAt.localeCompare(a.updatedAt));
  }

  createProject(input: CreateProjectInput): Project {
    const data = CreateProjectInputSchema.parse(input);
    this.ensureRoot();
    const id = this.generateId(data.title);
    const dir = path.join(this.projectsDir, id);
    for (const sub of ["", "media", "renders", "reports"]) {
      mkdirSync(path.join(dir, sub), { recursive: true });
    }
    const now = new Date().toISOString();
    const project = ProjectSchema.parse({
      formatVersion: 1,
      id,
      title: data.title,
      styleId: data.styleId,
      engine: data.engine,
      aspectRatio: data.aspectRatio,
      targetResolution: data.targetResolution,
      targetFps: data.targetFps,
      durationSec: data.durationSec,
      language: data.language,
      script: data.script,
      audioMode: "none",
      audio: null,
      createdAt: now,
      updatedAt: now,
    });
    this.persistProject(project);
    this.persistRevisions(id, []);
    return project;
  }

  getProject(id: string): Project {
    if (!isValidProjectId(id)) throw new InvalidProjectIdError(id);
    const file = path.join(this.projectsDir, id, "project.json");
    if (!existsSync(file)) throw new ProjectNotFoundError(id);
    try {
      return ProjectSchema.parse(JSON.parse(readFileSync(file, "utf8")));
    } catch (error) {
      throw new ProjectDataError(`project.json rusak untuk proyek ${id}: ${error instanceof Error ? error.message : String(error)}`);
    }
  }

  updateProject(id: string, patch: UpdateProjectInput): Project {
    const existing = this.getProject(id);
    const data = UpdateProjectInputSchema.parse(patch);
    const merged = ProjectSchema.parse({
      ...existing,
      ...data,
      id: existing.id,
      audio: existing.audio,
      createdAt: existing.createdAt,
      updatedAt: new Date().toISOString(),
    });
    this.persistProject(merged);
    return merged;
  }

  setAudio(id: string, audio: AudioAsset | null): Project {
    const existing = this.getProject(id);
    const merged = ProjectSchema.parse({
      ...existing,
      audio: audio === null ? null : AudioAssetSchema.parse(audio),
      updatedAt: new Date().toISOString(),
    });
    this.persistProject(merged);
    return merged;
  }

  listRevisions(id: string): RevisionRequest[] {
    const file = path.join(this.projectDir(id), "edit-requests.json");
    if (!existsSync(file)) return [];
    try {
      const revisions = RevisionListSchema.parse(JSON.parse(readFileSync(file, "utf8")));
      return revisions.sort((a, b) => a.timestampSec - b.timestampSec || a.createdAt.localeCompare(b.createdAt));
    } catch (error) {
      throw new ProjectDataError(`edit-requests.json rusak untuk proyek ${id}: ${error instanceof Error ? error.message : String(error)}`);
    }
  }

  addRevision(id: string, input: CreateRevisionInput): RevisionRequest {
    this.projectDir(id);
    const data = CreateRevisionInputSchema.parse(input);
    const revisions = this.listRevisions(id);
    const revision = RevisionRequestSchema.parse({
      id: randomUUID(),
      timestampSec: data.timestampSec,
      note: data.note,
      scope: data.scope,
      status: "open",
      createdAt: new Date().toISOString(),
    });
    revisions.push(revision);
    revisions.sort((a, b) => a.timestampSec - b.timestampSec || a.createdAt.localeCompare(b.createdAt));
    this.persistRevisions(id, revisions);
    return revision;
  }

  updateRevision(id: string, revisionId: string, patch: UpdateRevisionInput): RevisionRequest {
    const data = UpdateRevisionInputSchema.parse(patch);
    const revisions = this.listRevisions(id);
    const index = revisions.findIndex((item) => item.id === revisionId);
    if (index < 0) throw new RevisionNotFoundError(revisionId);
    const updated = RevisionRequestSchema.parse({ ...revisions[index], status: data.status });
    revisions[index] = updated;
    this.persistRevisions(id, revisions);
    return updated;
  }

  deleteRevision(id: string, revisionId: string): void {
    const revisions = this.listRevisions(id);
    const next = revisions.filter((item) => item.id !== revisionId);
    if (next.length === revisions.length) throw new RevisionNotFoundError(revisionId);
    this.persistRevisions(id, next);
  }
}
