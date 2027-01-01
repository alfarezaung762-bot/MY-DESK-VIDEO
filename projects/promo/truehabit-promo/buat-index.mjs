// Jadwal video dan bunyi promo. Jalankan setelah mengubahnya: node buat-index.mjs
import { isiJadwal } from "../../../kit/isi-jadwal.mjs";

const KLIP = [
  // id, berkas, mulai, lama, mulai dari detik ke- di berkasnya
  ["v-satu", "satu", 14.95, 1.16],
  ["v-batas", "batas", 18.84, 2.2],
  ["v-batas-kartu", "batas-kartu", 18.84, 2.2],
  ["v-ingat-8", "karakter-8", 24.36, 4.3, 4.3],
  ["v-ingat-1", "karakter-1", 28.48, 1.5, 1.2],
  ["v-pilih-5", "karakter-5", 27.04, 2.9, 0.4],
  ["v-pilih-6", "karakter-6", 27.04, 2.9, 2.2],
  ["v-pilih-1", "karakter-1", 27.04, 2.95, 0.6],
  ["v-pilih-7", "karakter-7", 27.04, 2.9, 1.2],
  ["v-pilih-8", "karakter-8", 27.04, 2.9, 5.4],
  ["v-alarm", "alarm", 31.2, 4.38],
  ["v-timer", "timer_lari", 37.95, 2.72],
  ["v-pomo", "pomo_lari", 37.95, 1.38],
  ["v-centang", "tercentang", 40.5, 4.58],
  ["v-status", "status-kartu", 40.5, 2.6],
  ["v-kalender", "kalender", 48.85, 2.44],
  ["v-kalender-kartu", "kalender-kartu", 48.85, 2.2],
  ["v-hadiah", "hadiah", 51.24, 3.48],
];
const BUNYI = [
  // Pembuka
  ["tap", 3.0, 0.12], ["tap", 3.4, 0.12], ["tap", 3.8, 0.12], ["tap", 4.2, 0.14],
  ["pop", 5.3, 0.2], ["pop", 5.78, 0.2], ["pop", 6.26, 0.2], ["pop", 6.74, 0.2], ["pop", 7.1, 0.22],
  // Niat ditabrak
  ["whoosh", 8.2, 0.14], ["pop", 8.95, 0.2], ["pop", 9.2, 0.2], ["pop", 9.45, 0.24], ["whoosh", 9.8, 0.14],
  // Maskot datang
  ["whoosh", 10.2, 0.2], ["pop", 10.45, 0.18], ["klakson", 11.03, 0.16], ["whoosh", 11.86, 0.18], ["pop", 12.52, 0.16],
  ["lock", 13.24, 0.2], ["lock", 13.8, 0.2], ["lock", 14.24, 0.2], ["success", 14.78, 0.2], ["whoosh", 16.1, 0.14],
  // Dua mode
  ["pop", 17.02, 0.18], ["lock", 17.58, 0.16], ["lock", 17.88, 0.16], ["whoosh", 18.36, 0.14], ["pop", 19.0, 0.16],
  ["lock", 20.62, 0.16], ["tap", 21.76, 0.22], ["tap", 22.36, 0.22], ["whoosh", 22.9, 0.14],
  // Layar pengingat: karakternya bergerak tanpa suara, jadi di sini hanya satu ketukan dan satu desir
  ["tap", 23.78, 0.22], ["whoosh", 24.34, 0.14], ["whoosh", 29.7, 0.14],
  // Alarm, timer, selesai
  ["alarm", 31.25, 0.16], ["tap", 35.1, 0.24], ["whoosh", 35.28, 0.1], ["whoosh", 36.42, 0.13], ["pop", 37.32, 0.18], ["pop", 38.02, 0.18],
  ["success", 39.4, 0.22], ["tap", 40.2, 0.18],
  ["pop", 40.63, 0.18], ["pop", 41.1, 0.18], ["pop", 41.57, 0.18], ["pop", 42.03, 0.18], ["success", 42.24, 0.16],
  ["whoosh", 43.12, 0.14], ["unlock", 43.93, 0.2], ["unlock", 44.4, 0.14], ["pop", 44.66, 0.18], ["tap", 45.12, 0.2],
  ["tap", 46.42, 0.1], ["tap", 46.6, 0.1], ["pop", 46.8, 0.22],
  // Campaign
  ["whoosh", 47.46, 0.16], ["pop", 47.95, 0.16], ["whoosh", 48.46, 0.12],
  ["tap", 49.2, 0.07], ["tap", 49.45, 0.07], ["tap", 49.68, 0.07], ["tap", 49.88, 0.07], ["tap", 50.06, 0.07], ["tap", 50.24, 0.07], ["tap", 50.42, 0.07], ["tap", 50.6, 0.07],
  ["pop", 50.94, 0.22], ["whoosh", 51.02, 0.12], ["tap", 51.74, 0.24], ["success", 51.9, 0.24], ["pop", 53.46, 0.26],
  // Penutup
  ["whoosh", 54.6, 0.16], ["pop", 55.08, 0.22], ["whoosh", 55.86, 0.2], ["success", 57.98, 0.2], ["pop", 58.42, 0.2], ["klakson", 59.1, 0.15],
];
isiJadwal(import.meta.url, { KLIP, BUNYI });
