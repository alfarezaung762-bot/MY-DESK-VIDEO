function pad(value: number, length = 2): string {
  return String(value).padStart(length, "0");
}

/** HH:MM:SS.mmm (or HH:MM:SS without milliseconds). */
export function formatTimecode(seconds: number, withMilliseconds = true): string {
  const safe = Number.isFinite(seconds) ? Math.max(0, seconds) : 0;
  const totalMs = Math.round(safe * 1000);
  const hours = Math.floor(totalMs / 3_600_000);
  const minutes = Math.floor((totalMs % 3_600_000) / 60_000);
  const secs = Math.floor((totalMs % 60_000) / 1000);
  const millis = totalMs % 1000;
  const base = `${pad(hours)}:${pad(minutes)}:${pad(secs)}`;
  return withMilliseconds ? `${base}.${pad(millis, 3)}` : base;
}

/** Short clock for compact chips, e.g. 00:07. */
export function formatClock(seconds: number): string {
  const safe = Number.isFinite(seconds) ? Math.max(0, seconds) : 0;
  const minutes = Math.floor(safe / 60);
  const rest = Math.floor(safe % 60);
  return `${pad(minutes)}:${pad(rest)}`;
}

export function formatDateTime(iso: string): string {
  const date = new Date(iso);
  if (Number.isNaN(date.getTime())) return "-";
  try {
    return new Intl.DateTimeFormat("id-ID", {
      day: "2-digit",
      month: "short",
      hour: "2-digit",
      minute: "2-digit",
    }).format(date);
  } catch {
    return date.toLocaleString();
  }
}

export function formatBytes(bytes: number): string {
  if (!Number.isFinite(bytes) || bytes <= 0) return "0 KB";
  if (bytes < 1024 * 1024) return `${Math.max(1, Math.round(bytes / 1024))} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

export function formatSeconds(seconds: number | null | undefined): string {
  if (seconds === null || seconds === undefined || !Number.isFinite(seconds)) return "-";
  return `${seconds.toFixed(2)} dtk`;
}

/** Splits a script into readable draft beats (lines + sentence endings). */
export function splitScriptBeats(script: string): string[] {
  return script
    .split(/\r?\n+/)
    .flatMap((line) => line.split(/(?<=[.!?…])\s+/))
    .map((part) => part.trim())
    .filter((part) => part.length > 0);
}

export function truncate(text: string, maxLength: number): string {
  if (text.length <= maxLength) return text;
  return `${text.slice(0, Math.max(0, maxLength - 1)).trimEnd()}…`;
}

export function padBeat(value: number): string {
  return String(value).padStart(2, "0");
}
