import type {
  AudioMode,
  EngineId,
  JobStatus,
  Language,
  LifecycleStatus,
  RenderJob,
  RevisionScope,
  RevisionStatus,
  StyleTokens,
} from "@mydesk/contracts";

export const LIFECYCLE_LABELS: Record<LifecycleStatus, string> = {
  candidate: "Kandidat",
  audited: "Teraudit",
  prototype: "Prototipe",
  verified: "Terverifikasi",
  planned: "Direncanakan",
};

export const ENGINE_ROLE_LABELS: Record<"primary" | "secondary" | "experimental", string> = {
  primary: "Utama",
  secondary: "Kedua",
  experimental: "Eksperimen",
};

export const JOB_STATUS_LABELS: Record<JobStatus, string> = {
  queued: "Menunggu",
  running: "Berjalan",
  succeeded: "Selesai",
  failed: "Gagal",
};

export const SCOPE_LABELS: Record<RevisionScope, string> = {
  all: "Semua",
  visual: "Visual",
  motion: "Gerak",
  text: "Teks",
  audio: "Audio",
};

export const REVISION_STATUS_LABELS: Record<RevisionStatus, string> = {
  open: "Terbuka",
  resolved: "Selesai",
};

export const AUDIO_MODE_LABELS: Record<AudioMode, string> = {
  none: "Tanpa narasi",
  "user-recording": "Rekaman pengguna",
  "tts-local": "TTS lokal",
  "edge-tts-online": "Edge TTS (online)",
};

export const LANGUAGE_SHORT_LABELS: Record<Language, string> = {
  "id-ID": "ID",
  "en-US": "EN",
  other: "Lainnya",
};

export const ENGINE_SHORT_LABELS: Record<EngineId, string> = {
  hyperframes: "HyperFrames",
  remotion: "Remotion",
  "threejs-playwright-ffmpeg": "Three.js",
};

export const FALLBACK_TOKENS: StyleTokens = {
  background: "#0B1324",
  surface: "#17233B",
  accent: "#FFB703",
  accentSecondary: "#4CC9F0",
  ink: "#F8FAFC",
  muted: "#9FB0C7",
  fontFamily: "Segoe UI, system-ui, sans-serif",
  cornerRadius: 24,
  motion: "snappy",
};

export function isActiveJob(job: RenderJob): boolean {
  return job.status === "queued" || job.status === "running";
}

export function formatJobElapsed(job: RenderJob): string | null {
  if (!job.startedAt) return null;
  const start = new Date(job.startedAt).getTime();
  const end = job.finishedAt ? new Date(job.finishedAt).getTime() : Date.now();
  if (!Number.isFinite(start) || !Number.isFinite(end) || end < start) return null;
  const seconds = (end - start) / 1000;
  if (seconds < 60) return `${seconds.toFixed(1)} dtk`;
  const minutes = Math.floor(seconds / 60);
  return `${minutes}m ${Math.round(seconds % 60)}d`;
}
