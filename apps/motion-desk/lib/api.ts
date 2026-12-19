import type { AudioAsset, Project } from "@mydesk/contracts";

export const WORKER_URL = (process.env.NEXT_PUBLIC_WORKER_URL ?? "http://127.0.0.1:4310").replace(/\/+$/, "");

export class ApiError extends Error {
  readonly status: number;
  readonly issues: Array<{ path?: string; message?: string }>;

  constructor(message: string, status: number, issues: Array<{ path?: string; message?: string }> = []) {
    super(message);
    this.name = "ApiError";
    this.status = status;
    this.issues = issues;
  }
}

export function workerAsset(path: string | null | undefined): string {
  if (!path) return "";
  if (/^https?:\/\//i.test(path)) return path;
  return `${WORKER_URL}${path.startsWith("/") ? path : `/${path}`}`;
}

export function errorMessage(error: unknown): string {
  if (error instanceof Error) return error.message;
  return String(error);
}

interface ErrorPayload {
  error?: string;
  issues?: Array<{ path?: string; message?: string }>;
}

function toApiError(status: number, payload: unknown): ApiError {
  const errorPayload = payload as ErrorPayload | null;
  let message = errorPayload?.error ?? `Permintaan gagal (HTTP ${status}).`;
  const issues = Array.isArray(errorPayload?.issues) ? errorPayload.issues : [];
  if (issues.length > 0) {
    const details = issues
      .map((issue) => `${issue.path ? `${issue.path}: ` : ""}${issue.message ?? "tidak valid"}`)
      .join("; ");
    message = `${message} ${details}`;
  }
  return new ApiError(message, status, issues);
}

async function parsePayload(response: Response): Promise<unknown> {
  const text = await response.text();
  if (text.length === 0) return null;
  try {
    return JSON.parse(text) as unknown;
  } catch {
    return null;
  }
}

export async function apiRequest<T>(path: string, init: RequestInit = {}): Promise<T> {
  const headers = new Headers(init.headers);
  if (init.body !== undefined && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }
  let response: Response;
  try {
    response = await fetch(`${WORKER_URL}${path}`, { ...init, headers, cache: "no-store" });
  } catch {
    throw new ApiError(
      "Worker lokal tidak dapat dihubungi. Pastikan `pnpm dev:worker` (atau `pnpm dev`) berjalan di http://127.0.0.1:4310.",
      0,
    );
  }
  const payload = await parsePayload(response);
  if (!response.ok) throw toApiError(response.status, payload);
  return payload as T;
}

/** Uploads an audio file as raw body (no multipart) to the local worker. */
export async function uploadProjectAudio(
  projectId: string,
  file: File,
): Promise<{ project: Project; audio: AudioAsset }> {
  const encodedId = encodeURIComponent(projectId);
  const encodedName = encodeURIComponent(file.name || "audio");
  let response: Response;
  try {
    response = await fetch(`${WORKER_URL}/api/projects/${encodedId}/audio?filename=${encodedName}`, {
      method: "POST",
      headers: { "Content-Type": file.type || "application/octet-stream" },
      body: file,
    });
  } catch {
    throw new ApiError(
      "Worker lokal tidak dapat dihubungi. Pastikan `pnpm dev:worker` (atau `pnpm dev`) berjalan di http://127.0.0.1:4310.",
      0,
    );
  }
  const payload = await parsePayload(response);
  if (!response.ok) throw toApiError(response.status, payload);
  return payload as { project: Project; audio: AudioAsset };
}
