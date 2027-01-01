# rekam-layar — merekam layar TrueHabit asli untuk video

Layar dan geraknya digambar dari kode aplikasi lewat widget test, jadi selalu sama dengan versi terbaru dan tidak memuat data pribadi.

1. Salin berkas `*_test.dart.txt` ke folder `test/` proyek aplikasi dengan nama `zz_..._test.dart`.
2. Isi `REKAM_KE` (folder hasil, berisi `diam/` dan `klip/`) dan `FLUTTER_ROOT`, lalu jalankan `flutter test --no-pub test/zz_..._test.dart` **satu per satu**.
3. **Hapus lagi berkas `zz_` dari proyek aplikasi.**

- `simpan(t, nama)` menghasilkan gambar 1080x2400; `rekam(t, nama, jumlahBingkai, tiap: ...)` menghasilkan klip 60 fps 900x2000.
- `simpanKotak(...)` menulis letak asli tombol dalam dp. Dipakai `sorot()` supaya cincin tidak mencoret tulisan.
- Tulisan yang tampil sebagai kotak hitam berarti gayanya tidak menyebut nama huruf. Buat salinan halamannya di `test/`, tambahkan `fontFamily: 'Roboto'`, lalu impor salinan itu (dipakai untuk timer, formulir tugas, dan Beranda).
- Layar pengingat adalah layar native, bukan Flutter. Tiruannya ada di `kit/dom/layar.js` dengan ukuran dp dari `BlockOverlay.kt`.
- Jangan tampilkan Karakter Video 2 dan 3 (bola); pakai 1, 5, 6, 7, dan 8.
