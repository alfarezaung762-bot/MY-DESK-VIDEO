---
name: hyperframes-sfx
description: Add, organize, or revise sound effects and ambience in local HyperFrames video projects. Use whenever a user asks for SFX, ambience, footsteps, traffic, camera shutter, sound design, audio cues, or reusable audio framework for a HyperFrames composition. Search licensed audio, document provenance, install descriptive local assets, create timed cues, protect voice-over clarity and existing finals, then preview, QA, and render a new output.
---

# HyperFrames SFX workflow

Use this skill when sound is part of a HyperFrames video task. Audio makes visible action feel connected to the image, but too many loud or misplaced cues make an explainer harder to follow. Keep effects deliberate, quiet under speech, and aligned to visible motion.

For a repeat workflow, check the workspace-level `assets/approved/sfx/` library and `assets/licenses/` registry. The project-specific cue sheet is `local-data/tol-webgl/assets/sfx/cue-sheet-tol-webgl.md`; `assets/approved/sfx/cue-sheet-tol-webgl.md` is a shared copy for agent discovery. The discoverable entrypoint is `.agents/skills/hyperframes-sfx/SKILL.md`; do not assume another agent has this local CLI/browser access to download or render.

## 1. Inspect the project first

- Identify project root, composition duration, beat starts/ends, current VO path and current audio elements.
- Inspect relevant visual timing in the beat source before cueing an event. Translate global time to local beat time: `local = global - beat.start`.
- Never replace VO or overwrite an existing approved MP4 unless the user explicitly asks.
- Work on the real project path. Do not create a second project or duplicate a sound already present without reason.

## 2. Source and name sounds

- First inspect the workspace-level `assets/README.md` and `assets/approved/sfx/` library. Reuse an approved, semantically suitable sound instead of searching or downloading a duplicate.
- Open and verify the recorded source page/license note in `assets/licenses/` before reuse. If an asset is missing or unsuitable, search reputable royalty-free libraries and open the source page for each replacement.
- Prefer short sounds that match the visible action and tone. Verify page license/usage statement; do not assume search-result wording is enough.
- Copy the selected approved local asset into the composition folder's `assets/sfx/` when the project is standalone. Do not hotlink a remote URL.
- Use stable lowercase `snake_case` names that state the audible event, e.g. `car_pass_by_whoosh.mp3`, `camera_shutter.mp3`, `footsteps_gravel.mp3`, `ambience_road_wind_traffic.mp3`.
- Add/update `assets/sfx/README.md` as the asset manifest and a project-level provenance note under `assets/licenses/`. Record filename, descriptive title, creator, source URL, license page, duration, and intended use.
- Do not claim public-domain status. Recheck current license terms before reuse or redistribution; never sell the sound files as a standalone pack.

## 3. Plan an audio cue sheet

Before editing the composition, make a compact table with:

`global start | beat | local start | visual trigger | file | duration | gain | fade-in/out`

Use short cues for discrete action and a quiet ambience bed only where it improves continuity. Avoid filling every silent moment. Do not stack multiple similar whooshes. Use fades at clip boundaries and conservative gain; preview against the voice-over, then lower SFX if words become less intelligible.

## 4. Add cues to HyperFrames

- HyperFrames media `data-start` is in global composition seconds. Use `data-duration`, `data-volume`, `data-fade-in`, and `data-fade-out` where useful.
- Audio element example:

```html
<audio id="sfx-camera-shutter-b03" src="assets/sfx/camera_shutter.mp3" data-start="13.8" data-duration="1.2" data-volume="0.22" data-fade-in="0.02" data-fade-out="0.18"></audio>
```

- Give every audio cue a unique descriptive `id`. Do not add a `data-track-index` and assume it controls mixing or paint order; it is only a Studio timeline display hint. If the project convention wants it, use a separate audio lane value consistently, but validate by preview/render.
- For repeating ambience, use a local asset and deterministic clip timing. If a seamless loop needs crossfade not supported by the simple clip attributes, make a pre-mixed loop/stem or overlapping crossfade through a suitable audio workflow; do not pretend a hard loop is seamless.
- Keep VO as its existing element and preserve its timing unless the user explicitly requests VO edits.

## 5. Validate, preview, render safely

- Run project lint/check. Non-blocking known composition warnings are okay to report; do not ignore runtime, layout, or audio errors.
- Snapshot the cue timestamps and listen/preview the affected sections with VO. Check that each SFX onset matches the depicted action, no cue is clipped, and ambience does not mask speech.
- Render to a new revision filename rather than overwrite the approved final, e.g. `tol-webgl-sfx-v1.mp4`.
- Verify output with `ffprobe` (duration, dimensions, fps, audio stream), `volumedetect`, and targeted listening/snapshots. Keep the previous final intact.
- Update the cue sheet and asset manifest when cues or assets change.

## Handoff summary

Report the new render path, cue times, sound sources/license pages, QA status, and any caveats. If only a cue sheet/assets were prepared and no render was completed, say so clearly.
