# Kebijakan audio & Bahasa Indonesia

## Bahasa

- Bahasa narasi default: **Bahasa Indonesia (`id-ID`)**.
- Bahasa lain opsional dan dipilih per proyek; jangan menerjemahkan otomatis tanpa persetujuan.

## Voice-over

| Sumber | Status | Catatan |
|---|---|---|
| Rekaman pengguna | Didukung (upload file audio) | Default paling aman; hak suara milik pengguna |
| TTS lokal | Direncanakan | Piper/alternatif lokal; audit lisensi model |
| Edge TTS | Boleh untuk prototipe | **Online**; butuh internet; bukan dependency final |
| AI voice cloning | Tidak dipakai | Butuh persetujuan eksplisit dan tidak masuk v0.1 |

## Sinkronisasi

- Prototipe UI menampilkan draft preview yang mengikuti waktu audio yang di-upload.
- Timing per kata/kalimat (word timestamps) dan caption 9:16 adalah fase berikutnya.
- Revisi dapat dicatat pada timestamp tertentu (detik) dan disimpan di `edit-requests.json`.

## Mix & kualitas

- Ukur loudness dan true peak sebelum final; hindari clipping.
- Target loudness ditetapkan per platform saat pipeline audio diimplementasikan.
- Jangan menyalin musik/voice/audio pihak ketiga tanpa lisensi yang jelas.
