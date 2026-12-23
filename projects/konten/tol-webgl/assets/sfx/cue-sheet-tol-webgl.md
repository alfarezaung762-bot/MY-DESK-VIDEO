# Audio cue sheet — Tol WebGL v1

All starts are **global film seconds**. Do not change the narration clip. Keep every effect below VO level and verify against the picture in preview.

## Ambience bed

The ambience source is 26.544 seconds. Use four local clips with short fades and 1.544-second overlap to cover the full 80.14-second film without a hard gap. The sound is a soft exterior road/wind bed; it is intentionally very quiet because it already contains distant traffic.

| Cue ID | Start | Duration | Gain | Fade in/out | Asset |
|---|---:|---:|---:|---:|---|
| `sfx-ambience-road-01` | 0.000 | 26.544 | 0.08 | 1.5 / 2.0 | `ambience_road_wind_traffic.mp3` |
| `sfx-ambience-road-02` | 25.000 | 26.544 | 0.08 | 2.0 / 2.0 | same |
| `sfx-ambience-road-03` | 50.000 | 26.544 | 0.08 | 2.0 / 2.0 | same |
| `sfx-ambience-road-04` | 75.000 | 5.140 | 0.08 | 2.0 / 1.0 | same |

## Action cues

| Cue ID | Global start | Beat/local start | Duration | Gain | Asset | Visual sync |
|---|---:|---:|---:|---:|---|---|
| `sfx-car-pass-b01` | 1.750 | B01 / 1.750 | 2.000 | 0.18 | `car_pass_by_whoosh.mp3` | A vehicle passes during the low road approach |
| `sfx-car-pass-b02` | 5.750 | B02 / 1.650 | 2.000 | 0.18 | same | Passing traffic in the danger/crash setup |
| `sfx-car-pass-b05` | 26.250 | B05 / 5.700 | 2.000 | 0.16 | same | Passing traffic under the breakdown-steps explanation |
| `sfx-car-pass-b06` | 36.000 | B06 / 5.550 | 2.000 | 0.16 | same | Passing-vehicle close-up; keep under the safety narration |
| `sfx-camera-shutter-b03` | 14.350 | B03 / 5.375 | 1.300 | 0.24 | `camera_shutter.mp3` | Shutter timed to the character photo flash near local 5.51 s |
| `sfx-footsteps-passenger-b09` | 56.400 | B09 / 3.900 | 3.600 | 0.18 | `footsteps_gravel.mp3` | Passenger exits / steps to roadside |
| `sfx-car-pass-b07` | 46.150 | B07 / 3.900 | 2.000 | 0.18 | `car_pass_by_whoosh.mp3` | Wrong-way car shot starts at local 3.85 s |
| `sfx-car-pass-b10` | 61.550 | B10 / 0.863 | 2.000 | 0.16 | same | Arriving amber car enters rest-area route |
| `sfx-car-pass-b11` | 65.050 | B11 / 1.738 | 2.000 | 0.16 | same | Passing traffic under roadside speed-sign shot |
| `sfx-car-pass-b08` | 49.100 | B08 / 0.725 | 2.000 | 0.18 | same | Shoulder-overtake movement |
| `sfx-footsteps-b12-a` | 67.900 | B12 / 0.213 | 3.800 | 0.18 | `footsteps_gravel.mp3` | Pedestrian starts walking toward the toll gate |
| `sfx-car-pass-truck-b12` | 70.050 | B12 / 2.363 | 2.000 | 0.16 | `car_pass_by_whoosh.mp3` | Truck approaches the barrier; keep restrained because it brakes to a stop |
| `sfx-footsteps-b12-b` | 72.550 | B12 / 4.863 | 1.800 | 0.16 | `footsteps_gravel.mp3` | Short second walking movement before the barrier shot ends |

## Mix notes

- These are starting gains, not a final loudness guarantee. Check on headphones and phone speaker with VO playing.
- If the ambience masks speech, reduce it first (suggested range 0.04–0.07). If a cue feels detached from the visual, move or remove it rather than increasing volume.
- The current source VO is unchanged; don't normalize it together with SFX until the SFX balance is approved.
- Last beat ends at 80.14 s. Keep all cues within that bound.
