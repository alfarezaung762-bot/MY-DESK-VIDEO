#!/usr/bin/env node
/**
 * Smoke render entrypoint for the isolated Remotion runtime.
 * Usage: npm run render:smoke -- --output "<path-to-mp4>"
 */
import { spawnSync } from "node:child_process";
import { existsSync, mkdirSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const runtimeDir = path.dirname(fileURLToPath(import.meta.url));

function parseOutput(argv) {
  for (let index = 0; index < argv.length; index += 1) {
    const arg = argv[index];
    if (arg === "--output" || arg === "-o") {
      return argv[index + 1];
    }
    if (arg.startsWith("--output=")) {
      return arg.slice("--output=".length);
    }
  }
  return null;
}

const outputArg = parseOutput(process.argv.slice(2));
if (!outputArg) {
  console.error("[remotion-runtime] Argumen --output <file.mp4> wajib diisi.");
  process.exit(2);
}

const outputPath = path.resolve(runtimeDir, outputArg);
mkdirSync(path.dirname(outputPath), { recursive: true });

const cli = path.join(runtimeDir, "node_modules", "@remotion", "cli", "remotion-cli.js");
if (!existsSync(cli)) {
  console.error("[remotion-runtime] Dependency belum terpasang. Jalankan: cd runtimes/remotion && npm ci");
  process.exit(1);
}

// Remotion Free License: untuk individu dan perusahaan sampai 3 karyawan.
// Lihat https://remotion.dev/license — proyek ini lokal dan tidak memakai API key.
const args = [
  cli,
  "render",
  "src/index.ts",
  "Smoke",
  outputPath,
  "--codec=h264",
  "--pixel-format=yuv420p",
  "--crf=18",
  "--overwrite",
  "--log=info",
  "--license-key=free-license",
];

const result = spawnSync(process.execPath, args, {
  cwd: runtimeDir,
  stdio: "inherit",
  env: {
    ...process.env,
    REMOTION_DISABLE_TELEMETRY: "1",
    CI: process.env.CI ?? "1",
    FORCE_COLOR: "0",
    NO_COLOR: "1",
  },
});

if (result.error) {
  console.error(`[remotion-runtime] Gagal menjalankan CLI: ${result.error.message}`);
  process.exit(1);
}
process.exit(result.status ?? 1);
