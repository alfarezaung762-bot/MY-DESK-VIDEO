"use client";

import { useEffect, useState, type Dispatch, type SetStateAction } from "react";
import type { CatalogResponse, Project, ProjectDetail, RenderJob } from "@mydesk/contracts";
import { apiRequest, errorMessage, workerAsset } from "@/lib/api";
import { formatBytes, formatDateTime, formatSeconds } from "@/lib/format";
import {
  ENGINE_SHORT_LABELS,
  formatJobElapsed,
  isActiveJob,
  JOB_STATUS_LABELS,
} from "@/lib/labels";
import { smokeDimensions } from "@/lib/preview";
import type { Notify } from "@/lib/ui-types";

interface RenderPanelProps {
  project: Project;
  jobs: RenderJob[];
  catalog: CatalogResponse;
  setDetail: Dispatch<SetStateAction<ProjectDetail | null>>;
  notify: Notify;
}

export function RenderPanel({ project, jobs, catalog, setDetail, notify }: RenderPanelProps) {
  const [submitting, setSubmitting] = useState(false);
  const [renderError, setRenderError] = useState<string | null>(null);

  const sortedJobs = [...jobs].sort((a, b) => b.createdAt.localeCompare(a.createdAt));
  const activeJob = sortedJobs.find(isActiveJob) ?? null;
  const activeJobId = activeJob?.id ?? null;
  const engineInfo = catalog.engines.find((item) => item.id === project.engine);
  const runtimeReady = Boolean(engineInfo?.runtimeReady);
  const dims = smokeDimensions(project.aspectRatio);
  const engineLabel = ENGINE_SHORT_LABELS[project.engine];

  useEffect(() => {
    if (!activeJobId) return;
    let cancelled = false;
    let finished = false;

    const poll = async () => {
      try {
        const { job } = await apiRequest<{ job: RenderJob }>(
          `/api/jobs/${encodeURIComponent(activeJobId)}`,
        );
        if (cancelled) return;
        setDetail((prev) =>
          prev && prev.project.id === project.id
            ? { ...prev, jobs: prev.jobs.map((item) => (item.id === job.id ? job : item)) }
            : prev,
        );
        if (!finished && (job.status === "succeeded" || job.status === "failed")) {
          finished = true;
          if (job.status === "succeeded") {
            const qa = job.qa;
            const detail = qa?.probe
              ? ` (${qa.probe.width ?? "?"}×${qa.probe.height ?? "?"}, ${qa.probe.fps?.toFixed(2) ?? "?"} fps, ${formatSeconds(qa.probe.durationSec)})`
              : "";
            notify(`Render smoke ${engineLabel} selesai${detail}.`, "success");
          } else {
            notify(`Render smoke gagal: ${job.error ?? "lihat log job."}`, "error");
          }
        }
      } catch {
        // Poll berikutnya akan mencoba lagi; error koneksi ditampilkan oleh aksi utama.
      }
    };

    void poll();
    const timer = window.setInterval(() => void poll(), 1200);
    return () => {
      cancelled = true;
      window.clearInterval(timer);
    };
  }, [activeJobId, engineLabel, notify, project.id, setDetail]);

  async function handleRender() {
    if (submitting || activeJob) return;
    setSubmitting(true);
    setRenderError(null);
    try {
      const { job } = await apiRequest<{ job: RenderJob }>(
        `/api/projects/${encodeURIComponent(project.id)}/render`,
        { method: "POST" },
      );
      setDetail((prev) =>
        prev && prev.project.id === project.id
          ? { ...prev, jobs: [job, ...prev.jobs.filter((item) => item.id !== job.id)] }
          : prev,
      );
      notify("Job render smoke masuk antrean lokal.", "info");
    } catch (error) {
      setRenderError(errorMessage(error));
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <section className="panel render-panel" aria-labelledby="render-title">
      <div className="panel-head">
        <div>
          <h2 id="render-title">Render &amp; QA</h2>
          <p className="panel-sub">
            Smoke render lokal: MP4 5 detik, 720p30, tanpa watermark. QA memakai <code>ffprobe</code> dan contact
            sheet dari <code>ffmpeg</code>.
          </p>
        </div>
        <span className={`badge ${activeJob ? "badge-live" : runtimeReady ? "badge-ok" : "badge-warn"}`}>
          {activeJob ? JOB_STATUS_LABELS[activeJob.status] : runtimeReady ? "Runtime siap" : "Runtime belum siap"}
        </span>
      </div>

      <div className="render-bar">
        <div className="render-info">
          <strong>
            {engineLabel} · {dims.width}×{dims.height} · 30 fps · 5 dtk
          </strong>
          <small>
            {engineInfo
              ? runtimeReady
                ? `${engineInfo.runtimeNote.charAt(0).toUpperCase()}${engineInfo.runtimeNote.slice(1)}. Target proyek ${project.targetResolution}${project.targetFps} baru dipakai di fase produksi.`
                : `Belum bisa render: ${engineInfo.runtimeNote}.`
              : "Engine tidak dikenal di katalog."}
          </small>
        </div>
        <button
          type="button"
          className="btn btn-primary"
          onClick={() => void handleRender()}
          disabled={!runtimeReady || Boolean(activeJob) || submitting}
        >
          {activeJob ? "Render sedang berjalan..." : submitting ? "Mengantrekan..." : "Mulai render smoke"}
        </button>
      </div>

      {!runtimeReady ? (
        <p className="inline-note is-warn">
          Pasang dependency runtime {engineLabel} terlebih dahulu (lihat <code>runtimes/README.md</code>), lalu klik
          segarkan data.
        </p>
      ) : null}

      {renderError ? (
        <p className="form-error" role="alert">
          {renderError}
        </p>
      ) : null}

      {sortedJobs.length === 0 ? (
        <p className="empty-inline">
          Belum ada job render untuk proyek ini. Render smoke berguna untuk membuktikan engine di PC ini bekerja
          sebelum masuk produksi.
        </p>
      ) : (
        <div className="job-list">
          {sortedJobs.map((job) => {
            const elapsed = formatJobElapsed(job);
            const qa = job.qa;
            const outputUrl = workerAsset(job.outputUrl);
            const sheetUrl = workerAsset(job.contactSheetUrl);
            return (
              <article key={job.id} className={`job-card status-${job.status}`}>
                <header className="job-head">
                  <div className="job-heading">
                    <span className={`job-dot status-${job.status}`} aria-hidden="true" />
                    <strong>{JOB_STATUS_LABELS[job.status]}</strong>
                    <span className="job-id" title={job.id}>
                      {job.id}
                    </span>
                  </div>
                  <div className="job-meta">
                    <span>{formatDateTime(job.createdAt)}</span>
                    {elapsed ? <span>· {elapsed}</span> : null}
                    <span>· {ENGINE_SHORT_LABELS[job.engine]}</span>
                  </div>
                </header>

                {job.status === "queued" || job.status === "running" ? (
                  <div className="job-progress" role="status">
                    <span className="spinner spinner-sm" aria-hidden="true" />
                    <span>
                      {job.status === "queued"
                        ? "Menunggu giliran di antrean worker lokal..."
                        : "Engine sedang merender komposisi smoke. UI memantau status otomatis."}
                    </span>
                  </div>
                ) : null}

                {job.error ? (
                  <p className="job-error" role="alert">
                    {job.error}
                  </p>
                ) : null}

                {job.status === "succeeded" && qa ? (
                  <div className="qa-grid">
                    <div className="qa-video">
                      {outputUrl ? (
                        <video
                          className="qa-video-player"
                          src={outputUrl}
                          controls
                          preload="metadata"
                          playsInline
                        />
                      ) : (
                        <span className="muted">File output tidak tersedia.</span>
                      )}
                    </div>
                    <div className="qa-info">
                      <dl className="qa-stats">
                        <div>
                          <dt>Durasi</dt>
                          <dd>{formatSeconds(qa.probe.durationSec)}</dd>
                        </div>
                        <div>
                          <dt>Resolusi</dt>
                          <dd>
                            {qa.probe.width ?? "?"}×{qa.probe.height ?? "?"}
                          </dd>
                        </div>
                        <div>
                          <dt>FPS</dt>
                          <dd>{qa.probe.fps !== null ? qa.probe.fps.toFixed(2) : "-"}</dd>
                        </div>
                        <div>
                          <dt>Video</dt>
                          <dd>{qa.probe.videoCodec ?? "-"}</dd>
                        </div>
                        <div>
                          <dt>Audio</dt>
                          <dd>{qa.probe.audioCodec ?? "tidak ada"}</dd>
                        </div>
                        <div>
                          <dt>Ukuran</dt>
                          <dd>{formatBytes(qa.probe.sizeBytes)}</dd>
                        </div>
                        <div>
                          <dt>Bitrate</dt>
                          <dd>
                            {qa.probe.bitRate !== null
                              ? `${(qa.probe.bitRate / 1_000_000).toFixed(2)} Mbps`
                              : "-"}
                          </dd>
                        </div>
                        <div>
                          <dt>Diperiksa</dt>
                          <dd>{formatDateTime(qa.checkedAt)}</dd>
                        </div>
                      </dl>

                      {qa.warnings.length > 0 ? (
                        <ul className="qa-warnings" aria-label="Peringatan QA">
                          {qa.warnings.map((warning, index) => (
                            <li key={`${index}-${warning}`}>{warning}</li>
                          ))}
                        </ul>
                      ) : (
                        <p className="qa-ok">QA dasar lulus: file terbaca dan sesuai target smoke 720p30 / 5 dtk.</p>
                      )}

                      <div className="qa-links">
                        {outputUrl ? (
                          <a className="btn btn-small btn-ghost" href={outputUrl} target="_blank" rel="noreferrer">
                            Buka MP4
                          </a>
                        ) : null}
                        {sheetUrl ? (
                          <a className="btn btn-small btn-ghost" href={sheetUrl} target="_blank" rel="noreferrer">
                            Buka contact sheet
                          </a>
                        ) : null}
                      </div>

                      {sheetUrl ? (
                        <a className="contact-thumb" href={sheetUrl} target="_blank" rel="noreferrer" title="Buka contact sheet ukuran penuh">
                          {/* eslint-disable-next-line @next/next/no-img-element */}
                          <img src={sheetUrl} alt={`Contact sheet untuk job ${job.id}`} loading="lazy" />
                        </a>
                      ) : null}
                    </div>
                  </div>
                ) : null}

                {job.logs.length > 0 ? (
                  <details className="log-details" open={job.status === "failed"}>
                    <summary>Lihat log render</summary>
                    <pre>{job.logs}</pre>
                  </details>
                ) : null}
              </article>
            );
          })}
        </div>
      )}
    </section>
  );
}