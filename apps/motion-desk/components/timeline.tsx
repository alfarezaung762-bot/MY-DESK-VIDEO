"use client";

import type { RevisionRequest } from "@mydesk/contracts";
import { formatTimecode, padBeat, truncate } from "@/lib/format";
import { clamp, findActiveBeat, type DraftBeat } from "@/lib/preview";

interface TimelineProps {
  timeSec: number;
  durationSec: number;
  beats: DraftBeat[];
  revisions: RevisionRequest[];
  isPlaying: boolean;
  durationSourceLabel: string;
  onTogglePlay: () => void;
  onSeek: (timeSec: number) => void;
}

export function Timeline({
  timeSec,
  durationSec,
  beats,
  revisions,
  isPlaying,
  durationSourceLabel,
  onTogglePlay,
  onSeek,
}: TimelineProps) {
  const safeDuration = Math.max(durationSec, 0.05);
  const safeTime = clamp(timeSec, 0, safeDuration);
  const active = findActiveBeat(beats, safeTime);
  const trackWidth = Math.max(0.0001, safeDuration);

  return (
    <div className="timeline">
      <div className="timeline-controls">
        <button
          type="button"
          className="play-btn"
          onClick={onTogglePlay}
          aria-label={isPlaying ? "Jeda pratinjau" : "Putar pratinjau"}
          title={isPlaying ? "Jeda (pratinjau)" : "Putar (pratinjau)"}
        >
          {isPlaying ? (
            <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">
              <rect x="6" y="5" width="4" height="14" rx="1.2" fill="currentColor" />
              <rect x="14" y="5" width="4" height="14" rx="1.2" fill="currentColor" />
            </svg>
          ) : (
            <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">
              <path d="M7 4.8v14.4a1 1 0 0 0 1.52.85l11.2-7.2a1 1 0 0 0 0-1.7L8.52 3.95A1 1 0 0 0 7 4.8Z" fill="currentColor" />
            </svg>
          )}
        </button>
        <div className="timecode-readout" aria-live="off">
          <span className="timecode-now">{formatTimecode(safeTime)}</span>
          <span className="timecode-sep">/</span>
          <span className="timecode-total">{formatTimecode(safeDuration)}</span>
        </div>
        <span className="timeline-source" title={durationSourceLabel}>
          {durationSourceLabel}
        </span>
      </div>

      <div className="timeline-track">
        <div className="timeline-beats" aria-hidden="true">
          {beats.map((beat) => {
            const width = ((beat.end - beat.start) / trackWidth) * 100;
            return (
              <span
                key={beat.index}
                className={`timeline-beat ${active.index === beat.index ? "is-active" : ""} ${beat.placeholder ? "is-placeholder" : ""}`}
                style={{ width: `calc(${width.toFixed(4)}% - 2px)` }}
              />
            );
          })}
        </div>
        {revisions.map((revision) => (
          <button
            key={revision.id}
            type="button"
            className={`timeline-marker ${revision.status === "resolved" ? "is-resolved" : ""}`}
            style={{ left: `${((clamp(revision.timestampSec, 0, safeDuration) / trackWidth) * 100).toFixed(3)}%` }}
            onClick={() => onSeek(revision.timestampSec)}
            title={`Revisi ${formatTimecode(revision.timestampSec)}: ${truncate(revision.note, 70)}`}
            aria-label={`Lompat ke revisi pada ${formatTimecode(revision.timestampSec)}`}
          >
            <span aria-hidden="true" />
          </button>
        ))}
        <input
          className="timeline-range"
          type="range"
          min={0}
          max={safeDuration}
          step={0.01}
          value={safeTime}
          onChange={(event) => onSeek(Number(event.target.value))}
          aria-label="Posisi waktu pratinjau"
          aria-valuetext={formatTimecode(safeTime)}
        />
      </div>

      <div className="timeline-legend">
        <span>
          <i className="legend-swatch is-beat" aria-hidden="true" /> Segmen = beat draft naskah
        </span>
        <span>
          <i className="legend-swatch is-marker" aria-hidden="true" /> {revisions.length} penanda revisi
        </span>
        <span className="legend-note">Pemetaan waktu draft, belum alignment kata</span>
      </div>

      <div className="beat-chips" aria-label="Lompat ke beat draft">
        {beats.map((beat) => (
          <button
            key={beat.index}
            type="button"
            className={`beat-chip ${active.index === beat.index ? "is-active" : ""}`}
            onClick={() => onSeek(beat.start)}
            title={beat.text}
          >
            <span>{padBeat(beat.index)}</span>
            <em>{truncate(beat.text, 26)}</em>
          </button>
        ))}
      </div>
    </div>
  );
}
