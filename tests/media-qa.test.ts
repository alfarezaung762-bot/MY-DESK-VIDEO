import { execFileSync } from "node:child_process";
import { existsSync, mkdtempSync, rmSync, statSync } from "node:fs";
import os from "node:os";
import path from "node:path";
import { afterAll, beforeAll, describe, expect, it } from "vitest";
import {
  buildQaReport,
  createContactSheet,
  getToolVersion,
  probeMedia,
} from "@mydesk/media-qa";
import { hasCommand } from "./helpers";

const toolsAvailable = hasCommand("ffmpeg") && hasCommand("ffprobe");
const tempRoot = mkdtempSync(path.join(os.tmpdir(), "mydesk-media-"));
const videoPath = path.join(tempRoot, "smoke.mp4");
const outputDir = path.join(tempRoot, "reports");

afterAll(() => {
  rmSync(tempRoot, { recursive: true, force: true });
});

describe("media QA", () => {
  it("returns null for a command that does not exist", async () => {
    expect(await getToolVersion("mydesk-command-that-does-not-exist", ["-version"])).toBeNull();
  });
});

describe.skipIf(!toolsAvailable)("media QA with FFmpeg", () => {
  beforeAll(() => {
    execFileSync(
      "ffmpeg",
      [
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-f",
        "lavfi",
        "-i",
        "color=c=0x0B1324:s=720x1280:r=30:d=2",
        "-f",
        "lavfi",
        "-i",
        "sine=frequency=440:duration=2",
        "-shortest",
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-movflags",
        "+faststart",
        videoPath,
      ],
      { stdio: "pipe", timeout: 120000, windowsHide: true },
    );
  });

  it("probes dimensions, fps, codecs, and duration", async () => {
    const probe = await probeMedia(videoPath);
    expect(probe.width).toBe(720);
    expect(probe.height).toBe(1280);
    expect(probe.fps).toBeCloseTo(30, 1);
    expect(probe.durationSec).toBeGreaterThan(1.8);
    expect(probe.durationSec).toBeLessThan(2.3);
    expect(probe.videoCodec).toBe("h264");
    expect(probe.audioCodec).toBe("aac");
    expect(probe.sizeBytes).toBe(statSync(videoPath).size);
    expect(probe.bitRate).toBeGreaterThan(0);
  });

  it("creates a contact sheet and a QA report", async () => {
    const sheetPath = path.join(outputDir, "manual-sheet.png");
    const created = await createContactSheet(videoPath, sheetPath, { cols: 2, rows: 1, tileWidth: 240 });
    expect(created).toBe(sheetPath);
    expect(existsSync(sheetPath)).toBe(true);
    expect(statSync(sheetPath).size).toBeGreaterThan(0);

    const result = await buildQaReport(videoPath, outputDir, {
      contactSheetName: "contact-sheet.png",
      cols: 2,
      rows: 1,
    });
    expect(result.report.probe.width).toBe(720);
    expect(result.report.contactSheet).toBe("contact-sheet.png");
    expect(result.report.warnings).toEqual([]);
    expect(result.contactSheetPath && existsSync(result.contactSheetPath)).toBe(true);
  });

  it("warns when a rendered video has no audio stream", async () => {
    const silentPath = path.join(tempRoot, "silent.mp4");
    execFileSync(
      "ffmpeg",
      [
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-f",
        "lavfi",
        "-i",
        "color=c=black:s=320x240:r=10:d=1",
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        silentPath,
      ],
      { stdio: "pipe", timeout: 120000, windowsHide: true },
    );
    const result = await buildQaReport(silentPath, path.join(tempRoot, "silent-reports"));
    expect(result.report.probe.audioCodec).toBeNull();
    expect(result.report.warnings.join(" ")).toMatch(/Tidak ada audio stream/);
  });
});
