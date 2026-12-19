#!/usr/bin/env node
// Local environment doctor for MY-DESK-VIDEO. No network calls, no secrets.
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const isWin = process.platform === "win32";

function run(command) {
  const result = spawnSync(command, {
    encoding: "utf8",
    shell: true,
    timeout: 30000,
    windowsHide: true,
  });
  const out = `${result.stdout ?? ""}\n${result.stderr ?? ""}`.trim();
  return { ok: result.status === 0, out, status: result.status };
}

function firstLine(text) {
  return text.split(/\r?\n/).map((line) => line.trim()).find(Boolean) ?? "";
}

function matchVersion(text, pattern) {
  const match = text.match(pattern);
  return match ? match[0] : firstLine(text);
}

let failed = 0;
let warned = 0;

function report(label, state, detail) {
  const badge = state === "ok" ? "OK  " : state === "warn" ? "WARN" : "FAIL";
  console.log(`[${badge}] ${label.padEnd(14)} ${detail}`);
}

function checkCommand({ label, command, args, pattern, required = true }) {
  const result = run(`${command} ${args}`.trim());
  if (result.ok) {
    report(label, "ok", matchVersion(result.out, pattern));
    return result.out;
  }
  report(label, required ? "fail" : "warn", "tidak ditemukan di PATH sesi ini");
  if (required) failed += 1;
  else warned += 1;
  return "";
}

console.log("MY-DESK-VIDEO doctor");
console.log(`Repo   : ${root}`);
console.log(`Platform: ${process.platform} ${process.arch}`);
console.log("");

const nodeOut = checkCommand({
  label: "node",
  command: "node",
  args: "--version",
  pattern: /v\d+\.\d+\.\d+/,
});
const nodeVersion = nodeOut.match(/v\d+\.\d+\.\d+/)?.[0];
if (nodeVersion) {
  const [major, minor] = nodeVersion.slice(1).split(".").map(Number);
  if (major < 22 || (major === 22 && minor < 19)) {
    report("node range", "fail", `${nodeVersion} < 22.19 (HyperFrames butuh >=22.19; repo dipin 24.18)`);
    failed += 1;
  }
}

checkCommand({ label: "pnpm", command: "pnpm", args: "--version", pattern: /\d+\.\d+\.\d+/ });
checkCommand({ label: "git", command: "git", args: "--version", pattern: /git version \d+\.\d+\.\d+(?:\.windows\.\d+)?/ });

const ffmpegOut = checkCommand({
  label: "ffmpeg",
  command: "ffmpeg",
  args: "-version",
  pattern: /ffmpeg version \S+/i,
});
if (!ffmpegOut && isWin) {
  const wingetLinks = path.join(process.env.LOCALAPPDATA ?? "", "Microsoft", "WinGet", "Links");
  if (existsSync(path.join(wingetLinks, "ffmpeg.exe"))) {
    console.log(`       -> FFmpeg terpasang via WinGet di ${wingetLinks}, tetapi belum ada di PATH sesi ini. Buka terminal baru.`);
  }
}

checkCommand({
  label: "ffprobe",
  command: "ffprobe",
  args: "-version",
  pattern: /ffprobe version \S+/i,
});

checkCommand({
  label: "uv",
  command: "uv",
  args: "--version",
  pattern: /uv [\d.]+/,
  required: false,
});

const uvOut = run("uv python list --only-installed");
if (uvOut.ok && /cpython-3\.\d+/.test(uvOut.out)) {
  const versions = [...new Set(uvOut.out.match(/cpython-3\.\d+\.\d+/g) ?? [])];
  report("python (uv)", "ok", versions.join(", "));
} else {
  report("python (uv)", "warn", "belum ada Python terkelola; jalankan: uv python install 3.12");
  warned += 1;
}

console.log("");
for (const engine of ["hyperframes", "remotion"]) {
  const dir = path.join(root, "runtimes", engine);
  const hasManifest = existsSync(path.join(dir, "package.json"));
  const hasModules = existsSync(path.join(dir, "node_modules"));
  const hasLock = existsSync(path.join(dir, "package-lock.json"));
  const detail = !hasManifest
    ? "runtime belum dibuat"
    : `${hasLock ? "lockfile ada" : "lockfile belum ada"}, ${hasModules ? "dependencies terpasang" : "jalankan: cd runtimes\\" + engine + " && npm install"}`;
  report(`runtime ${engine}`, hasManifest && hasModules ? "ok" : "warn", detail);
  if (!hasManifest || !hasModules) warned += 1;
}

const pkg = JSON.parse(readFileSync(path.join(root, "package.json"), "utf8"));
const globalPnpm = run("pnpm --version").out.trim();
if (globalPnpm && pkg.packageManager && !pkg.packageManager.endsWith(globalPnpm)) {
  report("pnpm pin", "warn", `package.json meminta ${pkg.packageManager}, terpasang ${globalPnpm}`);
  warned += 1;
}

const dataDir = process.env.MY_DESK_DATA_DIR || path.join(process.env.LOCALAPPDATA ?? path.join(process.env.USERPROFILE ?? root, ".local"), "MY-DESK-VIDEO");
console.log("");
console.log(`Data proyek : ${dataDir}`);
console.log(`Ringkasan   : ${failed} gagal, ${warned} peringatan`);
process.exit(failed > 0 ? 1 : 0);
