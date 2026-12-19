import { describe, expect, it } from "vitest";
import type { Project } from "@mydesk/contracts";
import {
  buildBeats,
  buildProjectPatch,
  clamp,
  findActiveBeat,
  isDraftDirty,
  resolveDuration,
  smokeDimensions,
  toDraft,
} from "@/lib/preview";
import { formatTimecode, splitScriptBeats, truncate } from "@/lib/format";

const project: Project = {
  formatVersion: 1,
  id: "contoh-proyek-abc123",
  title: "Contoh proyek",
  styleId: "flat-explainer",
  engine: "hyperframes",
  aspectRatio: "9:16",
  targetResolution: "1080p",
  targetFps: 60,
  durationSec: 12,
  language: "id-ID",
  script: "Kalimat pertama. Kalimat kedua!\nBaris ketiga?",
  audioMode: "none",
  audio: null,
  createdAt: "2026-01-01T00:00:00.000Z",
  updatedAt: "2026-01-01T00:00:00.000Z",
};

describe("preview helpers", () => {
  it("splits scripts into draft beats with even timing", () => {
    expect(splitScriptBeats(project.script)).toEqual([
      "Kalimat pertama.",
      "Kalimat kedua!",
      "Baris ketiga?",
    ]);
    const beats = buildBeats(project.script, 9);
    expect(beats).toHaveLength(3);
    expect(beats[0]).toMatchObject({ index: 1, start: 0, end: 3 });
    expect(beats[1]).toMatchObject({ index: 2, start: 3, end: 6 });
    expect(beats[2]).toMatchObject({ index: 3, start: 6, end: 9 });
    expect(findActiveBeat(beats, 3.1).index).toBe(2);
    expect(findActiveBeat(beats, 9).index).toBe(3);
  });

  it("uses a placeholder beat for an empty script", () => {
    const beats = buildBeats("", 5);
    expect(beats).toHaveLength(1);
    expect(beats[0].placeholder).toBe(true);
    expect(findActiveBeat([], 0).placeholder).toBe(true);
  });

  it("treats active user audio as the master duration", () => {
    const audio = {
      filename: "voice.wav",
      originalName: "voice.wav",
      mimeType: "audio/wav",
      sizeBytes: 1000,
      durationSec: 8.4,
      uploadedAt: "2026-01-01T00:00:00.000Z",
    };
    expect(resolveDuration("user-recording", audio, null, 15)).toBe(8.4);
    expect(resolveDuration("user-recording", audio, 9.1, 15)).toBe(9.1);
    expect(resolveDuration("none", audio, 9.1, 15)).toBe(15);
    expect(resolveDuration("user-recording", null, null, 15)).toBe(15);
  });

  it("returns smoke dimensions and clamps values", () => {
    expect(smokeDimensions("9:16")).toEqual({ width: 720, height: 1280 });
    expect(smokeDimensions("16:9")).toEqual({ width: 1280, height: 720 });
    expect(clamp(5, 0, 3)).toBe(3);
    expect(clamp(Number.NaN, 0, 3)).toBe(0);
  });

  it("builds a patch with only changed project fields", () => {
    const draft = { ...toDraft(project), title: "Judul baru", durationSec: 20 };
    expect(isDraftDirty(project, draft)).toBe(true);
    expect(buildProjectPatch(project, draft)).toEqual({ title: "Judul baru", durationSec: 20 });
    expect(isDraftDirty(project, toDraft(project))).toBe(false);
    expect(buildProjectPatch(project, toDraft(project))).toEqual({});
  });

  it("formats timecodes and truncates labels", () => {
    expect(formatTimecode(0)).toBe("00:00:00.000");
    expect(formatTimecode(3723.456)).toBe("01:02:03.456");
    expect(truncate("abcdefghij", 5)).toBe("abcd…");
    expect(truncate("abc", 5)).toBe("abc");
  });
});
