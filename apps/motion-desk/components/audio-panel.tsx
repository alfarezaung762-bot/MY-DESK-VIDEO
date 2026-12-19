"use client";

import { useId, useRef, useState, type ChangeEvent, type DragEvent } from "react";
import type { AudioMode, Project } from "@mydesk/contracts";
import { apiRequest, errorMessage, uploadProjectAudio } from "@/lib/api";
import { formatBytes, formatSeconds } from "@/lib/format";
import type { Notify } from "@/lib/ui-types";

interface AudioPanelProps {
  project: Project;
  onProjectUpdated: (project: Project) => void;
  notify: Notify;
}

const MAX_UPLOAD_BYTES = 50 * 1024 * 1024;

const MODE_OPTIONS: Array<{ value: AudioMode; label: string; hint?: string; disabled?: boolean }> = [
  { value: "none", label: "Tanpa narasi" },
  { value: "user-recording", label: "Rekaman saya (audio lokal)" },
  { value: "tts-local", label: "TTS lokal", hint: "belum tersedia", disabled: true },
  { value: "edge-tts-online", label: "Edge TTS", hint: "online · belum diaktifkan", disabled: true },
];

export function AudioPanel({ project, onProjectUpdated, notify }: AudioPanelProps) {
  const inputId = useId();
  const inputRef = useRef<HTMLInputElement>(null);
  const [uploading, setUploading] = useState(false);
  const [busyMode, setBusyMode] = useState(false);
  const [panelError, setPanelError] = useState<string | null>(null);
  const [dragOver, setDragOver] = useState(false);

  const audio = project.audio;
  const busy = uploading || busyMode;

  async function handleFile(file: File | null | undefined) {
    if (!file || busy) return;
    setPanelError(null);
    if (file.size === 0) {
      setPanelError("File audio kosong.");
      return;
    }
    if (file.size > MAX_UPLOAD_BYTES) {
      setPanelError("Ukuran file melebihi batas 50 MB.");
      return;
    }
    setUploading(true);
    try {
      const { project: updated } = await uploadProjectAudio(project.id, file);
      onProjectUpdated(updated);
      notify("Audio berhasil diunggah dan dijadikan narasi proyek.", "success");
    } catch (error) {
      setPanelError(errorMessage(error));
    } finally {
      setUploading(false);
      if (inputRef.current) inputRef.current.value = "";
    }
  }

  function handleInputChange(event: ChangeEvent<HTMLInputElement>) {
    void handleFile(event.target.files?.[0]);
  }

  function handleDrop(event: DragEvent<HTMLLabelElement>) {
    event.preventDefault();
    setDragOver(false);
    void handleFile(event.dataTransfer.files?.[0]);
  }

  async function handleModeChange(mode: AudioMode) {
    if (busy || mode === project.audioMode) return;
    setPanelError(null);
    if (mode === "none" && audio) {
      const confirmed = window.confirm(
        "Mengubah ke 'Tanpa narasi' akan menghapus file audio dari proyek ini. Lanjutkan?",
      );
      if (!confirmed) return;
    }
    setBusyMode(true);
    try {
      const { project: updated } = await apiRequest<{ project: Project }>(
        `/api/projects/${encodeURIComponent(project.id)}`,
        { method: "PATCH", body: JSON.stringify({ audioMode: mode }) },
      );
      onProjectUpdated(updated);
      notify(
        mode === "none"
          ? audio
            ? "Mode narasi diubah ke tanpa narasi; file audio dihapus."
            : "Mode narasi diubah ke tanpa narasi."
          : "Mode narasi: rekaman pengguna.",
        "success",
      );
    } catch (error) {
      setPanelError(errorMessage(error));
    } finally {
      setBusyMode(false);
    }
  }

  async function handleDeleteAudio() {
    if (busy || !audio) return;
    const confirmed = window.confirm(`Hapus file audio "${audio.originalName}" dari proyek ini?`);
    if (!confirmed) return;
    setPanelError(null);
    setBusyMode(true);
    try {
      const { project: updated } = await apiRequest<{ project: Project }>(
        `/api/projects/${encodeURIComponent(project.id)}/audio`,
        { method: "DELETE" },
      );
      onProjectUpdated(updated);
      notify("File audio dihapus dari proyek.", "success");
    } catch (error) {
      setPanelError(errorMessage(error));
    } finally {
      setBusyMode(false);
    }
  }

  return (
    <section className="panel audio-panel" aria-labelledby="audio-title">
      <div className="panel-head">
        <div>
          <h2 id="audio-title">Voice-over</h2>
          <p className="panel-sub">
            File audio tetap di folder proyek lokal. Saat mode rekaman aktif, audio menjadi master durasi pratinjau.
          </p>
        </div>
        <span className="badge">{audio ? "Audio ada" : "Belum ada"}</span>
      </div>

      {audio ? (
        <div className="audio-card">
          <div className="audio-wave" aria-hidden="true">
            <span />
            <span />
            <span />
            <span />
            <span />
            <span />
            <span />
          </div>
          <div className="audio-meta">
            <strong title={audio.originalName}>{audio.originalName}</strong>
            <small>
              {formatSeconds(audio.durationSec)} · {formatBytes(audio.sizeBytes)} · {audio.mimeType}
            </small>
          </div>
          <button
            type="button"
            className="icon-btn"
            onClick={() => void handleDeleteAudio()}
            disabled={busy}
            title="Hapus audio"
            aria-label="Hapus audio dari proyek"
          >
            <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">
              <path
                d="M9 3h6m-8 4h10m-9 0 .7 11.2a2 2 0 0 0 2 1.8h4.6a2 2 0 0 0 2-1.8L18 7M10 11v5m4-5v5"
                fill="none"
                stroke="currentColor"
                strokeWidth="1.7"
                strokeLinecap="round"
              />
            </svg>
          </button>
        </div>
      ) : (
        <p className="empty-inline">Belum ada file audio. Unggah rekaman untuk menyinkronkan pratinjau dengan suara.</p>
      )}

      <label
        htmlFor={inputId}
        className={`audio-drop ${dragOver ? "is-dragover" : ""} ${uploading ? "is-uploading" : ""}`}
        onDragOver={(event) => {
          event.preventDefault();
          setDragOver(true);
        }}
        onDragLeave={() => setDragOver(false)}
        onDrop={handleDrop}
      >
        <input
          ref={inputRef}
          id={inputId}
          className="sr-only"
          type="file"
          accept=".wav,.mp3,.m4a,.aac,.ogg,.flac,.webm,audio/*"
          onChange={handleInputChange}
          disabled={busy}
        />
        <span className="audio-drop-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="22" height="22">
            <path
              d="M12 16V4m0 0L7.5 8.5M12 4l4.5 4.5M5 15.5v2.2A2.3 2.3 0 0 0 7.3 20h9.4a2.3 2.3 0 0 0 2.3-2.3v-2.2"
              fill="none"
              stroke="currentColor"
              strokeWidth="1.8"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
          </svg>
        </span>
        <span className="audio-drop-text">
          <strong>{uploading ? "Mengunggah audio..." : audio ? "Tarik file lain atau klik untuk ganti audio" : "Tarik file audio ke sini atau klik untuk memilih"}</strong>
          <small>WAV, MP3, M4A, AAC, OGG, FLAC, WebM · maks 50 MB · diproses lokal</small>
        </span>
      </label>

      {panelError ? (
        <p className="form-error" role="alert">
          {panelError}
        </p>
      ) : null}

      <fieldset className="audio-mode" disabled={busy}>
        <legend className="field-label">Mode narasi</legend>
        <div className="radio-list">
          {MODE_OPTIONS.map((option) => (
            <label
              key={option.value}
              className={`radio-row ${option.disabled ? "is-disabled" : ""} ${project.audioMode === option.value ? "is-selected" : ""}`}
            >
              <input
                type="radio"
                name={`audio-mode-${project.id}`}
                value={option.value}
                checked={project.audioMode === option.value}
                disabled={option.disabled}
                onChange={() => void handleModeChange(option.value)}
              />
              <span>{option.label}</span>
              {option.hint ? <small>{option.hint}</small> : null}
            </label>
          ))}
        </div>
        {project.audioMode === "user-recording" && !audio ? (
          <p className="field-hint is-warn">Unggah file audio agar mode rekaman pengguna aktif di pratinjau.</p>
        ) : null}
        {project.audioMode === "none" && audio ? (
          <p className="field-hint is-warn">Mode narasi sedang nonaktif, tetapi file audio masih tersimpan.</p>
        ) : null}
        {project.audioMode === "none" && !audio ? (
          <p className="field-hint">Pratinjau memakai durasi target proyek tanpa suara.</p>
        ) : null}
      </fieldset>
    </section>
  );
}