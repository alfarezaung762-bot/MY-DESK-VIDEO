"use client";

import { useState, type FormEvent } from "react";
import type {
  AspectRatio,
  CatalogResponse,
  EngineId,
  Fps,
  Language,
  Project,
  Resolution,
} from "@mydesk/contracts";
import { apiRequest, errorMessage, ApiError } from "@/lib/api";
import { splitScriptBeats } from "@/lib/format";
import {
  buildProjectPatch,
  isDraftDirty,
  LANGUAGE_LABELS,
  RATIO_LABELS,
  toDraft,
  type ProjectDraft,
} from "@/lib/preview";
import type { Notify } from "@/lib/ui-types";

interface ProjectSettingsProps {
  project: Project;
  catalog: CatalogResponse;
  draft: ProjectDraft;
  onDraftChange: (patch: Partial<ProjectDraft>) => void;
  onSaved: (project: Project) => void;
  onReset: () => void;
  notify: Notify;
}

export function ProjectSettings({
  project,
  catalog,
  draft,
  onDraftChange,
  onSaved,
  onReset,
  notify,
}: ProjectSettingsProps) {
  const [saving, setSaving] = useState(false);
  const [formError, setFormError] = useState<string | null>(null);

  const dirty = isDraftDirty(project, draft);
  const style = catalog.styles.find((item) => item.id === draft.styleId);
  const allowedEngines = style?.enabledEngines ?? [draft.engine];
  const engineInfo = catalog.engines.find((item) => item.id === draft.engine);
  const availableStyles = catalog.styles.filter((item) => item.available || item.id === draft.styleId);
  const beatCount = splitScriptBeats(draft.script).length;

  function handleStyleChange(nextStyleId: string) {
    const nextStyle = catalog.styles.find((item) => item.id === nextStyleId);
    const allowed = nextStyle?.enabledEngines ?? [];
    const nextEngine: EngineId = allowed.includes(draft.engine) ? draft.engine : (allowed[0] ?? draft.engine);
    onDraftChange({ styleId: nextStyleId, engine: nextEngine });
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setFormError(null);
    const title = draft.title.trim();
    if (title.length === 0) {
      setFormError("Judul proyek wajib diisi.");
      return;
    }
    const duration = Math.round(Number(draft.durationSec));
    if (!Number.isFinite(duration) || duration < 3 || duration > 300) {
      setFormError("Durasi target harus antara 3 dan 300 detik.");
      return;
    }
    if (draft.script.length > 20000) {
      setFormError("Naskah maksimal 20.000 karakter.");
      return;
    }
    const cleaned: ProjectDraft = { ...draft, title, durationSec: duration };
    const patch = buildProjectPatch(project, cleaned);
    if (Object.keys(patch).length === 0) {
      onSaved(project);
      notify("Tidak ada perubahan baru untuk disimpan.", "info");
      return;
    }
    setSaving(true);
    try {
      const { project: updated } = await apiRequest<{ project: Project }>(
        `/api/projects/${encodeURIComponent(project.id)}`,
        { method: "PATCH", body: JSON.stringify(patch) },
      );
      onSaved(updated);
      notify("Perubahan proyek tersimpan.", "success");
    } catch (error) {
      if (error instanceof ApiError && error.status === 409) {
        setFormError(errorMessage(error));
      } else {
        setFormError(errorMessage(error));
      }
    } finally {
      setSaving(false);
    }
  }

  function handleReset() {
    setFormError(null);
    onReset();
  }

  return (
    <section className="panel settings-panel" aria-labelledby="settings-title">
      <div className="panel-head">
        <div>
          <h2 id="settings-title">Pengaturan proyek</h2>
          <p className="panel-sub">
            Perubahan langsung memperbarui pratinjau draft. Klik simpan untuk menulis ke proyek.
          </p>
        </div>
        {dirty ? <span className="badge badge-warn">Belum disimpan</span> : <span className="badge">Tersimpan</span>}
      </div>

      <form className="form-stack" onSubmit={(event) => void handleSubmit(event)}>
        <label className="field">
          <span className="field-label">Judul proyek</span>
          <input
            type="text"
            value={draft.title}
            maxLength={80}
            onChange={(event) => onDraftChange({ title: event.target.value })}
            placeholder="Contoh: Tips hemat listrik 15 detik"
            autoComplete="off"
          />
        </label>

        <label className="field">
          <span className="field-label-row">
            <span>Naskah</span>
            <small>
              {beatCount > 0 ? `${beatCount} beat draft` : "Belum ada beat"} · {draft.script.length.toLocaleString("id-ID")} / 20.000
            </small>
          </span>
          <textarea
            value={draft.script}
            rows={8}
            maxLength={20000}
            onChange={(event) => onDraftChange({ script: event.target.value })}
            placeholder={"Tulis naskah atau tempel hasil brainstorming di sini.\n\nPisahkan baris atau kalimat agar menjadi beat draft yang bisa dilompati di timeline."}
            spellCheck
          />
          <span className="field-hint">
            Satu baris atau kalimat menjadi satu beat draft. Timing masih dibagi rata; alignment kata menyusul di fase audio.
          </span>
        </label>

        <div className="field-grid two">
          <label className="field">
            <span className="field-label">Gaya visual</span>
            <select value={draft.styleId} onChange={(event) => handleStyleChange(event.target.value)}>
              {availableStyles.map((item) => (
                <option key={item.id} value={item.id}>
                  {item.name}
                </option>
              ))}
            </select>
          </label>
          <label className="field">
            <span className="field-label">Engine</span>
            <select
              value={draft.engine}
              onChange={(event) => onDraftChange({ engine: event.target.value as EngineId })}
            >
              {allowedEngines.map((engineId) => {
                const info = catalog.engines.find((item) => item.id === engineId);
                return (
                  <option key={engineId} value={engineId}>
                    {info?.name ?? engineId}
                  </option>
                );
              })}
            </select>
            {engineInfo ? (
              <span className={`field-hint ${engineInfo.runtimeReady ? "is-ok" : "is-warn"}`}>
                {engineInfo.runtimeReady
                  ? "Runtime siap untuk smoke render."
                  : `Belum siap: ${engineInfo.runtimeNote}`}
              </span>
            ) : null}
          </label>
        </div>

        <div className="field-grid two">
          <label className="field">
            <span className="field-label">Rasio</span>
            <select
              value={draft.aspectRatio}
              onChange={(event) => onDraftChange({ aspectRatio: event.target.value as AspectRatio })}
            >
              <option value="9:16">{RATIO_LABELS["9:16"]}</option>
              <option value="16:9">{RATIO_LABELS["16:9"]}</option>
            </select>
          </label>
          <label className="field">
            <span className="field-label">Durasi target (detik)</span>
            <input
              type="number"
              min={3}
              max={300}
              step={1}
              value={Number.isFinite(draft.durationSec) ? draft.durationSec : 3}
              onChange={(event) => {
                const value = event.target.valueAsNumber;
                onDraftChange({ durationSec: Number.isFinite(value) ? value : 3 });
              }}
            />
          </label>
        </div>

        <div className="field-grid two">
          <label className="field">
            <span className="field-label">Resolusi target</span>
            <select
              value={draft.targetResolution}
              onChange={(event) => onDraftChange({ targetResolution: event.target.value as Resolution })}
            >
              <option value="1080p">1080p (target produksi)</option>
              <option value="720p">720p (lebih ringan)</option>
            </select>
          </label>
          <label className="field">
            <span className="field-label">FPS target</span>
            <select
              value={draft.targetFps}
              onChange={(event) => onDraftChange({ targetFps: Number(event.target.value) as Fps })}
            >
              <option value={60}>60 fps</option>
              <option value={30}>30 fps</option>
            </select>
          </label>
        </div>

        <label className="field">
          <span className="field-label">Bahasa narasi</span>
          <select
            value={draft.language}
            onChange={(event) => onDraftChange({ language: event.target.value as Language })}
          >
            <option value="id-ID">{LANGUAGE_LABELS["id-ID"]} (default)</option>
            <option value="en-US">{LANGUAGE_LABELS["en-US"]}</option>
            <option value="other">{LANGUAGE_LABELS.other}</option>
          </select>
        </label>

        <p className="settings-note">
          Smoke render selalu 720p30, 5 detik (mengabaikan target di atas). Target 1080p60/1080p30 dipakai untuk render produksi
          pada fase berikutnya. Tidak ada watermark.
        </p>

        {formError ? (
          <p className="form-error" role="alert">
            {formError}
          </p>
        ) : null}

        <div className="settings-actions">
          <button type="submit" className="btn btn-primary" disabled={!dirty || saving}>
            {saving ? "Menyimpan..." : dirty ? "Simpan perubahan" : "Tersimpan"}
          </button>
          {dirty ? (
            <button type="button" className="btn btn-ghost" onClick={handleReset} disabled={saving}>
              Batalkan
            </button>
          ) : null}
        </div>
      </form>
    </section>
  );
}