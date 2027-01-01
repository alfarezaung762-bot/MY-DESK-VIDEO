// Membuat video dari awal sampai akhir. Aman dihentikan dan dilanjutkan: node projects/konten/<id>/buat.mjs
// Mengulang satu adegan: hapus assets/video/<id>.mp4, lalu jalankan lagi. Mesinnya di kit/setup1/buat.mjs.
import { buat } from "../../../kit/setup1/buat.mjs";
await buat(import.meta.url, { sampel: 24, jeda: 40 });
