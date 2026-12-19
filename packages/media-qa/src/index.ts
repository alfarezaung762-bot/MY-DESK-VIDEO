import { execFile } from "node:child_process";
import { existsSync, mkdirSync, statSync } from "node:fs";
import path from "node:path";
import { promisify } from "node:util";
import {
  MediaProbeSchema,
  QaReportSchema,
  type MediaProbe,
  type QaReport,
} from "@mydesk/contracts";

const execFileAsync = promisify(execFile);

export interface ToolOptions {
  ffmpegPath?: string;
  ffprobePath?: string;
}

export interface ContactSheetOptions extends ToolOptions {
  cols?: number;
  rows?: number;
  sampleFps?: number;
  tileWidth?: number;
}

export interface BuildQaOptions extends ContactSheetOptions {
  warnings?: string[];
  contactSheetName?: string;
}

export interface QaBuildResult {
  report: QaReport;
  contactSheetPath: string | null;
}

export function ffmpegCommand(options: ToolOptions = {}): string {
  return options.ffmpegPath?.trim() || process.env.FFMPEG_PATH?.trim() || "ffmpeg";
}

export function ffprobeCommand(options: ToolOptions = {}): string {
  return options.ffprobePath?.trim() || process.env.FFPROBE_PATH?.trim() || "ffprobe";
}

/** Returns the first line of `command -version` output, or null when not available. */
export async function getToolVersion(command: string, args: string[]): Promise<string | null> {
  try {
    const { stdout } = await execFileAsync(command, args, {
      encoding: "utf8",
      timeout: 15000,
      windowsHide: true,
      maxBuffer: 1024 * 1024,
    });
    const first = String(stdout)
      .split(/\r?\n/)
      .map((line) => line.trim())
      .find(Boolean);
    return first ?? null;
  } catch {
    return null;
  }
}

function round(value: number, digits = 3): number {
  const factor = 10 ** digits;
  return Math.round(value * factor) / factor;
}

function parseRate(value: unknown): number | null {
  if (typeof value !== "string") return null;
  const [numeratorRaw, denominatorRaw] = value.split("/");
  const numerator = Number(numeratorRaw);
  const denominator = Number(denominatorRaw ?? "1");
  if (!Number.isFinite(numerator) || !Number.isFinite(denominator) || denominator === 0) return null;
  const rate = numerator / denominator;
  return Number.isFinite(rate) && rate > 0 ? round(rate, 3) : null;
}

interface FfprobeOutput {
  format?: {
    duration?: string;
    bit_rate?: string;
    size?: string;
  };
  streams?: Array<{
    codec_type?: string;
    codec_name?: string;
    width?: number;
    height?: number;
    avg_frame_rate?: string;
    r_frame_rate?: string;
    duration?: string;
  }>;
}

/** Probes a media file with ffprobe and normalizes the important fields. */
export async function probeMedia(filePath: string, options: ToolOptions = {}): Promise<MediaProbe> {
  const { stdout } = await execFileAsync(
    ffprobeCommand(options),
    ["-v", "error", "-print_format", "json", "-show_format", "-show_streams", filePath],
    { encoding: "utf8", timeout: 60000, windowsHide: true, maxBuffer: 16 * 1024 * 1024 },
  );
  let parsed: FfprobeOutput;
  try {
    parsed = JSON.parse(String(stdout)) as FfprobeOutput;
  } catch {
    throw new Error("Output ffprobe bukan JSON yang valid.");
  }
  const streams = parsed.streams ?? [];
  const video = streams.find((stream) => stream.codec_type === "video");
  const audio = streams.find((stream) => stream.codec_type === "audio");
  const duration = Number(parsed.format?.duration ?? video?.duration);
  const bitRate = Number(parsed.format?.bit_rate);
  const sizeFromDisk = existsSync(filePath) ? statSync(filePath).size : 0;
  const sizeFromProbe = Number(parsed.format?.size ?? 0);

  return MediaProbeSchema.parse({
    durationSec: Number.isFinite(duration) ? round(duration, 3) : null,
    width: typeof video?.width === "number" ? Math.trunc(video.width) : null,
    height: typeof video?.height === "number" ? Math.trunc(video.height) : null,
    fps: parseRate(video?.avg_frame_rate) ?? parseRate(video?.r_frame_rate),
    videoCodec: video?.codec_name ?? null,
    audioCodec: audio?.codec_name ?? null,
    sizeBytes: Math.trunc(sizeFromDisk || (Number.isFinite(sizeFromProbe) ? sizeFromProbe : 0)),
    bitRate: Number.isFinite(bitRate) && bitRate > 0 ? Math.trunc(bitRate) : null,
  });
}

/** Creates a labeled contact sheet (PNG) from evenly sampled frames. */
export async function createContactSheet(
  videoPath: string,
  outputPath: string,
  options: ContactSheetOptions = {},
): Promise<string> {
  mkdirSync(path.dirname(outputPath), { recursive: true });
  const cols = options.cols ?? 3;
  const rows = options.rows ?? 2;
  const sampleFps = options.sampleFps ?? 1;
  const tileWidth = options.tileWidth ?? 270;
  const filter = `fps=${sampleFps},scale=${tileWidth}:-2,tile=${cols}x${rows}:padding=8:margin=8:color=0x0B1324`;
  await execFileAsync(
    ffmpegCommand(options),
    [
      "-y",
      "-hide_banner",
      "-loglevel",
      "error",
      "-i",
      videoPath,
      "-vf",
      filter,
      "-frames:v",
      "1",
      outputPath,
    ],
    { encoding: "utf8", timeout: 120000, windowsHide: true, maxBuffer: 4 * 1024 * 1024 },
  );
  if (!existsSync(outputPath)) throw new Error("Contact sheet tidak terbentuk.");
  return outputPath;
}

/** Probes the rendered video and (best effort) creates its contact sheet. */
export async function buildQaReport(
  videoPath: string,
  outputDir: string,
  options: BuildQaOptions = {},
): Promise<QaBuildResult> {
  const probe = await probeMedia(videoPath, options);
  mkdirSync(outputDir, { recursive: true });
  const sheetName = options.contactSheetName ?? "contact-sheet.png";
  const sheetPath = path.join(outputDir, sheetName);
  let contactSheetPath: string | null = null;
  try {
    await createContactSheet(videoPath, sheetPath, options);
    contactSheetPath = sheetPath;
  } catch {
    contactSheetPath = null;
  }
  const warnings = [...(options.warnings ?? [])];
  if (!probe.audioCodec) warnings.push("Tidak ada audio stream (wajar untuk smoke composition senyap).");
  if (!contactSheetPath) warnings.push("Contact sheet gagal dibuat; cek instalasi FFmpeg.");
  const report = QaReportSchema.parse({
    probe,
    contactSheet: contactSheetPath ? path.basename(contactSheetPath) : null,
    warnings,
    checkedAt: new Date().toISOString(),
  });
  return { report, contactSheetPath };
}
