// Jadwal video dan bunyi tutorial. Jalankan setelah mengubahnya: node buat-index.mjs
import { isiJadwal } from "../../../kit/isi-jadwal.mjs";

const KLIP = [
  // id, berkas, mulai, lama, mulai dari detik ke- di berkasnya, kecepatan
  ["v-izin", "izin", 9.0, 3.24],
  ["v-ketik", "ketik", 19.14, 1.24],
  ["v-jam", "jam", 20.7, 0.65],
  ["v-mode", "mode", 22.3, 2.48],
  ["v-habitmu", "tercentang", 28.35, 1.91],
  ["v-status", "status-kartu", 28.35, 1.91],
  ["v-mode-batas", "mode_batas", 42.2, 0.82],
  ["v-jatah", "batas-kartu", 43.8, 1.22, 0, 1.75],
  ["v-pilih-app", "pilih_app", 45.95, 1.57],
  ["v-ke-tugas", "ke_tugas", 47.62, 0.82],
  ["v-pilih-tugas", "pilih_tugas", 48.5, 1.59],
  ["v-ingat-6", "karakter-6", 52.52, 3.5, 0.3],
  ["v-ingat-5", "karakter-5", 55.96, 1.15, 0.2],
  ["v-pilih-8", "karakter-8", 54.5, 2.55, 5.4],
  ["v-pilih-6", "karakter-6", 54.5, 2.55, 2.4],
  ["v-pilih-5", "karakter-5", 54.5, 2.6, 0.4],
  ["v-pilih-7", "karakter-7", 54.5, 2.55, 1.2],
  ["v-pilih-1", "karakter-1", 54.5, 2.55, 0.8],
  ["v-alarm", "alarm", 58.62, 5.4],
  ["v-pomo", "pomo_lari", 74.05, 1.38],
  ["v-istirahat", "istirahat", 75.6, 3.96],
  ["v-centang", "tercentang", 79.7, 2.26],
  ["v-campaign", "campaign_gulir", 84.15, 0.97],
  ["v-kalender", "kalender", 86.0, 1.72, 0, 1.5],
  ["v-kalender-kartu", "kalender-kartu", 86.0, 1.5, 0, 1.5],
  ["v-hadiah", "hadiah", 87.72, 2.4, 0.2],
];
const BUNYI = [
  // Pembuka
  ["whoosh", 0.05, 0.18], ["klakson", 0.98, 0.14], ["whoosh", 2.05, 0.12],
  ["pop", 2.8, 0.16], ["pop", 3.22, 0.16], ["pop", 3.64, 0.16], ["pop", 4.06, 0.16],
  ["lock", 5.05, 0.18], ["lock", 5.33, 0.18], ["lock", 5.62, 0.18],
  ["pop", 6.62, 0.14], ["pop", 6.9, 0.14], ["pop", 7.18, 0.14], ["success", 7.46, 0.16], ["whoosh", 8.0, 0.14],
  // Izin
  ["pop", 9.58, 0.15], ["pop", 10.04, 0.15], ["pop", 10.51, 0.15], ["pop", 10.98, 0.15], ["success", 11.45, 0.16],
  ["whoosh", 12.36, 0.12], ["tap", 13.72, 0.2], ["whoosh", 14.2, 0.12], ["tap", 15.85, 0.22], ["whoosh", 16.42, 0.12],
  // Tugas baru
  ["tap", 18.3, 0.22], ["whoosh", 18.5, 0.1],
  ["tap", 19.3, 0.05], ["tap", 19.5, 0.05], ["tap", 19.7, 0.05], ["tap", 19.9, 0.05], ["tap", 20.1, 0.05],
  ["pop", 20.83, 0.15], ["pop", 21.12, 0.12], ["tap", 23.32, 0.22], ["tap", 24.03, 0.14], ["tap", 24.33, 0.14], ["pop", 24.55, 0.18],
  // Habitmu
  ["whoosh", 26.7, 0.12], ["pop", 28.12, 0.14], ["pop", 28.48, 0.16], ["pop", 28.95, 0.16], ["pop", 29.42, 0.16], ["pop", 29.88, 0.18],
  ["tap", 30.55, 0.05], ["tap", 30.73, 0.05], ["tap", 30.91, 0.05], ["tap", 31.09, 0.05], ["tap", 31.27, 0.07], ["success", 31.46, 0.13], ["pop", 32.56, 0.13], ["pop", 32.77, 0.13], ["pop", 32.98, 0.13], ["pop", 33.19, 0.13],
  // Blokir
  ["tap", 36.38, 0.22], ["tap", 38.6, 0.2], ["pop", 39.12, 0.14], ["lock", 39.62, 0.18], ["lock", 39.92, 0.18], ["lock", 40.22, 0.18], ["tap", 42.3, 0.22], ["tap", 43.58, 0.22], ["pop", 43.72, 0.14], ["lock", 44.9, 0.22], ["whoosh", 45.55, 0.1],
  ["tap", 46.08, 0.22], ["tap", 46.52, 0.22], ["tap", 46.95, 0.22], ["tap", 47.72, 0.2], ["tap", 48.63, 0.2], ["tap", 49.1, 0.2], ["pop", 49.6, 0.16],
  // Layar pengingat: karakternya bergerak tanpa suara
  ["whoosh", 50.6, 0.12], ["tap", 52.08, 0.22], ["whoosh", 52.5, 0.13],
  // Alarm
  ["whoosh", 56.8, 0.12], ["alarm", 58.65, 0.16], ["tap", 63.4, 0.22], ["whoosh", 63.6, 0.1],
  // Timer
  ["whoosh", 64.9, 0.12], ["tap", 66.68, 0.22], ["pop", 66.88, 0.14], ["tap", 69.0, 0.22], ["whoosh", 69.2, 0.1], ["whoosh", 70.4, 0.1],
  ["whoosh", 71.3, 0.12], ["pop", 71.86, 0.2], ["alarm", 75.62, 0.12], ["tap", 78.75, 0.22], ["whoosh", 79.35, 0.12],
  ["pop", 79.83, 0.16], ["pop", 80.3, 0.16], ["pop", 80.77, 0.16], ["success", 81.24, 0.18], ["unlock", 82.18, 0.2], ["pop", 82.66, 0.16],
  // Campaign
  ["whoosh", 83.3, 0.12], ["whoosh", 85.74, 0.1], ["tap", 86.3, 0.06], ["tap", 86.55, 0.06], ["tap", 86.78, 0.06], ["tap", 87.0, 0.06], ["pop", 87.36, 0.18],
  ["tap", 88.06, 0.22], ["success", 88.24, 0.24],
  // Bantuan dan penutup
  ["whoosh", 89.95, 0.12], ["tap", 91.68, 0.22], ["pop", 91.9, 0.14], ["tap", 93.2, 0.18], ["whoosh", 93.75, 0.18], ["pop", 94.25, 0.16], ["klakson", 94.94, 0.14], ["success", 95.1, 0.16],
];
isiJadwal(import.meta.url, { KLIP, BUNYI });
