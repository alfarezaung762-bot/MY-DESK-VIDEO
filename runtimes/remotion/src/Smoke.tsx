import React from "react";
import {
  AbsoluteFill,
  Audio,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

const C = {
  bg: "#070b16",
  panel: "#111c3a",
  ink: "#f4f6fb",
  muted: "#9aa7c7",
  amber: "#ffb020",
  cyan: "#35d6e8",
  coral: "#ff6b4a",
};

const FONT = '"Inter", "Segoe UI", Arial, sans-serif';

const clamp = {
  extrapolateLeft: "clamp" as const,
  extrapolateRight: "clamp" as const,
};

function reveal(frame, start, duration = 14, fromY = 26) {
  const progress = interpolate(frame, [start, start + duration], [0, 1], clamp);
  return {
    opacity: 0.72 + 0.28 * progress,
    transform: `translateY(${(1 - progress) * fromY}px)`,
  };
}

function pop(frame, fps, start) {
  const value = spring({
    frame: Math.max(0, frame - start),
    fps,
    config: { damping: 12, stiffness: 170, mass: 0.7 },
  });
  return {
    opacity: 0.7 + 0.3 * Math.min(1, value),
    transform: `scale(${0.86 + 0.14 * value})`,
  };
}

function fadeOut(frame, duration, length = 8) {
  return interpolate(frame, [duration - length, duration - 1], [1, 0], clamp);
}

const Background: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const orbScale = interpolate(frame, [0, 150], [0.92, 1.1], clamp);
  const orbShift = interpolate(frame, [0, 150], [-14, 18], clamp);
  const pulse = 1 + 0.08 * Math.sin((frame / fps) * Math.PI * 2);

  return (
    <AbsoluteFill style={{ backgroundColor: C.bg }}>
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(520px 520px at 80% 8%, rgba(255,176,32,0.22), transparent 70%), radial-gradient(620px 620px at 8% 92%, rgba(53,214,232,0.20), transparent 70%), linear-gradient(165deg, #0a1226 0%, #070b16 55%, #0b1024 100%)",
        }}
      />
      <div
        style={{
          position: "absolute",
          top: -120,
          right: -140,
          width: 420,
          height: 420,
          borderRadius: 999,
          border: "2px solid rgba(255,176,32,0.45)",
          transform: `scale(${orbScale})`,
        }}
      />
      <div
        style={{
          position: "absolute",
          bottom: 140,
          left: -120,
          width: 300,
          height: 300,
          borderRadius: 999,
          border: "2px solid rgba(53,214,232,0.45)",
          transform: `translate(${orbShift}px, ${orbShift * -0.6}px)`,
        }}
      />
      <div
        style={{
          position: "absolute",
          inset: 48,
          borderRadius: 36,
          border: "1.5px solid rgba(255,255,255,0.08)",
        }}
      />
      <div
        style={{
          position: "absolute",
          top: 54,
          right: 62,
          width: 14,
          height: 14,
          borderRadius: 999,
          background: C.cyan,
          boxShadow: "0 0 24px rgba(53,214,232,0.8)",
        }}
      />
      <div
        style={{
          position: "absolute",
          bottom: 98,
          left: 64,
          width: 14,
          height: 14,
          borderRadius: 999,
          background: C.coral,
          boxShadow: "0 0 24px rgba(255,107,74,0.8)",
        }}
      />
      <div
        style={{
          position: "absolute",
          top: 300,
          left: 70,
          width: 14,
          height: 14,
          borderRadius: 999,
          background: C.amber,
          boxShadow: "0 0 24px rgba(255,176,32,0.8)",
          transform: `scale(${pulse})`,
        }}
      />
    </AbsoluteFill>
  );
};

const TopBar: React.FC = () => (
  <div
    style={{
      position: "absolute",
      top: 140,
      left: 84,
      right: 84,
      display: "flex",
      justifyContent: "space-between",
      alignItems: "center",
      fontSize: 20,
      fontWeight: 700,
      letterSpacing: "0.16em",
      textTransform: "uppercase",
      color: C.muted,
      fontFamily: FONT,
    }}
  >
    <span>Motion Desk</span>
    <span
      style={{
        padding: "8px 16px",
        borderRadius: 999,
        border: "1.5px solid rgba(255,255,255,0.2)",
        color: C.ink,
        letterSpacing: "0.08em",
      }}
    >
      Smoke 9:16
    </span>
  </div>
);

const Progress: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const progress = interpolate(frame, [0, durationInFrames - 1], [0, 1], clamp);

  return (
    <>
      <div
        style={{
          position: "absolute",
          left: 84,
          right: 84,
          bottom: 140,
          display: "flex",
          justifyContent: "space-between",
          fontSize: 21,
          fontWeight: 700,
          letterSpacing: "0.08em",
          textTransform: "uppercase",
          color: C.muted,
          fontFamily: FONT,
        }}
      >
        <span>Draft preview</span>
        <span>00:00:05.000</span>
      </div>
      <div
        style={{
          position: "absolute",
          left: 84,
          right: 84,
          bottom: 110,
          height: 10,
          borderRadius: 999,
          background: "rgba(255,255,255,0.12)",
          overflow: "hidden",
        }}
      >
        <div
          style={{
            width: "100%",
            height: "100%",
            borderRadius: 999,
            background: `linear-gradient(90deg, ${C.amber}, ${C.cyan})`,
            transformOrigin: "left center",
            transform: `scaleX(${progress})`,
          }}
        />
      </div>
    </>
  );
};

const TitleScene: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const exit = fadeOut(frame, 66, 9);
  const badge = pop(frame, fps, 8);

  return (
    <AbsoluteFill
      style={{
        opacity: exit,
        transform: `translateY(${(1 - exit) * -22}px)`,
      }}
    >
      <div style={{ position: "absolute", left: 84, right: 84, top: 228 }}>
        <div
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: 12,
            padding: "10px 18px",
            borderRadius: 999,
            background: "rgba(255,176,32,0.16)",
            color: C.amber,
            fontSize: 22,
            fontWeight: 700,
            letterSpacing: "0.1em",
            textTransform: "uppercase",
            fontFamily: FONT,
            ...reveal(frame, 0, 12, 14),
          }}
        >
          <span
            style={{
              width: 10,
              height: 10,
              borderRadius: 999,
              background: C.amber,
            }}
          />
          Remotion · 720 × 1280
        </div>
        <h1
          style={{
            margin: "24px 0 0",
            fontFamily: FONT,
            fontSize: 118,
            lineHeight: 0.94,
            fontWeight: 900,
            letterSpacing: "-0.045em",
            color: C.ink,
            ...reveal(frame, 2, 14, 26),
          }}
        >
          Komponen
          <br />
          React.
          <br />
          <span style={{ color: C.amber }}>Jadi video.</span>
        </h1>
        <p
          style={{
            margin: "24px 0 0",
            maxWidth: 530,
            fontFamily: FONT,
            fontSize: 29,
            lineHeight: 1.3,
            color: C.muted,
            ...reveal(frame, 8, 14, 18),
          }}
        >
          Setiap frame adalah fungsi murni dari nomor frame.
        </p>
        <div
          style={{
            marginTop: 32,
            display: "flex",
            gap: 12,
          }}
        >
          {[
            { label: "5 detik", solid: true },
            { label: "30 fps", solid: false },
            { label: "Tanpa cloud", solid: false },
          ].map((chip, index) => (
            <span
              key={chip.label}
              style={{
                padding: "10px 18px",
                borderRadius: 16,
                fontSize: 24,
                fontWeight: 700,
                fontFamily: FONT,
                background: chip.solid ? C.amber : "rgba(255,255,255,0.06)",
                color: chip.solid ? "#1a1200" : C.ink,
                border: chip.solid
                  ? `1.5px solid ${C.amber}`
                  : "1.5px solid rgba(255,255,255,0.12)",
                display: "inline-block",
                ...reveal(frame, 12 + index * 3, 12, 14),
              }}
            >
              {chip.label}
            </span>
          ))}
        </div>
      </div>
      <div
        style={{
          position: "absolute",
          left: 84,
          right: 84,
          bottom: 236,
          height: 148,
          borderRadius: 30,
          background:
            "linear-gradient(120deg, rgba(53,214,232,0.2), rgba(53,214,232,0.04))",
          border: "1.5px solid rgba(53,214,232,0.4)",
          display: "flex",
          alignItems: "center",
          gap: 24,
          padding: "0 30px",
          boxSizing: "border-box",
          ...reveal(frame, 16, 14, 20),
        }}
      >
        <div
          style={{
            width: 88,
            height: 88,
            flex: "0 0 88px",
            borderRadius: 24,
            background: C.cyan,
            color: "#04222a",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            fontFamily: FONT,
            fontSize: 38,
            fontWeight: 900,
            ...badge,
          }}
        >
          RM
        </div>
        <div style={{ fontFamily: FONT }}>
          <div style={{ fontSize: 28, fontWeight: 900, color: C.ink }}>
            useCurrentFrame()
          </div>
          <div style={{ marginTop: 6, fontSize: 23, color: C.muted }}>
            Deterministik tanpa rekaman layar
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

const FeatureScene: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const exit = fadeOut(frame, 60, 9);
  const rows = [
    {
      num: "01",
      title: "Komponen React",
      body: "JSX dan state menjadi bingkai video",
      accent: C.amber,
    },
    {
      num: "02",
      title: "Spring & interpolate",
      body: "Gerak halus dihitung dari frame",
      accent: C.cyan,
    },
    {
      num: "03",
      title: "Chrome + FFmpeg",
      body: "Encoding MP4 H.264 langsung di mesin ini",
      accent: C.coral,
    },
  ];

  return (
    <AbsoluteFill
      style={{
        opacity: exit,
        transform: `translateY(${(1 - exit) * -22}px)`,
      }}
    >
      <div style={{ position: "absolute", left: 84, right: 84, top: 250 }}>
        <div
          style={{
            fontFamily: FONT,
            fontSize: 22,
            fontWeight: 700,
            letterSpacing: "0.16em",
            textTransform: "uppercase",
            color: C.cyan,
            ...reveal(frame, 0, 10, 14),
          }}
        >
          Kenapa Remotion
        </div>
        <h2
          style={{
            margin: "18px 0 0",
            fontFamily: FONT,
            fontSize: 84,
            lineHeight: 0.98,
            fontWeight: 900,
            letterSpacing: "-0.04em",
            color: C.ink,
            ...reveal(frame, 2, 12, 24),
          }}
        >
          React murni,
          <br />
          <span style={{ color: C.cyan }}>render pasti.</span>
        </h2>
        <div
          style={{
            marginTop: 44,
            display: "flex",
            flexDirection: "column",
            gap: 20,
          }}
        >
          {rows.map((row, index) => {
            const popIn = pop(frame, fps, 10 + index * 4);
            return (
              <div
                key={row.num}
                style={{
                  display: "flex",
                  alignItems: "center",
                  gap: 22,
                  padding: "24px 26px",
                  borderRadius: 26,
                  background: "rgba(17,28,58,0.92)",
                  border: "1.5px solid rgba(255,255,255,0.1)",
                  ...reveal(frame, 8 + index * 4, 12, 18),
                }}
              >
                <div
                  style={{
                    width: 64,
                    height: 64,
                    flex: "0 0 64px",
                    borderRadius: 18,
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    fontFamily: FONT,
                    fontSize: 28,
                    fontWeight: 900,
                    color: row.accent,
                    background: "rgba(255,255,255,0.07)",
                    ...popIn,
                  }}
                >
                  {row.num}
                </div>
                <div style={{ fontFamily: FONT }}>
                  <div style={{ fontSize: 31, fontWeight: 800, color: C.ink }}>
                    {row.title}
                  </div>
                  <div style={{ marginTop: 4, fontSize: 23, color: C.muted }}>
                    {row.body}
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </AbsoluteFill>
  );
};

const OutroScene: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const badge = pop(frame, fps, 8);

  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: 84, right: 84, top: 420 }}>
        <div
          style={{
            fontFamily: FONT,
            fontSize: 24,
            fontWeight: 700,
            letterSpacing: "0.16em",
            textTransform: "uppercase",
            color: C.amber,
            ...reveal(frame, 0, 8, 12),
          }}
        >
          Selesai · siap QA
        </div>
        <div
          style={{
            marginTop: 20,
            fontFamily: FONT,
            fontSize: 108,
            lineHeight: 0.94,
            fontWeight: 900,
            letterSpacing: "-0.045em",
            color: C.ink,
            ...reveal(frame, 2, 10, 22),
          }}
        >
          MY-DESK-
          <br />
          <span style={{ color: C.amber }}>VIDEO</span>
        </div>
        <p
          style={{
            margin: "28px 0 0",
            fontFamily: FONT,
            fontSize: 30,
            lineHeight: 1.35,
            color: C.muted,
            ...reveal(frame, 5, 10, 16),
          }}
        >
          Renderer lokal kedua di Motion Desk.
        </p>
        <div
          style={{
            marginTop: 42,
            display: "inline-flex",
            alignItems: "center",
            padding: "18px 28px",
            borderRadius: 999,
            background: "rgba(53,214,232,0.14)",
            border: "1.5px solid rgba(53,214,232,0.5)",
            fontSize: 26,
            fontWeight: 800,
            color: C.cyan,
            fontFamily: FONT,
            ...badge,
          }}
        >
          Remotion · smoke lolos
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const Smoke: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: C.bg, fontFamily: FONT }}>
      <Background />
      <TopBar />
      <Sequence from={0} durationInFrames={66} name="Title">
        <TitleScene />
      </Sequence>
      <Sequence from={66} durationInFrames={60} name="Feature">
        <FeatureScene />
      </Sequence>
      <Sequence from={126} durationInFrames={24} name="Outro">
        <OutroScene />
      </Sequence>
      <Progress />
      <Audio src={staticFile("ambient.wav")} volume={0.7} />
    </AbsoluteFill>
  );
};
