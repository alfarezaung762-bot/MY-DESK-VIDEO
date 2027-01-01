// Isi caption dan label video ini. Mesinnya di kit/setup1/caption.js. Semua waktu memakai detik video.
Setup1.mulai({
  // Kata yang diberi warna kuning: yang menunjuk gambar atau yang paling penting.
  kunci: `contoh kata kunci`,
  // Caption yang perlu digeser ke atas: { detik kata pertamanya: px }.
  naik: {},
  // Label: hanya kata yang memperjelas gambar, dan tidak pernah di atas wajah. Sesudah klipnya jadi: node rakit.mjs label
  // lbl(teks, mulai, akhir, top, gaya, geser x, putar). top: 112 di bawah watermark, 720 di dada, 1050 di bawah caption.
  // Gaya: kuning merah biru hijau gelap es | besar kecil-judul kecil | angka boom dingin
  label(lbl, tl, AKHIR) {
    // lbl("CONTOH LABEL", 1.2, 2.6, 112, "kuning");
  },
});
