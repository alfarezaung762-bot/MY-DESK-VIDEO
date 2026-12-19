#!/usr/bin/env node
// Smoke benchmark for the isolated render runtimes. Local only: no uploads, no network calls.
// Usage: pnpm smoke  (or: node scripts/smoke.mjs [--engine hyperframes|remotion])
import { spawnSync } from "node:child_process";
import { existsSync, mkdirSync, statSync, writeFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const rendersDir = path.join(root, "renders");
const EXPECTED = {
  width: 720,
  height: 1280,
  fps: 30,
  durationSec: 5,
  toleranceSec: 0.35,
  videoCodec: "h264",
};
const ENGINES = ["hyperframes", "remotion"];

function parseArgs(argv) {
  let selected = [...ENGINES];
  for (let index = 0; index < argv.length; index += 1) {
    const arg = argv[index];
    if (arg === "--engine") {
      const value = argv[index + 1];
      if (!value || !ENGINES.includes(value)) {
        console.error(`Engine tidak dikenal: ${value ?? "(kosong)"}. Pilih: ${ENGINES.join(", ")}`);
        process.exit(2);
      }
      selected = [value];
      index += 1;
    } else if (arg === "--help" || arg === "-h") {
      console.log("Usage: node scripts/smoke.mjs [--engine hyperframes|remotion]");
      process.exit(0);
    } else {
      console.error(`Argumen tidak dikenal: ${arg}`);
      process.exit(2);
    }
  }
  return selected;
}

function run(command, args, options = {}) {
  const result = spawnSync(command, args, {
    encoding: "utf8",
    timeout: options.timeoutMs ?? 10 * 60 * 1000,
    windowsHide: true,
    maxBuffer: 64 * 1024 * 1024,
    ...options,
  });
  return {
    ok: !result.error && result.status === 0,
    status: result.status,
    stdout: result.stdout ?? "",
    stderr: result.stderr ?? "",
    error: result.error,
  };
}

function ffprobe(filePath) {
  const result = run("ffprobe", [
    "-v",
    "error",
    "-print_format",
    "json",
    "-show_format",
    "-show_streams",
    filePath,
  ]);
  if (!result.ok) {
    throw new Error(`ffprobe gagal untuk ${filePath}: ${(result.stderr || String(result.error ?? "")).trim()}`);
  }
  const parsed = JSON.parse(result.stdout);
  const streams = parsed.streams ?? [];
  const video = streams.find((stream) => stream.codec_type === "video");
  const audio = streams.find((stream) => stream.codec_type === "audio");
  const parseRate = (value) => {
    if (typeof value !== "string") return null;
    const [num, den = "1"] = value.split("/");
    const rate = Number(num) / Number(den);
    return Number.isFinite(rate) && rate > 0 ? Math.round(rate * 1000) / 1000 : null;
  };
  const duration = Number(parsed.format?.duration ?? video?.duration);
  const bitRate = Number(parsed.format?.bit_rate);
  return {
    durationSec: Number.isFinite(duration) ? Math.round(duration * 1000) / 1000 : null,
    width: typeof video?.width === "number" ? video.width : null,
    height: typeof video?.height === "number" ? video.height : null,
    fps: parseRate(video?.avg_frame_rate) ?? parseRate(video?.r_frame_rate),
    videoCodec: video?.codec_name ?? null,
    audioCodec: audio?.codec_name ?? null,
    sizeBytes: existsSync(filePath) ? statSync(filePath).size : 0,
    bitRate: Number.isFinite(bitRate) && bitRate > 0 ? Math.trunc(bitRate) : null,
  };
}

function makeContactSheet(videoPath, sheetPath) {
  const result = run("ffmpeg", [
    "-y",
    "-hide_banner",
    "-loglevel",
    "error",
    "-i",
    videoPath,
    "-vf",
    "fps=1,scale=270:-2,tile=3x2:padding=8:margin=8:color=0x0B1324",
    "-frames:v",
    "1",
    sheetPath,
  ]);
  if (!result.ok || !existsSync(sheetPath)) {
    throw new Error(`Contact sheet gagal dibuat: ${(result.stderr || String(result.error ?? "")).trim()}`);
  }
}

function verify(probe) {
  const checks = [];
  const push = (name, ok, detail) => checks.push({ name, ok, detail });
  push("resolusi 720x1280", probe.width === EXPECTED.width && probe.height === EXPECTED.height, `${probe.width}x${probe.height}`);
  push("fps 30", probe.fps !== null && Math.abs(probe.fps - EXPECTED.fps) <= 0.05, String(probe.fps));
  push(
    `durasi 5 dtk (±${EXPECTED.toleranceSec})`,
    probe.durationSec !== null && Math.abs(probe.durationSec - EXPECTED.durationSec) <= EXPECTED.toleranceSec,
    `${probe.durationSec} dtk`,
  );
  push("codec h264", probe.videoCodec === EXPECTED.videoCodec, String(probe.videoCodec));
  push("ada audio stream", Boolean(probe.audioCodec), String(probe.audioCodec));
  return checks;
}

function formatBytes(bytes) {
  if (bytes >= 1024 * 1024) return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
  return `${(bytes / 1024).toFixed(1)} KB`;
}

const selectedEngines = parseArgs(process.argv.slice(2));
mkdirSync(rendersDir, { recursive: true });

const preflight = run("ffprobe", ["-version"]);
if (!preflight.ok) {
  console.error("[smoke] ffprobe tidak ditemukan di PATH. Pasang FFmpeg/FFprobe lalu buka terminal baru.");
  process.exit(1);
}

console.log("MY-DESK-VIDEO smoke benchmark");
console.log(`Repo    : ${root}`);
console.log(`Output  : ${rendersDir}`);
console.log(`Engine  : ${selectedEngines.join(", ")}`);
console.log("");

const results = [];
for (const engine of selectedEngines) {
  const runtimeDir = path.join(root, "runtimes", engine);
  const outputPath = path.join(rendersDir, `smoke-${engine}.mp4`);
  const sheetPath = path.join(rendersDir, `smoke-${engine}-contact-sheet.png`);
  const logPath = path.join(rendersDir, `smoke-${engine}.log`);
  const reportPath = path.join(rendersDir, `smoke-${engine}.json`);
  const manifest = path.join(runtimeDir, "package.json");

  console.log(`▶ ${engine}: render smoke 720x1280 30fps 5s...`);
  if (!existsSync(manifest)) {
    const failure = { engine, ok: false, error: `runtime belum ada: ${path.relative(root, runtimeDir)}` };
    results.push(failure);
    console.error(`  ✗ ${failure.error}`);
    continue;
  }

  const startedAt = Date.now();
  const render = spawnSync(`npm run render:smoke -- --output "${outputPath}"`, {
    cwd: runtimeDir,
    shell: true,
    encoding: "utf8",
    timeout: 10 * 60 * 1000,
    windowsHide: true,
    maxBuffer: 64 * 1024 * 1024,
    env: {
      ...process.env,
      CI: "1",
      FORCE_COLOR: "0",
      NO_COLOR: "1",
      HYPERFRAMES_NO_TELEMETRY: "1",
      DO_NOT_TRACK: "1",
      REMOTION_DISABLE_TELEMETRY: "1",
    },
  });
  const wallSec = Math.round((Date.now() - startedAt) / 100) / 10;
  const logs = `${render.stdout ?? ""}\n${render.stderr ?? ""}`;
  writeFileSync(logPath, logs, "utf8");

  if (render.status !== 0 || !existsSync(outputPath)) {
    const tail = logs.trim().split(/\r?\n/).slice(-8).join("\n");
    const failure = {
      engine,
      ok: false,
      wallSec,
      error: render.error ? render.error.message : `render gagal (exit ${render.status ?? "null"})`,
      log: path.relative(root, logPath),
    };
    results.push(failure);
    console.error(`  ✗ ${failure.error} setelah ${wallSec} dtk`);
    if (tail) console.error(tail.replace(/^/gm, "    "));
    continue;
  }

  const probe = ffprobe(outputPath);
  makeContactSheet(outputPath, sheetPath);
  const checks = verify(probe);
  const internalMatch = logs.match(/rendered in ([\d.]+)s/i);
  const internalSec = internalMatch ? Number(internalMatch[1]) : null;
  const ok = checks.every((check) => check.ok);
  const result = {
    engine,
    ok,
    wallSec,
    internalSec,
    probe,
    checks,
    output: path.relative(root, outputPath),
    contactSheet: path.relative(root, sheetPath),
    log: path.relative(root, logPath),
    ranAt: new Date().toISOString(),
  };
  writeFileSync(reportPath, `${JSON.stringify(result, null, 2)}\n`, "utf8");
  results.push(result);

  console.log(`  ${ok ? "✓" : "✗"} ${formatBytes(probe.sizeBytes)} · ${probe.width}x${probe.height} · ${probe.fps} fps · ${probe.durationSec} dtk · ${probe.videoCodec}/${probe.audioCodec ?? "tanpa audio"}`);
  console.log(`    waktu dinding ${wallSec} dtk${internalSec !== null ? ` · waktu render internal ${internalSec} dtk` : ""}`);
  for (const check of checks.filter((item) => !item.ok)) {
    console.log(`    ✗ ${check.name}: ${check.detail}`);
  }
  console.log("");
}

const summary = {
  generatedAt: new Date().toISOString(),
  expected: EXPECTED,
  results,
};
writeFileSync(path.join(rendersDir, "smoke-summary.json"), `${JSON.stringify(summary, null, 2)}\n`, "utf8");

console.log("Ringkasan");
console.log("Engine       Status  Dinding  Internal  Ukuran     Resolusi     FPS  Durasi   Bitrate");
for (const result of results) {
  if (!result.ok) {
    console.log(`${result.engine.padEnd(12)} GAGAL   ${String(result.wallSec ?? "-").padStart(5)}s`);
    continue;
  }
  const { probe } = result;
  console.log(
    `${result.engine.padEnd(12)} OK      ${String(result.wallSec).padStart(4)}s   ${String(result.internalSec ?? "-").padStart(5)}s   ${formatBytes(probe.sizeBytes).padEnd(10)} ${`${probe.width}x${probe.height}`.padEnd(12)} ${String(probe.fps).padStart(3)}  ${String(probe.durationSec).padStart(5)}s  ${probe.bitRate ? `${(probe.bitRate / 1_000_000).toFixed(2)} Mbps` : "-"}`);
}
console.log("");
console.log(`Ringkasan JSON : ${path.relative(root, path.join(rendersDir, "smoke-summary.json"))}`);
console.log(`Contact sheet  : renders/smoke-<engine>-contact-sheet.png`);

const allOk = results.length > 0 && results.every((result) => result.ok);
process.exit(allOk ? 0 : 1);
