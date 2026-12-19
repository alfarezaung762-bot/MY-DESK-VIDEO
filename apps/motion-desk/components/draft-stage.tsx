"use client";

import type { CSSProperties } from "react";
import type { AspectRatio, StyleTokens } from "@mydesk/contracts";
import { formatTimecode, padBeat, truncate } from "@/lib/format";
import {
  clamp,
  easeOutCubic,
  findActiveBeat,
  headlineSizeClass,
  type DraftBeat,
} from "@/lib/preview";

type CssVars = CSSProperties & Record<`--${string}`, string | number>;

interface DraftStageProps {
  title: string;
  styleName: string;
  tokens: StyleTokens;
  aspectRatio: AspectRatio;
  beats: DraftBeat[];
  timeSec: number;
  durationSec: number;
}

export function DraftStage({
  title,
  styleName,
  tokens,
  aspectRatio,
  beats,
  timeSec,
  durationSec,
}: DraftStageProps) {
  const safeDuration = Math.max(durationSec, 0.1);
  const progress = clamp(timeSec / safeDuration, 0, 1);
  const active = findActiveBeat(beats, timeSec);
  const beatSpan = Math.max(0.001, active.end - active.start);
  const beatProgress = clamp((timeSec - active.start) / beatSpan, 0, 1);
  const enter = easeOutCubic(clamp(beatProgress / 0.3, 0, 1));
  // Keep the first frame (and exact beat-start seeks) readable; motion is an emphasis, not a fade-from-blank.
  const enterOpacity = 0.82 + 0.18 * enter;
  const enterShift = (1 - enter) * 10;
  const beatTotal = Math.max(1, beats.length);

  const motion = tokens.motion.toLowerCase();
  const bouncy = motion.includes("bounc") || motion.includes("play");
  const cinematic = motion.includes("cinema") || motion.includes("slow");
  const energy = cinematic ? 0.5 : bouncy ? 1.25 : 1;
  const wave = Math.sin(timeSec * (bouncy ? 4.4 : 1.9)) * energy;
  const wave2 = Math.cos(timeSec * (bouncy ? 3.6 : 1.5)) * energy;
  const pulse = 1 + Math.sin(timeSec * (bouncy ? 5.2 : 2.2)) * (cinematic ? 0.012 : 0.028) * energy;

  const orbOne = `translate3d(${(-10 + progress * 20 + wave * 3).toFixed(2)}%, ${(wave2 * 4).toFixed(2)}%, 0) scale(${(1.05 + progress * 0.2).toFixed(3)})`;
  const orbTwo = `translate3d(${(10 - progress * 16 + wave2 * 3).toFixed(2)}%, ${(-wave * 4).toFixed(2)}%, 0) scale(${(1.1 - progress * 0.15).toFixed(3)})`;
  const squareTransform = `translate3d(${(wave * 1.6).toFixed(2)}cqw, ${((1 - enter) * 6 + wave2 * 1.4).toFixed(2)}cqw, 0) rotate(${(12 + progress * 150 + wave * 10).toFixed(2)}deg) scale(${(0.9 + enter * 0.1 + (pulse - 1) * 2).toFixed(3)})`;
  const ringTransform = `translate3d(${(wave2 * 2).toFixed(2)}cqw, ${(wave * 1.5).toFixed(2)}cqw, 0) scale(${(1 + progress * 0.25 + (pulse - 1) * 2).toFixed(3)})`;
  const barTransform = `translate3d(${(wave * 1.2).toFixed(2)}cqw, 0, 0) rotate(${(-4 + wave2 * 2).toFixed(2)}deg) scaleX(${(0.65 + 0.35 * Math.abs(Math.cos(timeSec * 0.9 + 0.4)) + wave * 0.06).toFixed(3)})`;

  const stageStyle: CssVars = {
    "--st-bg": tokens.background,
    "--st-surface": tokens.surface,
    "--st-accent": tokens.accent,
    "--st-accent-2": tokens.accentSecondary,
    "--st-ink": tokens.ink,
    "--st-muted": tokens.muted,
    "--st-radius": `${(Math.max(4, tokens.cornerRadius) / 10.8).toFixed(2)}cqw`,
    fontFamily: tokens.fontFamily,
  };

  const sizeClass = active.placeholder ? "sm" : headlineSizeClass(active.text);
  const isLandscape = aspectRatio === "16:9";

  return (
    <div className={`stage-shell ${isLandscape ? "landscape" : "portrait"}`}>
      <div
        className="draft-stage"
        style={stageStyle}
        role="img"
        aria-label={`Pratinjau draft ${formatTimecode(timeSec)}: ${active.text}`}
      >
        <div className="stage-orb orb-one" style={{ transform: orbOne }} aria-hidden="true" />
        <div className="stage-orb orb-two" style={{ transform: orbTwo }} aria-hidden="true" />
        <div className="stage-texture" aria-hidden="true" />

        <div className="stage-deco deco-ring" style={{ transform: ringTransform }} aria-hidden="true" />
        <div className="stage-deco deco-bar" style={{ transform: barTransform }} aria-hidden="true" />
        <div className="stage-deco deco-square" style={{ transform: squareTransform }} aria-hidden="true" />

        <div className="stage-top">
          <span className="stage-tag">{styleName}</span>
          <span className="stage-counter">
            {padBeat(Math.min(beatTotal, active.index))} / {padBeat(beatTotal)}
          </span>
        </div>

        <div className={`stage-center ${sizeClass === "lg" ? "is-short" : ""}`}>
          <span className="stage-kicker" style={{ opacity: enterOpacity }}>
            {active.placeholder ? "Mulai di sini" : `Beat ${padBeat(active.index)}`}
          </span>
          <h2
            className={`stage-headline size-${sizeClass}`}
            style={{ opacity: enterOpacity, transform: `translate3d(0, ${enterShift.toFixed(2)}%, 0)` }}
          >
            {active.text}
          </h2>
        </div>

        <div className="stage-bottom">
          <div className="stage-bottom-row">
            <span className="stage-title">{truncate(title.trim() || "Tanpa judul", 38)}</span>
            <span className="stage-time">{formatTimecode(timeSec)}</span>
          </div>
          <div className="stage-progress" aria-hidden="true">
            <span style={{ width: `${(progress * 100).toFixed(2)}%` }} />
          </div>
        </div>
      </div>
    </div>
  );
}
