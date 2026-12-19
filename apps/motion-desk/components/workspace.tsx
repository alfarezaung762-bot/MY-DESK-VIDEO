"use client";

import {
  useEffect,
  useMemo,
  useRef,
  useState,
  type Dispatch,
  type SetStateAction,
} from "react";
import type { CatalogResponse, Project, ProjectDetail } from "@mydesk/contracts";
import { workerAsset } from "@/lib/api";
import { formatSeconds } from "@/lib/format";
import {
  AUDIO_MODE_LABELS,
  ENGINE_SHORT_LABELS,
  FALLBACK_TOKENS,
} from "@/lib/labels";
import {
  buildBeats,
  clamp,
  isDraftDirty,
  LANGUAGE_LABELS,
  resolveDuration,
  toDraft,
  type ProjectDraft,
} from "@/lib/preview";
import type { Notify } from "@/lib/ui-types";
import { AudioPanel } from "./audio-panel";
import { DraftStage } from "./draft-stage";
import { ProjectSettings } from "./project-settings";
import { RenderPanel } from "./render-panel";
import { RevisionPanel } from "./revision-panel";
import { Timeline } from "./timeline";

interface WorkspaceProps {
  detail: ProjectDetail;
  catalog: CatalogResponse;
  setDetail: Dispatch<SetStateAction<ProjectDetail | null>>;
  onProjectUpdated: (project: Project) => void;
  onRefresh: () => Promise<void>;
  refreshing: boolean;
  onBack: () => void;
  notify: Notify;
}

export function Workspace({
  detail,
  catalog,
  setDetail,
  onProjectUpdated,
  onRefresh,
  refreshing,
  onBack,
  notify,
}: WorkspaceProps) {
  const { project, revisions, jobs } = detail;
  const [draft, setDraft] = useState<ProjectDraft>(() => toDraft(project));
  const [timeSec, setTimeSec] = useState(0);
  const [isPlaying, setIsPlaying] = useState(false);
  const [audioDurationSec, setAudioDurationSec] = useState<number | null>(null);

  const audioRef = useRef<HTMLAudioElement | null>(null);
  const durationRef = useRef(1);
  const timeRef = useRef(0);
  const playStateRef = useRef({ startTime: 0, wallTime: 0 });

  const dirty = isDraftDirty(project, draft);
  const style =
    catalog.styles.find((item) => item.id === draft.styleId) ??
    catalog.styles.find((item) => item.id === project.styleId) ??
    null;
  const tokens = style?.tokens ?? FALLBACK_TOKENS;
  const styleName = style?.name ?? draft.styleId;

  const activeAudio = project.audioMode === "user-recording" ? project.audio : null;
  const audioSrc = activeAudio
    ? workerAsset(
        `/api/projects/${encodeURIComponent(project.id)}/audio?v=${encodeURIComponent(activeAudio.uploadedAt)}`,
      )
    : null;

  const durationSec = resolveDuration(
    project.audioMode,
    project.audio,
    audioDurationSec,
    draft.durationSec,
  );
  const beats = useMemo(() => buildBeats(draft.script, durationSec), [draft.script, durationSec]);
  const durationSourceLabel = activeAudio
    ? `Master audio · ${formatSeconds(durationSec)}`
    : `Target proyek · ${formatSeconds(durationSec)}`;
  const displayTitle = draft.title.trim() || project.title;

  durationRef.current = durationSec;
  timeRef.current = timeSec;

  // Reset playback when the audio source changes (upload, replacement, removal, mode switch).
  useEffect(() => {
    setIsPlaying(false);
    setTimeSec(0);
    setAudioDurationSec(null);
    playStateRef.current = { startTime: 0, wallTime: performance.now() };
  }, [audioSrc]);

  // Keep the playhead inside the valid range when the timeline duration changes.
  useEffect(() => {
    setTimeSec((prev) => (prev > durationSec ? durationSec : prev));
    const element = audioRef.current;
    if (element && audioSrc && element.currentTime > durationSec) {
      try {
        element.currentTime = durationSec;
      } catch {
        // Metadata belum siap; handler onLoadedMetadata akan menyesuaikan.
      }
    }
  }, [durationSec, audioSrc]);

  // Advance the playhead: audio clock when audio is active, wall clock otherwise.
  useEffect(() => {
    const audioElement = audioRef.current;
    if (!isPlaying) {
      audioElement?.pause();
      return;
    }
    let raf = 0;
    const tick = (now: number) => {
      if (audioSrc && audioRef.current) {
        setTimeSec(clamp(audioRef.current.currentTime, 0, durationRef.current));
      } else {
        const next =
          playStateRef.current.startTime + (now - playStateRef.current.wallTime) / 1000;
        if (next >= durationRef.current) {
          setTimeSec(durationRef.current);
          setIsPlaying(false);
          return;
        }
        setTimeSec(next);
      }
      raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [isPlaying, audioSrc]);

  function seekTo(raw: number) {
    const target = clamp(raw, 0, durationSec);
    setTimeSec(target);
    playStateRef.current = { startTime: target, wallTime: performance.now() };
    const element = audioRef.current;
    if (audioSrc && element) {
      try {
        element.currentTime = target;
      } catch {
        // Metadata belum siap; posisi akan diterapkan setelah audio termuat.
      }
    }
  }

  function togglePlay() {
    if (isPlaying) {
      setIsPlaying(false);
      return;
    }
    let startAt = timeSec;
    if (durationSec > 0 && startAt >= durationSec - 0.03) startAt = 0;
    setTimeSec(startAt);
    playStateRef.current = { startTime: startAt, wallTime: performance.now() };
    if (audioSrc) {
      const element = audioRef.current;
      if (element) {
        try {
          element.currentTime = startAt;
        } catch {
          // Metadata belum siap.
        }
        void element.play().catch(() => {
          setIsPlaying(false);
          notify("Audio belum dapat diputar. Tunggu audio termuat lalu klik putar lagi.", "error");
        });
      }
    }
    setIsPlaying(true);
  }

  function handleAudioMetadata() {
    const element = audioRef.current;
    if (!element) return;
    if (Number.isFinite(element.duration) && element.duration > 0) {
      setAudioDurationSec(element.duration);
    }
    try {
      const limit =
        Number.isFinite(element.duration) && element.duration > 0
          ? element.duration
          : durationRef.current;
      element.currentTime = clamp(timeRef.current, 0, limit);
    } catch {
      // Abaikan; posisi akan menyesuaikan saat pemutaran.
    }
  }

  function handleAudioEnded() {
    setIsPlaying(false);
    setTimeSec(durationRef.current);
  }

  function handleDraftChange(patch: Partial<ProjectDraft>) {
    setDraft((prev) => ({ ...prev, ...patch }));
  }

  function handleSaved(updated: Project) {
    setDraft(toDraft(updated));
    onProjectUpdated(updated);
  }

  function handleResetDraft() {
    setDraft(toDraft(project));
  }

  return (
    <div className="workspace">
      {audioSrc ? (
        <audio
          key={audioSrc}
          ref={audioRef}
          src={audioSrc}
          preload="metadata"
          onLoadedMetadata={handleAudioMetadata}
          onEnded={handleAudioEnded}
          className="sr-only"
        />
      ) : null}

      <div className="workspace-head">
        <div className="workspace-head-main">
          <button type="button" className="back-link" onClick={onBack}>
            <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">
              <path
                d="M14.5 6 8.5 12l6 6"
                fill="none"
                stroke="currentColor"
                strokeWidth="2"
                strokeLinecap="round"
                strokeLinejoin="round"
              />
            </svg>
            Kembali ke dashboard
          </button>
          <div className="workspace-title-row">
            <h1>{displayTitle}</h1>
            {dirty ? <span className="badge badge-warn">Belum disimpan</span> : null}
          </div>
          <div className="meta-row">
            <span className="badge badge-style">
              <span className="badge-swatch" style={{ background: tokens.accent }} aria-hidden="true" />
              {styleName}
            </span>
            <span className="badge">{ENGINE_SHORT_LABELS[draft.engine]}</span>
            <span className="badge">Rasio {draft.aspectRatio}</span>
            <span className="badge">
              Target {draft.targetResolution} · {draft.targetFps} fps
            </span>
            <span className="badge">{LANGUAGE_LABELS[draft.language]}</span>
            <span className="badge">{AUDIO_MODE_LABELS[project.audioMode]}</span>
            <span className="badge badge-id" title={`ID proyek: ${project.id}`}>
              {project.id}
            </span>
          </div>
        </div>
        <div className="workspace-head-actions">
          <button
            type="button"
            className="btn btn-ghost"
            onClick={() => void onRefresh()}
            disabled={refreshing}
          >
            {refreshing ? "Menyegarkan..." : "Segarkan data"}
          </button>
        </div>
      </div>

      <div className="workspace-grid">
        <div className="workspace-main">
          <section className="panel preview-panel" aria-labelledby="preview-title">
            <div className="panel-head">
              <div>
                <h2 id="preview-title">Pratinjau draft tersinkron</h2>
                <p className="panel-sub">
                  Animasi draft dari naskah dan token gaya terpilih. Ini bukan hasil render engine; hasil
                  sebenarnya muncul di panel Render &amp; QA.
                </p>
              </div>
              <span className={`badge ${isPlaying ? "badge-live" : ""}`}>
                {isPlaying ? "Memutar" : "Siap"}
              </span>
            </div>

            <DraftStage
              title={displayTitle}
              styleName={styleName}
              tokens={tokens}
              aspectRatio={draft.aspectRatio}
              beats={beats}
              timeSec={timeSec}
              durationSec={durationSec}
            />

            <Timeline
              timeSec={timeSec}
              durationSec={durationSec}
              beats={beats}
              revisions={revisions}
              isPlaying={isPlaying}
              durationSourceLabel={durationSourceLabel}
              onTogglePlay={togglePlay}
              onSeek={seekTo}
            />
          </section>

          <RevisionPanel
            projectId={project.id}
            revisions={revisions}
            timeSec={timeSec}
            onSeek={seekTo}
            setDetail={setDetail}
            notify={notify}
          />

          <RenderPanel
            project={project}
            jobs={jobs}
            catalog={catalog}
            setDetail={setDetail}
            notify={notify}
          />
        </div>

        <aside className="workspace-side" aria-label="Pengaturan dan audio proyek">
          <ProjectSettings
            project={project}
            catalog={catalog}
            draft={draft}
            onDraftChange={handleDraftChange}
            onSaved={handleSaved}
            onReset={handleResetDraft}
            notify={notify}
          />
          <AudioPanel project={project} onProjectUpdated={onProjectUpdated} notify={notify} />
        </aside>
      </div>
    </div>
  );
}