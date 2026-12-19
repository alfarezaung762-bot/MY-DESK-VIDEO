"use client";

import { useState, type Dispatch, type FormEvent, type SetStateAction } from "react";
import type {
  ProjectDetail,
  RevisionRequest,
  RevisionScope,
} from "@mydesk/contracts";
import { apiRequest, errorMessage } from "@/lib/api";
import { formatDateTime, formatTimecode, truncate } from "@/lib/format";
import { REVISION_STATUS_LABELS, SCOPE_LABELS } from "@/lib/labels";
import type { Notify } from "@/lib/ui-types";

interface RevisionPanelProps {
  projectId: string;
  revisions: RevisionRequest[];
  timeSec: number;
  onSeek: (timeSec: number) => void;
  setDetail: Dispatch<SetStateAction<ProjectDetail | null>>;
  notify: Notify;
}

const SCOPES: RevisionScope[] = ["all", "visual", "motion", "text", "audio"];

function sortRevisions(list: RevisionRequest[]): RevisionRequest[] {
  return [...list].sort(
    (a, b) => a.timestampSec - b.timestampSec || a.createdAt.localeCompare(b.createdAt),
  );
}

export function RevisionPanel({
  projectId,
  revisions,
  timeSec,
  onSeek,
  setDetail,
  notify,
}: RevisionPanelProps) {
  const [note, setNote] = useState("");
  const [scope, setScope] = useState<RevisionScope>("visual");
  const [submitting, setSubmitting] = useState(false);
  const [busyId, setBusyId] = useState<string | null>(null);
  const [formError, setFormError] = useState<string | null>(null);

  const openCount = revisions.filter((item) => item.status === "open").length;
  const timestamp = Math.round(Math.max(0, timeSec) * 1000) / 1000;

  async function handleAdd(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (submitting) return;
    setFormError(null);
    const trimmed = note.trim();
    if (trimmed.length === 0) {
      setFormError("Tulis catatan revisi terlebih dahulu.");
      return;
    }
    setSubmitting(true);
    try {
      const { revision } = await apiRequest<{ revision: RevisionRequest }>(
        `/api/projects/${encodeURIComponent(projectId)}/revisions`,
        { method: "POST", body: JSON.stringify({ timestampSec: timestamp, note: trimmed, scope }) },
      );
      setDetail((prev) =>
        prev && prev.project.id === projectId
          ? { ...prev, revisions: sortRevisions([...prev.revisions, revision]) }
          : prev,
      );
      setNote("");
      notify(`Revisi ditambahkan pada ${formatTimecode(revision.timestampSec)}.`, "success");
    } catch (error) {
      setFormError(errorMessage(error));
    } finally {
      setSubmitting(false);
    }
  }

  async function toggleStatus(revision: RevisionRequest) {
    if (busyId) return;
    setBusyId(revision.id);
    setFormError(null);
    const nextStatus = revision.status === "open" ? "resolved" : "open";
    try {
      const { revision: updated } = await apiRequest<{ revision: RevisionRequest }>(
        `/api/projects/${encodeURIComponent(projectId)}/revisions/${encodeURIComponent(revision.id)}`,
        { method: "PATCH", body: JSON.stringify({ status: nextStatus }) },
      );
      setDetail((prev) =>
        prev && prev.project.id === projectId
          ? {
              ...prev,
              revisions: prev.revisions.map((item) => (item.id === updated.id ? updated : item)),
            }
          : prev,
      );
    } catch (error) {
      notify(errorMessage(error), "error");
    } finally {
      setBusyId(null);
    }
  }

  async function deleteRevision(revision: RevisionRequest) {
    if (busyId) return;
    const confirmed = window.confirm(
      `Hapus catatan revisi pada ${formatTimecode(revision.timestampSec)}?`,
    );
    if (!confirmed) return;
    setBusyId(revision.id);
    setFormError(null);
    try {
      await apiRequest<{ ok: boolean }>(
        `/api/projects/${encodeURIComponent(projectId)}/revisions/${encodeURIComponent(revision.id)}`,
        { method: "DELETE" },
      );
      setDetail((prev) =>
        prev && prev.project.id === projectId
          ? { ...prev, revisions: prev.revisions.filter((item) => item.id !== revision.id) }
          : prev,
      );
      notify("Catatan revisi dihapus.", "success");
    } catch (error) {
      notify(errorMessage(error), "error");
    } finally {
      setBusyId(null);
    }
  }

  return (
    <section className="panel revisions-panel" aria-labelledby="revisions-title">
      <div className="panel-head">
        <div>
          <h2 id="revisions-title">Revisi per timestamp</h2>
          <p className="panel-sub">
            Tunjuk waktu di pratinjau, tulis perubahan yang diinginkan, lalu simpan sebagai catatan terstruktur
            di <code>edit-requests.json</code>.
          </p>
        </div>
        <span className="count-pill">
          {openCount} terbuka · {revisions.length} total
        </span>
      </div>

      <form className="revision-form" onSubmit={(event) => void handleAdd(event)}>
        <div className="revision-form-top">
          <div className="revision-now">
            <span className="field-label">Timestamp aktif</span>
            <strong className="timecode">{formatTimecode(timeSec)}</strong>
          </div>
          <label className="field revision-scope-field">
            <span className="field-label">Cakupan</span>
            <select value={scope} onChange={(event) => setScope(event.target.value as RevisionScope)}>
              {SCOPES.map((item) => (
                <option key={item} value={item}>
                  {SCOPE_LABELS[item]}
                </option>
              ))}
            </select>
          </label>
        </div>
        <label className="field">
          <span className="field-label">Catatan revisi</span>
          <textarea
            value={note}
            rows={2}
            maxLength={1000}
            onChange={(event) => setNote(event.target.value)}
            placeholder={`Contoh: di ${formatTimecode(timeSec, false)}, perbesar teks judul dan ganti kilatan menjadi lingkaran energi. Jangan ubah audio.`}
          />
        </label>
        {formError ? (
          <p className="form-error" role="alert">
            {formError}
          </p>
        ) : null}
        <div className="revision-form-actions">
          <span className="field-hint">Tersimpan di {formatTimecode(timestamp)} · status awal Terbuka</span>
          <button type="submit" className="btn btn-primary" disabled={submitting}>
            {submitting ? "Menyimpan..." : "Tambah revisi di waktu ini"}
          </button>
        </div>
      </form>

      {revisions.length === 0 ? (
        <p className="empty-inline">
          Belum ada catatan revisi. Putar atau geser pratinjau ke momen yang ingin diubah, lalu tambahkan revisi.
        </p>
      ) : (
        <ul className="revision-list">
          {revisions.map((revision) => (
            <li
              key={revision.id}
              className={`revision-item ${revision.status === "resolved" ? "is-resolved" : ""}`}
            >
              <button
                type="button"
                className="revision-time"
                onClick={() => onSeek(revision.timestampSec)}
                title="Lompat ke waktu revisi ini"
              >
                {formatTimecode(revision.timestampSec)}
              </button>
              <div className="revision-body">
                <p>{revision.note}</p>
                <div className="revision-meta">
                  <span className={`tag scope-${revision.scope}`}>{SCOPE_LABELS[revision.scope]}</span>
                  <span className={`tag status-${revision.status}`}>
                    {REVISION_STATUS_LABELS[revision.status]}
                  </span>
                  <span className="revision-date">{formatDateTime(revision.createdAt)}</span>
                </div>
              </div>
              <div className="revision-actions">
                <button
                  type="button"
                  className="btn btn-small btn-ghost"
                  onClick={() => void toggleStatus(revision)}
                  disabled={busyId === revision.id}
                  title={revision.status === "open" ? "Tandai revisi selesai" : "Buka lagi revisi"}
                >
                  {revision.status === "open" ? "Tandai selesai" : "Buka lagi"}
                </button>
                <button
                  type="button"
                  className="btn btn-small btn-danger-ghost"
                  onClick={() => void deleteRevision(revision)}
                  disabled={busyId === revision.id}
                  title="Hapus catatan revisi"
                  aria-label={`Hapus revisi ${truncate(revision.note, 30)}`}
                >
                  Hapus
                </button>
              </div>
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}