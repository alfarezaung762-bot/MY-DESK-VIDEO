import { execFileSync } from "node:child_process";
import { mkdirSync, writeFileSync } from "node:fs";
import path from "node:path";

export function hasCommand(command: string, args: string[] = ["-version"]): boolean {
  try {
    execFileSync(command, args, { stdio: "ignore", timeout: 15000, windowsHide: true });
    return true;
  } catch {
    return false;
  }
}

/** Writes a tiny but valid repository fixture for catalog/worker tests. */
export function writeRepoFixture(
  root: string,
  options: { hyperframesReady?: boolean; remotionReady?: boolean } = {},
): string {
  const styleDir = path.join(root, "skills", "style-packs", "flat-explainer");
  const hyperframesDir = path.join(root, "runtimes", "hyperframes");
  const remotionDir = path.join(root, "runtimes", "remotion");
  mkdirSync(path.join(root, "catalog"), { recursive: true });
  mkdirSync(styleDir, { recursive: true });
  mkdirSync(hyperframesDir, { recursive: true });
  mkdirSync(remotionDir, { recursive: true });

  writeFileSync(
    path.join(root, "catalog", "engines.yaml"),
    `formatVersion: 1
engines:
  - id: hyperframes
    name: HyperFrames
    role: primary
    runtimeDir: runtimes/hyperframes
    status: prototype
    license: Apache-2.0
    summary: Fixture primary engine.
  - id: remotion
    name: Remotion
    role: secondary
    runtimeDir: runtimes/remotion
    status: prototype
    license: Fixture license
    summary: Fixture secondary engine.
  - id: threejs-playwright-ffmpeg
    name: Three.js + Playwright + FFmpeg
    role: experimental
    runtimeDir: runtimes/threejs-playwright-ffmpeg
    status: planned
    license: TBD
    summary: Fixture planned engine.
`,
    "utf8",
  );

  writeFileSync(
    path.join(root, "catalog", "compatibility.yaml"),
    `formatVersion: 1
combinations:
  - styleId: flat-explainer
    engine: hyperframes
    status: prototype
    enabled: true
  - styleId: flat-explainer
    engine: remotion
    status: prototype
    enabled: false
    reason: Fixture secondary engine is intentionally disabled.
`,
    "utf8",
  );

  writeFileSync(
    path.join(styleDir, "style.yaml"),
    `formatVersion: 1
id: flat-explainer
name: Flat Explainer
aliases: []
category: style-pack
status: prototype
version: "0.1.0"
license: TBD
summary: Fixture style pack for automated tests.
engines:
  - hyperframes
  - remotion
ratios:
  - "9:16"
  - "16:9"
defaultRatio: "9:16"
languages:
  - id-ID
  - en-US
  - other
requiresPaidService: false
defaultEnabled: true
tokens:
  background: "#0B1324"
  surface: "#15213B"
  accent: "#FFB703"
  accentSecondary: "#4CC9F0"
  ink: "#F8FAFC"
  muted: "#94A3B8"
  fontFamily: "Segoe UI, sans-serif"
  cornerRadius: 22
  motion: smooth
`,
    "utf8",
  );

  writeFileSync(
    path.join(hyperframesDir, "package.json"),
    `${JSON.stringify({ name: "fixture-hyperframes", private: true }, null, 2)}\n`,
    "utf8",
  );
  writeFileSync(
    path.join(remotionDir, "package.json"),
    `${JSON.stringify({ name: "fixture-remotion", private: true }, null, 2)}\n`,
    "utf8",
  );
  if (options.hyperframesReady) mkdirSync(path.join(hyperframesDir, "node_modules"), { recursive: true });
  if (options.remotionReady) mkdirSync(path.join(remotionDir, "node_modules"), { recursive: true });

  return root;
}

/** Builds a mono 16-bit PCM WAV buffer without external tools. */
export function makeWav(durationSec = 1, sampleRate = 8000, frequency = 440): Buffer {
  const sampleCount = Math.max(1, Math.round(durationSec * sampleRate));
  const dataSize = sampleCount * 2;
  const buffer = Buffer.alloc(44 + dataSize);
  buffer.write("RIFF", 0, "ascii");
  buffer.writeUInt32LE(36 + dataSize, 4);
  buffer.write("WAVE", 8, "ascii");
  buffer.write("fmt ", 12, "ascii");
  buffer.writeUInt32LE(16, 16);
  buffer.writeUInt16LE(1, 20);
  buffer.writeUInt16LE(1, 22);
  buffer.writeUInt32LE(sampleRate, 24);
  buffer.writeUInt32LE(sampleRate * 2, 28);
  buffer.writeUInt16LE(2, 32);
  buffer.writeUInt16LE(16, 34);
  buffer.write("data", 36, "ascii");
  buffer.writeUInt32LE(dataSize, 40);
  for (let i = 0; i < sampleCount; i += 1) {
    const value = Math.sin((2 * Math.PI * frequency * i) / sampleRate) * 0.22;
    buffer.writeInt16LE(Math.round(value * 32767), 44 + i * 2);
  }
  return buffer;
}
