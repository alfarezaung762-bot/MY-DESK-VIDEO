# Intake gaya & skill baru

Prosedur ringkas; detail di `PLANNING_FRAMEWORK_MOTION_GRAPHICS.md` bagian 10.3.

1. **Catat sumber**: URL, commit/tanggal, maintainer, file LICENSE/NOTICE, kategori artefak.
2. **Klasifikasikan** apa yang ditemukan: style pack, production skill, character system, recipe, atau engine/runtime. Pilih kategori terkecil yang cukup.
3. **Jangan jalankan installer** atau menyalin aset ke folder aktif. Simpan kandidat di `skills/lab/inbox/` (gitignored).
4. **Audit manual**: baca `SKILL.md`, script, dependency, panggilan jaringan, dan asal aset/font/audio.
5. **Buat paket first-party** dengan ID stabil, `style.yaml`, `STYLE.md`, kompatibilitas engine, dan status jujur (`candidate → audited → prototype → verified`).
6. **Uji satu scene/short preview**, inspeksi contact sheet, keterbacaan, dan waktu render.
7. Update `catalog/compatibility.yaml`; gaya yang belum lulus tetap `enabled: false` atau berada di lab.

Repo publik atau gratis diunduh tidak otomatis berarti boleh disalin, diubah, atau dipakai komersial. Bila lisensi tidak jelas, jangan salin file/aset.
