import { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import os from "node:os";
import path from "node:path";
import { afterEach, describe, expect, it } from "vitest";
import {
  CatalogError,
  getDefaultRepoRoot,
  getEngine,
  getStyle,
  isCombinationEnabled,
  resolveCatalog,
} from "@mydesk/catalog-resolver";
import { writeRepoFixture } from "./helpers";

const tempDirs: string[] = [];

function tempDir(): string {
  const dir = mkdtempSync(path.join(os.tmpdir(), "mydesk-catalog-"));
  tempDirs.push(dir);
  return dir;
}

afterEach(() => {
  while (tempDirs.length > 0) {
    const dir = tempDirs.pop();
    if (dir) rmSync(dir, { recursive: true, force: true });
  }
});

describe("catalog resolver", () => {
  it("resolves a fixture catalog and checks runtime readiness", () => {
    const root = writeRepoFixture(tempDir());
    const catalog = resolveCatalog(root, new Date("2026-01-02T03:04:05.000Z"));

    expect(catalog.generatedAt).toBe("2026-01-02T03:04:05.000Z");
    expect(catalog.styles).toHaveLength(1);
    expect(catalog.styles[0]).toMatchObject({
      id: "flat-explainer",
      available: true,
      enabledEngines: ["hyperframes"],
    });
    expect(getStyle(catalog, "flat-explainer")?.name).toBe("Flat Explainer");
    expect(catalog.engines).toHaveLength(3);
    expect(getEngine(catalog, "hyperframes")).toMatchObject({
      runtimeReady: false,
      runtimeNote: "dependency belum dipasang (cd runtimes/hyperframes && npm install)",
    });
    expect(getEngine(catalog, "threejs-playwright-ffmpeg")).toMatchObject({
      runtimeReady: false,
      runtimeNote: "runtime masih direncanakan",
    });
    expect(isCombinationEnabled(catalog, "flat-explainer", "hyperframes")).toBe(true);
    expect(isCombinationEnabled(catalog, "flat-explainer", "remotion")).toBe(false);
    expect(isCombinationEnabled(catalog, "missing-style", "hyperframes")).toBe(false);
  });

  it("marks a runtime ready when package.json and node_modules exist", () => {
    const root = writeRepoFixture(tempDir(), { hyperframesReady: true });
    const catalog = resolveCatalog(root);
    expect(getEngine(catalog, "hyperframes")?.runtimeReady).toBe(true);
    expect(getEngine(catalog, "remotion")?.runtimeReady).toBe(false);
  });

  it("fails loudly when a style folder and its manifest id disagree", () => {
    const root = writeRepoFixture(tempDir());
    const styleFile = path.join(root, "skills", "style-packs", "flat-explainer", "style.yaml");
    writeFileSync(
      styleFile,
      readFileSync(styleFile, "utf8").replace("id: flat-explainer", "id: different-id"),
      "utf8",
    );
    expect(() => resolveCatalog(root)).toThrowError(CatalogError);
    expect(() => resolveCatalog(root)).toThrow(/tidak sama dengan nama folder/);
  });

  it("resolves the real repository catalog", () => {
    const catalog = resolveCatalog(getDefaultRepoRoot(), new Date("2026-01-01T00:00:00.000Z"));
    expect(catalog.engines.map((engine) => engine.id)).toEqual([
      "hyperframes",
      "remotion",
      "threejs-playwright-ffmpeg",
    ]);
    const flat = getStyle(catalog, "flat-explainer");
    expect(flat?.available).toBe(true);
    expect(flat?.enabledEngines).toEqual(expect.arrayContaining(["hyperframes", "remotion"]));
    expect(getStyle(catalog, "cinematic-ai-footage")?.available).toBe(false);
    expect(getEngine(catalog, "threejs-playwright-ffmpeg")?.runtimeReady).toBe(false);
    expect(existsSync(path.join(getDefaultRepoRoot(), "catalog", "engines.yaml"))).toBe(true);
  });
});
