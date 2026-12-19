import type {
  AspectRatio,
  AudioAsset,
  EngineId,
  Fps,
  Language,
  Project,
  Resolution,
  UpdateProjectInput,
} from "@mydesk/contracts";
import { splitScriptBeats } from "./format";

export const EMPTY_SCRIPT_HINT =
  "Tulis naskah di panel Pengaturan, lalu lihat gerakan draft di sini.";

export const ENGINE_LABELS: Record<EngineId, string> = {
  hyperframes: "HyperFrames",
  remotion: "Remotion",
  "threejs-playwright-ffmpeg": "Three.js + Playwright + FFmpeg",
};

export const RATIO_LABELS: Record<AspectRatio, string> = {
  "9:16": "9:16 · Vertikal",
  "16:9": "16:9 · Horizontal",
};

export const LANGUAGE_LABELS: Record<Language, string> = {
  "id-ID": "Bahasa Indonesia",
  "en-US": "English (US)",
  other: "Bahasa lainnya",
};

export const RESOLUTION_LABELS: Record<Resolution, string> = {
  "1080p": "1080p",
  "720p": "720p",
};

export const FPS_LABELS: Record<Fps, string> = {
  30: "30 fps",
  60: "60 fps",
};

export interface ProjectDraft {
  title: string;
  styleId: string;
  engine: EngineId;
  aspectRatio: AspectRatio;
  targetResolution: Resolution;
  targetFps: Fps;
  durationSec: number;
  language: Language;
  script: string;
}

export interface DraftBeat {
  index: number;
  start: number;
  end: number;
  text: string;
  placeholder?: boolean;
}

export function clamp(value: number, min: number, max: number): number {
  if (!Number.isFinite(value)) return min;
  return Math.min(max, Math.max(min, value));
}

export function easeOutCubic(value: number): number {
  const t = clamp(value, 0, 1);
  return 1 - (1 - t) ** 3;
}

export function toDraft(project: Project): ProjectDraft {
  return {
    title: project.title,
    styleId: project.styleId,
    engine: project.engine,
    aspectRatio: project.aspectRatio,
    targetResolution: project.targetResolution,
    targetFps: project.targetFps,
    durationSec: project.durationSec,
    language: project.language,
    script: project.script,
  };
}

const PATCH_FIELDS: Array<keyof ProjectDraft> = [
  "title",
  "styleId",
  "engine",
  "aspectRatio",
  "targetResolution",
  "targetFps",
  "durationSec",
  "language",
  "script",
];

export function buildProjectPatch(project: Project, draft: ProjectDraft): UpdateProjectInput {
  const patch: Record<string, unknown> = {};
  for (const field of PATCH_FIELDS) {
    if (draft[field] !== project[field]) {
      patch[field] = draft[field];
    }
  }
  return patch as UpdateProjectInput;
}

export function isDraftDirty(project: Project, draft: ProjectDraft): boolean {
  return PATCH_FIELDS.some((field) => draft[field] !== project[field]);
}

/**
 * Divides the script into simple draft beats for the synced preview.
 * Timing is an even split for now; word/sentence alignment is a later phase.
 */
export function buildBeats(script: string, durationSec: number): DraftBeat[] {
  const duration = Number.isFinite(durationSec) && durationSec > 0 ? durationSec : 1;
  const parts = splitScriptBeats(script);
  const placeholder = parts.length === 0;
  const texts = placeholder ? [EMPTY_SCRIPT_HINT] : parts;
  return texts.map((text, i) => ({
    index: i + 1,
    start: (duration * i) / texts.length,
    end: (duration * (i + 1)) / texts.length,
    text,
    ...(placeholder ? { placeholder: true } : {}),
  }));
}

export function findActiveBeat(beats: DraftBeat[], timeSec: number): DraftBeat {
  const fallback: DraftBeat = { index: 1, start: 0, end: 1, text: EMPTY_SCRIPT_HINT, placeholder: true };
  if (beats.length === 0) return fallback;
  const found = beats.find((beat) => timeSec >= beat.start && timeSec < beat.end);
  return found ?? beats[beats.length - 1] ?? fallback;
}

/** Audio (when active) is the master timeline; otherwise the project target duration is used. */
export function resolveDuration(
  audioMode: Project["audioMode"],
  audio: AudioAsset | null,
  audioDurationSec: number | null,
  targetDurationSec: number,
): number {
  const target = Number.isFinite(targetDurationSec) && targetDurationSec > 0 ? targetDurationSec : 1;
  if (audioMode === "user-recording" && audio) {
    const duration =
      audioDurationSec !== null && Number.isFinite(audioDurationSec) && audioDurationSec > 0
        ? audioDurationSec
        : audio.durationSec;
    if (duration !== null && Number.isFinite(duration) && duration > 0) return duration;
  }
  return target;
}

/** Approximate smoke output dimensions for the 720p30 / 5s smoke render. */
export function smokeDimensions(ratio: AspectRatio): { width: number; height: number } {
  return ratio === "16:9" ? { width: 1280, height: 720 } : { width: 720, height: 1280 };
}

/** Headline sizing class for the draft stage based on beat length. */
export function headlineSizeClass(text: string): "lg" | "md" | "sm" | "xs" {
  const length = text.trim().length;
  if (length <= 42) return "lg";
  if (length <= 88) return "md";
  if (length <= 150) return "sm";
  return "xs";
}
