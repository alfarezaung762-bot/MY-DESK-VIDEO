import { existsSync, readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { parse as parseYaml } from "yaml";
import type { z } from "zod";
import {
  CatalogResponseSchema,
  CompatibilityFileSchema,
  EnginesFileSchema,
  StylePackSchema,
  type CatalogEngine,
  type CatalogResponse,
  type CatalogStyle,
  type EngineId,
  type EngineManifest,
  type StylePack,
} from "@mydesk/contracts";

/** Repo root relative to packages/catalog-resolver/src/index.ts */
export function getDefaultRepoRoot(): string {
  const here = path.dirname(fileURLToPath(import.meta.url));
  return path.resolve(here, "../../..");
}

export class CatalogError extends Error {
  constructor(message: string) {
    super(message);
    this.name = "CatalogError";
  }
}

function describeIssues(error: unknown): string {
  if (typeof error === "object" && error !== null && "issues" in error) {
    const issues = (error as { issues?: Array<{ path?: PropertyKey[]; message?: string }> }).issues;
    if (Array.isArray(issues) && issues.length > 0) {
      return issues
        .map((issue) => `${(issue.path ?? []).map(String).join(".") || "(root)"}: ${issue.message ?? "tidak valid"}`)
        .join("; ");
    }
  }
  return error instanceof Error ? error.message : String(error);
}

function readYamlWithSchema<T>(filePath: string, schema: z.ZodType<T>): T {
  if (!existsSync(filePath)) {
    throw new CatalogError(`File katalog tidak ditemukan: ${filePath}`);
  }
  let raw: unknown;
  try {
    raw = parseYaml(readFileSync(filePath, "utf8"));
  } catch (error) {
    throw new CatalogError(`YAML tidak dapat diparse di ${filePath}: ${describeIssues(error)}`);
  }
  try {
    return schema.parse(raw);
  } catch (error) {
    throw new CatalogError(`Manifest tidak valid di ${filePath}: ${describeIssues(error)}`);
  }
}

function checkRuntime(repoRoot: string, engine: EngineManifest): { ready: boolean; note: string } {
  if (engine.status === "planned") {
    return { ready: false, note: "runtime masih direncanakan" };
  }
  const dir = path.join(repoRoot, engine.runtimeDir);
  if (!existsSync(path.join(dir, "package.json"))) {
    return { ready: false, note: `runtime belum dibuat (${engine.runtimeDir})` };
  }
  if (!existsSync(path.join(dir, "node_modules"))) {
    return { ready: false, note: `dependency belum dipasang (cd ${engine.runtimeDir} && npm install)` };
  }
  if (engine.entryFile && !existsSync(path.join(dir, engine.entryFile))) {
    return { ready: false, note: `entry ${engine.entryFile} tidak ditemukan` };
  }
  return { ready: true, note: "runtime siap untuk smoke render" };
}

/**
 * Loads manifest versioned catalog from the repository:
 * - skills/style-packs/<id>/style.yaml
 * - catalog/engines.yaml
 * - catalog/compatibility.yaml
 *
 * Read-only and deterministic: no network access, no installs.
 */
export function resolveCatalog(repoRoot: string = getDefaultRepoRoot(), now: Date = new Date()): CatalogResponse {
  const enginesFile = readYamlWithSchema(path.join(repoRoot, "catalog", "engines.yaml"), EnginesFileSchema);
  const compatibility = readYamlWithSchema(path.join(repoRoot, "catalog", "compatibility.yaml"), CompatibilityFileSchema);

  const engineIds = new Set<string>();
  const engines: CatalogEngine[] = enginesFile.engines.map((engine) => {
    if (engineIds.has(engine.id)) {
      throw new CatalogError(`Engine duplikat di catalog/engines.yaml: ${engine.id}`);
    }
    engineIds.add(engine.id);
    const runtime = checkRuntime(repoRoot, engine);
    return { ...engine, runtimeReady: runtime.ready, runtimeNote: runtime.note };
  });

  const stylesDir = path.join(repoRoot, "skills", "style-packs");
  const stylePacks: StylePack[] = [];
  if (existsSync(stylesDir)) {
    const dirs = readdirSync(stylesDir, { withFileTypes: true })
      .filter((entry) => entry.isDirectory())
      .map((entry) => entry.name)
      .sort((a, b) => a.localeCompare(b));
    for (const dirName of dirs) {
      const file = path.join(stylesDir, dirName, "style.yaml");
      if (!existsSync(file)) continue;
      const pack = readYamlWithSchema(file, StylePackSchema);
      if (pack.id !== dirName) {
        throw new CatalogError(`ID style "${pack.id}" tidak sama dengan nama folder "${dirName}" (${file})`);
      }
      if (stylePacks.some((existing) => existing.id === pack.id)) {
        throw new CatalogError(`Style duplikat: ${pack.id}`);
      }
      stylePacks.push(pack);
    }
  }

  const combosByStyle = new Map<string, EngineId[]>();
  for (const combo of compatibility.combinations) {
    if (!combo.enabled) continue;
    if (!engineIds.has(combo.engine)) continue;
    const current = combosByStyle.get(combo.styleId) ?? [];
    if (!current.includes(combo.engine)) {
      current.push(combo.engine);
      combosByStyle.set(combo.styleId, current);
    }
  }

  const styles: CatalogStyle[] = stylePacks
    .map((pack) => {
      const enabledEngines = (combosByStyle.get(pack.id) ?? []).filter((engine) => pack.engines.includes(engine));
      return {
        ...pack,
        enabledEngines,
        available: enabledEngines.length > 0,
      };
    })
    .sort((a, b) => Number(b.defaultEnabled) - Number(a.defaultEnabled) || a.name.localeCompare(b.name));

  return CatalogResponseSchema.parse({
    generatedAt: now.toISOString(),
    styles,
    engines,
  });
}

export function isCombinationEnabled(catalog: CatalogResponse, styleId: string, engine: EngineId): boolean {
  const style = catalog.styles.find((item) => item.id === styleId);
  const engineEntry = catalog.engines.find((item) => item.id === engine);
  if (!style || !engineEntry) return false;
  return style.enabledEngines.includes(engine);
}

export function getEngine(catalog: CatalogResponse, engineId: EngineId): CatalogEngine | undefined {
  return catalog.engines.find((item) => item.id === engineId);
}

export function getStyle(catalog: CatalogResponse, styleId: string): CatalogStyle | undefined {
  return catalog.styles.find((item) => item.id === styleId);
}
