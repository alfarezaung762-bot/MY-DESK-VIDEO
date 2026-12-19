"use client";

import { useState, type FormEvent } from "react";
import type {
  AspectRatio,
  CatalogResponse,
  EngineId,
  Fps,
  HealthResponse,
  Language,
  Project,
  Resolution,
} from "@mydesk/contracts";
import { apiRequest, errorMessage } from "@/lib/api";
import { formatDateTime, formatSeconds, truncate } from "@/lib/format";
import {
  ENGINE_ROLE_LABELS,
  ENGINE_SHORT_LABELS,
  LIFECYCLE_LABELS,
} from "@/lib/labels";
import { LANGUAGE_LABELS, RATIO_LABELS } from "@/lib/preview";
import type { Notify } from "@/lib/ui-types";

interface DashboardProps {
  health: HealthResponse;
  catalog: CatalogResponse;
  projects: Project[];
  openingId: string | null;
  onOpenProject: (id: string) => void;
  onCreated: (project: Project) => void;
  notify: Notify;
}

function statusTone(ok: boolean): string {
  return ok ? "is-ok" : "is-warn";
}

export function Dashboard({
  health,
  catalog,
  projects,
  openingId,
  onOpenProject,
  onCreated,
  notify,
}: DashboardProps) {
  const availableStyles = catalog.styles.filter((item) => item.available);
  const defaultStyle =
    catalog.styles.find((item) => item.available && item.defaultEnabled) ?? availableStyles[0] ?? null;

  const [title, setTitle] = useState("Video baru");
  const [styleId, setStyleId] = useState(defaultStyle?.id ?? "");
  const [engineChoice, setEngineChoice] = useState<EngineId>("hyperframes");
  const [aspectRatio, setAspectRatio] = useState<AspectRatio>("9:16");
  const [targetResolution, setTargetResolution] = useState<Resolution>("1080p");
  const [targetFps, setTargetFps] = useState<Fps>(60);
  const [durationSec, setDurationSec] = useState(15);
  const [language, setLanguage] = useState<Language>("id-ID");
  const [submitting, setSubmitting] = useState(false);
  const [createError, setCreateError] = useState<string | null>(null);

  const selectedStyle = catalog.styles.find((item) => item.id === styleId) ?? null;
  const compatibleEngines = selectedStyle?.enabledEngines ?? [];
  const engine: EngineId = compatibleEngines.includes(engineChoice)
    ? engineChoice
    : (compatibleEngines[0] ?? "hyperframes");

  const readyEngines = catalog.engines.filter((item) => item.runtimeReady).length;
  const demoStyle = defaultStyle ?? catalog.styles[0] ?? null;

  async function handleCreate(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (submitting) return;
    setCreateError(null);
    const trimmed = title.trim();
    if (trimmed.length === 0) {
      setCreateError("Judul proyek wajib diisi.");
      return;
    }
    const duration = Math.round(Number(durationSec));
    if (!Number.isFinite(duration) || duration < 3 || duration > 300) {
      setCreateError("Durasi harus antara 3 dan 300 detik.");
      return;
    }
    if (!selectedStyle || !selectedStyle.available) {
      setCreateError("Pilih gaya visual yang tersedia terlebih dahulu.");
      return;
    }
    setSubmitting(true);
    try {
      const { project } = await apiRequest<{ project: Project }>("/api/projects", {
        method: "POST",
        body: JSON.stringify({
          title: trimmed,
          styleId: selectedStyle.id,
          engine,
          aspectRatio,
          targetResolution,
          targetFps,
          durationSec: duration,
          language,
          script: "",
        }),
      });
      notify(`Proyek "${project.title}" dibuat.`, "success");
      onCreated(project);
    } catch (error) {
      setCreateError(errorMessage(error));
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <div className="dashboard">
      <section className="hero">
        <div className="hero-copy">
          <span className="eyebrow">Workspace video lokal-first</span>
          <h1>
            Dari ide ke <span className="grad-text">video 9:16</span> tanpa keluar dari PC ini.
          </h1>
          <p className="hero-lead">
            Pilih gaya visual dan engine, tulis naskah, unggah voice-over, lalu pratinjau gerak draft dan catat
            revisi per detik. Semua file proyek tersimpan lokal; tidak ada API key yang dibutuhkan.
          </p>
          <div className="hero-chips">
            <span className="chip">9:16 default</span>
            <span className="chip">Bahasa Indonesia</span>
            <span className="chip">Target 1080p60</span>
            <span className="chip">Tanpa watermark</span>
          </div>
        </div>

        <div className="hero-visual" aria-hidden="true">
          <div
            className="hero-phone"
            style={{
              background: demoStyle?.tokens.background ?? "#0B1324",
              fontFamily: demoStyle?.tokens.fontFamily,
            }}
          >
            <div
              className="hero-phone-orb"
              style={{ background: demoStyle?.tokens.accentSecondary ?? "#4CC9F0" }}
            />
            <div
              className="hero-phone-orb is-second"
              style={{ background: demoStyle?.tokens.accent ?? "#FFB703" }}
            />
            <span className="hero-phone-tag">Beat 01 · 9:16</span>
            <strong>Ide di kepalamu jadi video yang bisa diputar.</strong>
            <div className="hero-phone-bars">
              <span />
              <span />
              <span />
            </div>
            <div className="hero-phone-foot">
              <span>00:00:03.200</span>
              <span>Premiere lokal</span>
            </div>
          </div>
          <span className="hero-float hero-float-a">Naskah → beat draft</span>
          <span className="hero-float hero-float-b">Revisi @ 00:00:07.400</span>
          <span className="hero-float hero-float-c">QA: ffprobe + contact sheet</span>
        </div>
      </section>

      <div className="hero-stats">
        <div className="stat-card">
          <span className="stat-label">Gaya tersedia</span>
          <strong>
            {availableStyles.length}
            <small> / {catalog.styles.length}</small>
          </strong>
          <span className="stat-note">Kandidat berbayar tetap nonaktif</span>
        </div>
        <div className="stat-card">
          <span className="stat-label">Runtime engine siap</span>
          <strong>
            {readyEngines}
            <small> / {catalog.engines.length}</small>
          </strong>
          <span className="stat-note">HyperFrames utama · Remotion kedua</span>
        </div>
        <div className="stat-card">
          <span className="stat-label">Proyek tersimpan</span>
          <strong>{projects.length}</strong>
          <span className="stat-note">Di folder data lokal</span>
        </div>
      </div>

      <div className="dash-grid">
        <section className="panel create-panel" aria-labelledby="create-title">
          <div className="panel-head">
            <div>
              <span className="eyebrow">Buat proyek</span>
              <h2 id="create-title">Mulai video baru</h2>
              <p className="panel-sub">
                Default sudah cocok untuk Shorts/TikTok/Reels: 9:16, Bahasa Indonesia, target 1080p60.
              </p>
            </div>
          </div>

          <form className="form-stack" onSubmit={(event) => void handleCreate(event)}>
            <label className="field">
              <span className="field-label">Judul proyek</span>
              <input
                type="text"
                value={title}
                onChange={(event) => setTitle(event.target.value)}
                maxLength={80}
                placeholder="Contoh: Tips hemat listrik 15 detik"
                autoComplete="off"
                required
              />
            </label>

            <div className="field" role="group" aria-label="Pilihan gaya visual">
              <span className="field-label">Gaya visual</span>
              <div className="style-grid">
                {catalog.styles.map((style) => {
                  const selected = style.id === styleId && style.available;
                  const disabled = !style.available;
                  return (
                    <button
                      key={style.id}
                      type="button"
                      className={`style-card ${selected ? "is-selected" : ""} ${disabled ? "is-disabled" : ""}`}
                      onClick={() => {
                        if (!disabled) setStyleId(style.id);
                      }}
                      disabled={disabled}
                      aria-pressed={selected}
                      title={disabled ? "Belum tersedia di prototipe (kandidat opsional)." : style.summary}
                    >
                      <span className="style-card-top">
                        <span className="style-swatches" aria-hidden="true">
                          <i style={{ background: style.tokens.background }} />
                          <i style={{ background: style.tokens.surface }} />
                          <i style={{ background: style.tokens.accent }} />
                          <i style={{ background: style.tokens.accentSecondary }} />
                          <i style={{ background: style.tokens.ink }} />
                        </span>
                        {selected ? (
                          <span className="style-check" aria-hidden="true">
                            ✓
                          </span>
                        ) : null}
                      </span>
                      <span className="style-card-title">
                        <strong>{style.name}</strong>
                      </span>
                      <span className="style-card-desc">{style.summary}</span>
                      <span className="style-card-meta">
                        <span className={`tag status-${style.status}`}>{LIFECYCLE_LABELS[style.status]}</span>
                        {style.requiresPaidService ? <span className="tag tag-warn">Berbayar</span> : null}
                        {disabled ? (
                          <span className="style-card-off">Belum tersedia</span>
                        ) : (
                          <span className="style-card-engines">
                            {style.enabledEngines.map((id) => ENGINE_SHORT_LABELS[id]).join(" · ")}
                          </span>
                        )}
                      </span>
                    </button>
                  );
                })}
              </div>
              <span className="field-hint">
                Hanya gaya yang tersedia di katalog yang bisa dipilih. Cinematic AI Footage tetap kandidat opsional
                dan nonaktif sampai adapter serta audit biayanya selesai.
              </span>
            </div>

            <div className="field-grid two">
              <div className="field" role="group" aria-label="Pilihan engine">
                <span className="field-label">Engine</span>
                <div className="segmented">
                  {compatibleEngines.map((id) => {
                    const info = catalog.engines.find((item) => item.id === id);
                    const selected = engine === id;
                    return (
                      <button
                        key={id}
                        type="button"
                        className={`segment ${selected ? "is-selected" : ""}`}
                        aria-pressed={selected}
                        onClick={() => setEngineChoice(id)}
                      >
                        <span>{info?.name ?? id}</span>
                        <small>
                          {info ? ENGINE_ROLE_LABELS[info.role] : "Engine"} ·{" "}
                          {info?.runtimeReady ? "siap" : "belum siap"}
                        </small>
                      </button>
                    );
                  })}
                </div>
                <span className="field-hint">
                  Engine dipilih eksplisit dan tidak diganti diam-diam. Render tetap lewat worker lokal.
                </span>
              </div>

              <div className="field" role="group" aria-label="Pilihan rasio">
                <span className="field-label">Rasio</span>
                <div className="segmented">
                  {(["9:16", "16:9"] as const).map((ratio) => (
                    <button
                      key={ratio}
                      type="button"
                      className={`segment ${aspectRatio === ratio ? "is-selected" : ""}`}
                      aria-pressed={aspectRatio === ratio}
                      onClick={() => setAspectRatio(ratio)}
                    >
                      <span>{ratio}</span>
                      <small>{ratio === "9:16" ? "Vertikal · default" : "Horizontal"}</small>
                    </button>
                  ))}
                </div>
              </div>
            </div>

            <div className="field-grid four">
              <label className="field">
                <span className="field-label">Resolusi target</span>
                <select
                  value={targetResolution}
                  onChange={(event) => setTargetResolution(event.target.value as Resolution)}
                >
                  <option value="1080p">1080p</option>
                  <option value="720p">720p</option>
                </select>
              </label>
              <label className="field">
                <span className="field-label">FPS target</span>
                <select
                  value={targetFps}
                  onChange={(event) => setTargetFps(Number(event.target.value) as Fps)}
                >
                  <option value={60}>60 fps</option>
                  <option value={30}>30 fps</option>
                </select>
              </label>
              <label className="field">
                <span className="field-label">Durasi (detik)</span>
                <input
                  type="number"
                  min={3}
                  max={300}
                  step={1}
                  value={durationSec}
                  onChange={(event) => {
                    const value = event.target.valueAsNumber;
                    setDurationSec(Number.isFinite(value) ? value : 3);
                  }}
                />
              </label>
              <label className="field">
                <span className="field-label">Bahasa</span>
                <select
                  value={language}
                  onChange={(event) => setLanguage(event.target.value as Language)}
                >
                  <option value="id-ID">{LANGUAGE_LABELS["id-ID"]}</option>
                  <option value="en-US">{LANGUAGE_LABELS["en-US"]}</option>
                  <option value="other">{LANGUAGE_LABELS.other}</option>
                </select>
              </label>
            </div>

            {createError ? (
              <p className="form-error" role="alert">
                {createError}
              </p>
            ) : null}

            <div className="create-actions">
              <button type="submit" className="btn btn-primary btn-lg" disabled={submitting}>
                {submitting ? "Membuat proyek..." : "Buat proyek & buka workspace"}
                {!submitting ? (
                  <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">
                    <path
                      d="M5 12h13m0 0-5.5-5.5M18 12l-5.5 5.5"
                      fill="none"
                      stroke="currentColor"
                      strokeWidth="2"
                      strokeLinecap="round"
                      strokeLinejoin="round"
                    />
                  </svg>
                ) : null}
              </button>
              <span className="create-note">
                Tersimpan di folder data lokal · tidak ada unggahan otomatis ke internet
              </span>
            </div>
          </form>
        </section>

        <div className="dash-side">
          <section className="panel status-panel" aria-labelledby="status-title">
            <div className="panel-head">
              <div>
                <h2 id="status-title">Status sistem</h2>
                <p className="panel-sub">Diperiksa dari worker lokal, tanpa instalasi otomatis.</p>
              </div>
              <span className="badge badge-ok">Terhubung</span>
            </div>
            <ul className="status-list">
              <li className="status-row">
                <span className={`status-dot ${statusTone(health.tools.ffmpeg.available)}`} aria-hidden="true" />
                <span className="status-name">FFmpeg</span>
                <span className="status-detail">
                  {health.tools.ffmpeg.available
                    ? health.tools.ffmpeg.version ?? "terdeteksi"
                    : "tidak ditemukan di PATH"}
                </span>
              </li>
              <li className="status-row">
                <span className={`status-dot ${statusTone(health.tools.ffprobe.available)}`} aria-hidden="true" />
                <span className="status-name">FFprobe</span>
                <span className="status-detail">
                  {health.tools.ffprobe.available
                    ? health.tools.ffprobe.version ?? "terdeteksi"
                    : "tidak ditemukan di PATH"}
                </span>
              </li>
              {catalog.engines.map((engineInfo) => (
                <li className="status-row" key={engineInfo.id}>
                  <span className={`status-dot ${statusTone(engineInfo.runtimeReady)}`} aria-hidden="true" />
                  <span className="status-name">{engineInfo.name}</span>
                  <span className="status-detail">
                    {engineInfo.runtimeReady ? engineInfo.runtimeNote : engineInfo.runtimeNote}
                  </span>
                </li>
              ))}
              <li className="status-row is-path">
                <span className="status-dot is-info" aria-hidden="true" />
                <span className="status-name">Data lokal</span>
                <code className="status-detail" title={health.dataDir}>
                  {health.dataDir}
                </code>
              </li>
            </ul>
          </section>

          <section className="panel flow-panel" aria-labelledby="flow-title">
            <div className="panel-head">
              <div>
                <h2 id="flow-title">Alur kerja lokal</h2>
                <p className="panel-sub">Tanpa LLM API, tanpa akun, tanpa MCP di jalur render.</p>
              </div>
            </div>
            <ol className="flow-list">
              <li>
                <span className="flow-num">1</span>
                <div>
                  <strong>Pilih gaya &amp; engine</strong>
                  <p>Style pack menentukan token warna, tipografi, dan gerak draft.</p>
                </div>
              </li>
              <li>
                <span className="flow-num">2</span>
                <div>
                  <strong>Tulis naskah + audio</strong>
                  <p>Naskah dipecah menjadi beat draft; audio lokal menjadi master waktu pratinjau.</p>
                </div>
              </li>
              <li>
                <span className="flow-num">3</span>
                <div>
                  <strong>Revisi per timestamp</strong>
                  <p>Klik waktu di timeline, catat perubahan, dan tandai selesai bila sudah ditangani.</p>
                </div>
              </li>
              <li>
                <span className="flow-num">4</span>
                <div>
                  <strong>Render smoke + QA</strong>
                  <p>Worker memanggil runtime terisolasi, lalu memeriksa MP4 dengan ffprobe dan contact sheet.</p>
                </div>
              </li>
            </ol>
          </section>
        </div>
      </div>

      <section className="panel projects-panel" aria-labelledby="projects-title">
        <div className="panel-head">
          <div>
            <h2 id="projects-title">Proyek terbaru</h2>
            <p className="panel-sub">
              Proyek dibaca dari folder data lokal. Klik kartu untuk membuka workspace.
            </p>
          </div>
          <span className="count-pill">{projects.length} proyek</span>
        </div>

        {projects.length === 0 ? (
          <div className="empty-state">
            <div className="empty-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" width="26" height="26">
                <path
                  d="M4 6.5A2.5 2.5 0 0 1 6.5 4h4l2 2.5h5A2.5 2.5 0 0 1 20 9v8.5a2.5 2.5 0 0 1-2.5 2.5h-11A2.5 2.5 0 0 1 4 17.5v-11Z"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth="1.7"
                  strokeLinejoin="round"
                />
              </svg>
            </div>
            <strong>Belum ada proyek</strong>
            <p>Isi formulir di atas untuk membuat proyek pertama. Folder proyek akan muncul di data lokal.</p>
          </div>
        ) : (
          <div className="project-grid">
            {projects.map((project) => {
              const projectStyle = catalog.styles.find((item) => item.id === project.styleId);
              const accent = projectStyle?.tokens.accent ?? "#FFB703";
              const scriptPreview = project.script.trim().replace(/\s+/g, " ");
              return (
                <button
                  key={project.id}
                  type="button"
                  className="project-card"
                  onClick={() => onOpenProject(project.id)}
                  disabled={openingId === project.id}
                >
                  <span className="project-card-accent" style={{ background: accent }} aria-hidden="true" />
                  <span className="project-card-head">
                    <strong>{project.title}</strong>
                    <span className="project-open">
                      {openingId === project.id ? "Membuka..." : "Buka →"}
                    </span>
                  </span>
                  <span className="project-script">
                    {scriptPreview ? truncate(scriptPreview, 96) : "Belum ada naskah."}
                  </span>
                  <span className="project-meta">
                    <span className="badge badge-style">
                      <span className="badge-swatch" style={{ background: accent }} aria-hidden="true" />
                      {projectStyle?.name ?? project.styleId}
                    </span>
                    <span className="badge">{ENGINE_SHORT_LABELS[project.engine]}</span>
                    <span className="badge">{project.aspectRatio}</span>
                    <span className="badge">{formatSeconds(project.audio?.durationSec ?? project.durationSec)}</span>
                  </span>
                  <span className="project-foot">
                    <span>Diperbarui {formatDateTime(project.updatedAt)}</span>
                    <span>{RATIO_LABELS[project.aspectRatio]}</span>
                  </span>
                </button>
              );
            })}
          </div>
        )}
      </section>
    </div>
  );
}