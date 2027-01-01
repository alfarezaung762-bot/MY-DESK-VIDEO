# Skills, style packs, dan artefak terkait

Folder ini memisahkan tanggung jawab artefak (lihat `PLANNING_FRAMEWORK_MOTION_GRAPHICS.md` bagian 10.2):

| Folder | Isi | Status |
|---|---|---|
| `router/motion-router/` | Entry point agent untuk memilih paket | Tidak dipakai; pintu masuknya sekarang `.agents/skills/buat-video/SKILL.md` |
| `production/` | Source/docs workflow produksi agent | `hyperframes-sfx/` (first draft; eval prompts at `hyperframes-sfx/evals/evals.json`) |
| `.agents/skills/` | Skill yang otomatis dapat ditemukan oleh Antigravity/OpenCode | Buatan sendiri: `buat-video/` dan `hyperframes-sfx/`; sisanya pihak ketiga |
| `style-packs/` | Visual bible + token + kompatibilitas engine | 3 prototipe/kandidat first-party |
| `character-systems/` | Rig, pose, ekspresi, konsistensi karakter | Belum ada |
| `engine-guides/` | Instruksi agent per backend | Belum ada |
| `audio-profiles/` | Aturan VO, bahasa, caption, mix | Belum ada |
| `lab/` | Kandidat, inbox (gitignored), laporan audit | `candidates.yaml` kosong |

Style pack **bukan** production skill dan belum tentu bisa dirender. Yang benar-benar runnable saat ini adalah smoke composition di `runtimes/hyperframes` dan `runtimes/remotion`.
