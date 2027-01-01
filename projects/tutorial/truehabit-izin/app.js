/* TrueHabit - Tutorial perizinan (foto asli HP + kamera 2D, HyperFrames/GSAP).
   Koordinat memakai ukuran layar HP asli: 720 x 1600. */
const DURATION = 127.2;
const K = 460 / 720;            // layar HP asli -> layar ponsel di kanvas
const SX = 130, SY = 80;        // posisi layar ponsel di dalam panggung
const VX = 360, VY = 596;       // titik fokus kamera di kanvas 720x1280
const FADE = 0.2;

const tl = gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });
const $ = (s) => document.querySelector(s);
function el(tag, cls, html) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (html != null) e.innerHTML = html;
  return e;
}

/* ---------------------------------------------------------------- ADEGAN
   bar: warna ikon bilah status ("gelap" di latar terang, "terang" di latar gelap)
   strip: halaman panjang yang digulir di bawah kepala halaman (tinggi 298) */
const TOMBOL = (y) => ({ box: [506, y - 45, 140, 90], r: 26 });
const SCENES = [
  // Pembuka: lima izin
  { img: "izin0", t0: 4.55, t1: 11.1, bar: "gelap",
    nomor: [[5.35, 558], [5.85, 729], [6.35, 900], [6.85, 1068], [7.35, 1239]] },
  { img: "rumah0", t0: 10.95, t1: 14.75, bar: "gelap",
    spots: [{ t0: 12.45, t1: 14.65, box: [418, 112, 70, 70], r: 35 }],
    taps: [{ t: 14.35, x: 453, y: 147 }] },
  { img: "izin1", t0: 14.6, t1: 17.5, bar: "gelap",
    spots: [{ t0: 14.95, t1: 17.35, box: [34, 484, 650, 136], r: 34, color: "green" }] },

  // 1. Notifikasi
  { img: "izin0", t0: 17.35, t1: 23.0, bar: "gelap",
    spots: [{ t0: 17.6, t1: 19.75, box: [34, 484, 650, 150], r: 34 },
            { t0: 22.3, t1: 22.95, ...TOMBOL(558) }],
    taps: [{ t: 22.72, x: 576, y: 558 }],
    notif: { t0: 19.8, t1: 22.2 } },
  { img: "c10", t0: 22.9, t1: 24.35, bar: "redup",
    spots: [{ t0: 23.1, t1: 24.3, box: [52, 792, 616, 94], r: 26 }],
    taps: [{ t: 24.0, x: 360, y: 838 }] },
  { img: "izin1a", t0: 24.25, t1: 26.95, bar: "gelap",
    spots: [{ t0: 24.95, t1: 26.85, box: [34, 636, 650, 152], r: 34 }],
    taps: [{ t: 26.65, x: 576, y: 711 }] },
  { img: "l03", t0: 26.8, t1: 27.4, bar: "terang", taps: [{ t: 27.25, x: 619, y: 475 }] },
  { img: "l02", t0: 27.3, t1: 28.15, bar: "terang",
    spots: [{ t0: 27.35, t1: 28.05, box: [31, 396, 656, 162], r: 40, label: "Aktif \u2713", pos: "bottom", color: "green" }] },

  // 2. Aksesibilitas
  { img: "izin1", t0: 28.0, t1: 31.35, bar: "gelap",
    spots: [{ t0: 28.2, t1: 31.2, box: [34, 636, 650, 152], r: 34 }] },
  { img: "kalk", t0: 31.2, t1: 36.2, bar: "terang", hadang: { t: 32.1, maskot: "#maskot" } },
  { img: "izin1", t0: 36.05, t1: 36.95, bar: "gelap",
    spots: [{ t0: 36.1, t1: 36.9, ...TOMBOL(711) }],
    taps: [{ t: 36.6, x: 576, y: 711 }] },
  { img: "izin1d", t0: 36.8, t1: 39.1, bar: "redup",
    spots: [{ t0: 37.35, t1: 39.0, box: [252, 1326, 342, 84], r: 24 }],
    taps: [{ t: 38.75, x: 423, y: 1368 }] },
  { strip: "a11y", t0: 38.95, t1: 51.55, bar: "terang", gulir: [[39.35, 1.15, 402]],
    spots: [{ t0: 40.55, t1: 42.2, box: [50, 1158, 220, 56], r: 28 },
            { t0: 42.35, t1: 46.0, box: [152, 1210, 392, 46], r: 16 },
            { t0: 50.95, t1: 51.5, box: [44, 1150, 620, 146], r: 30 }],
    taps: [{ t: 51.3, x: 300, y: 1221 }] },
  { img: "d07", t0: 51.4, t1: 55.35, bar: "terang",
    spots: [{ t0: 51.75, t1: 53.9, box: [32, 238, 656, 106], r: 34 },
            { t0: 54.0, t1: 55.0, box: [32, 350, 656, 110], r: 34, label: "Bukan yang ini \u2715", pos: "bottom", color: "red" }],
    taps: [{ t: 55.2, x: 619, y: 288 }] },
  { img: "d08", t0: 55.25, t1: 57.15, bar: "redup",
    spots: [{ t0: 55.75, t1: 57.05, box: [396, 1370, 256, 88], r: 26 }],
    taps: [{ t: 56.85, x: 523, y: 1414 }] },
  { img: "d09", t0: 57.0, t1: 57.75, bar: "terang",
    spots: [{ t0: 57.05, t1: 57.7, box: [32, 238, 656, 106], r: 34, label: "Aktif \u2713", pos: "bottom", color: "green" }] },

  // 3. Akses data penggunaan
  { img: "izin2", t0: 57.6, t1: 60.6, bar: "gelap",
    spots: [{ t0: 57.8, t1: 60.45, box: [34, 792, 650, 152], r: 34 }] },
  { img: "s06", t0: 60.45, t1: 63.75, bar: "terang",
    spots: [{ t0: 60.8, t1: 63.6, box: [34, 584, 652, 208], r: 34 }] },
  { img: "izin2", t0: 63.6, t1: 64.3, bar: "gelap", taps: [{ t: 64.05, x: 576, y: 867 }] },
  { img: "izin2d", t0: 64.2, t1: 65.95, bar: "redup",
    spots: [{ t0: 64.45, t1: 65.9, box: [252, 1012, 342, 84], r: 24 }],
    taps: [{ t: 65.65, x: 423, y: 1053 }] },
  { img: "e04", t0: 65.8, t1: 67.2, bar: "terang",
    spots: [{ t0: 66.0, t1: 67.1, box: [31, 530, 656, 138], r: 40 }],
    taps: [{ t: 66.95, x: 619, y: 598 }] },
  { img: "e05", t0: 67.05, t1: 67.95, bar: "terang",
    spots: [{ t0: 67.1, t1: 67.85, box: [31, 530, 656, 138], r: 40, label: "Aktif \u2713", pos: "bottom", color: "green" }] },
  { strip: "data", t0: 67.75, t1: 71.4, bar: "terang", gulir: [[68.35, 1.3, 898]],
    spots: [{ t0: 69.7, t1: 71.3, box: [44, 1306, 620, 122], r: 30 }] },

  // 4. Tampilkan di atas aplikasi lain
  { img: "izin3", t0: 71.25, t1: 74.75, bar: "gelap",
    spots: [{ t0: 71.5, t1: 74.55, box: [34, 946, 650, 152], r: 34 }] },
  { img: "kalk", t0: 74.6, t1: 77.05, bar: "terang", hadang: { t: 75.0, maskot: "#maskot2", bawah: true } },
  { img: "izin3", t0: 76.95, t1: 77.75, bar: "gelap", taps: [{ t: 77.42, x: 576, y: 1020 }] },
  { strip: "atas", t0: 77.6, t1: 80.85, bar: "terang", gulir: [[77.9, 1.75, 3004]],
    spots: [{ t0: 79.65, t1: 80.8, box: [44, 1184, 620, 122], r: 30 }],
    taps: [{ t: 80.6, x: 300, y: 1246 }] },
  { img: "g20", t0: 80.7, t1: 82.0, bar: "terang",
    spots: [{ t0: 80.95, t1: 81.95, box: [31, 530, 656, 164], r: 40 }],
    taps: [{ t: 81.8, x: 619, y: 612 }] },
  { img: "g21", t0: 81.9, t1: 82.9, bar: "terang",
    spots: [{ t0: 81.95, t1: 82.8, box: [31, 530, 656, 164], r: 40, label: "Aktif \u2713", pos: "bottom", color: "green" }] },

  // 5. Hemat baterai
  { img: "izin4", t0: 82.7, t1: 85.7, bar: "gelap",
    spots: [{ t0: 82.95, t1: 85.55, box: [34, 1099, 650, 152], r: 34 }] },
  { img: "alarm", t0: 85.55, t1: 89.7, bar: "gelap",
    spots: [{ t0: 85.95, t1: 89.55, box: [150, 616, 420, 420], r: 210 }] },
  { img: "izin4", t0: 89.55, t1: 90.2, bar: "gelap", taps: [{ t: 89.98, x: 576, y: 1173 }] },
  { img: "i01", t0: 90.1, t1: 92.3, bar: "redup",
    spots: [{ t0: 90.4, t1: 91.45, box: [52, 536, 616, 504], r: 14 },
            { t0: 91.5, t1: 92.2, box: [500, 934, 152, 90], r: 22 }],
    taps: [{ t: 92.05, x: 576, y: 979 }] },
  { img: "izin5", t0: 92.2, t1: 97.3, bar: "gelap", rayakan: 92.45 },

  // Tambahan
  { img: "izin5g", t0: 97.15, t1: 101.0, bar: "gelap",
    spots: [{ t0: 97.45, t1: 100.95, box: [34, 1082, 650, 198], r: 34 }],
    taps: [{ t: 100.75, x: 576, y: 1179 }] },
  { img: "j02", t0: 100.85, t1: 103.35, bar: "redup",
    spots: [{ t0: 102.15, t1: 103.25, box: [72, 1240, 576, 98], r: 30 }],
    taps: [{ t: 103.0, x: 360, y: 1289 }] },
  { img: "j03", t0: 103.2, t1: 105.85, bar: "terang",
    spots: [{ t0: 104.2, t1: 105.8, box: [44, 934, 632, 102], r: 30 }],
    taps: [{ t: 105.55, x: 300, y: 984 }] },
  { img: "j04", t0: 105.7, t1: 107.3, bar: "terang",
    spots: [{ t0: 106.0, t1: 107.25, box: [38, 474, 644, 144], r: 34 }],
    taps: [{ t: 107.05, x: 619, y: 542 }] },
  { img: "j05", t0: 107.15, t1: 108.05, bar: "redup", taps: [{ t: 107.85, x: 523, y: 905 }] },
  { img: "j07", t0: 107.95, t1: 109.05, bar: "terang",
    spots: [{ t0: 108.0, t1: 109.0, box: [32, 742, 656, 136], r: 40 }],
    taps: [{ t: 108.85, x: 619, y: 809 }] },
  { img: "j08", t0: 108.95, t1: 118.75, bar: "terang",
    spots: [{ t0: 109.0, t1: 109.7, box: [32, 742, 656, 136], r: 40, label: "Aktif \u2713", pos: "bottom", color: "green" }] },
  { img: "o02", t0: 118.6, t1: 122.75, bar: "terang",
    spots: [{ t0: 119.7, t1: 121.2, box: [30, 88, 500, 88], r: 26 },
            { t0: 121.25, t1: 122.6, box: [34, 200, 652, 126], r: 28 }] },
  { img: "rumah1", t0: 122.6, t1: 124.2, bar: "gelap" },
];

/* Kamera: [mulai, durasi, fokusX, fokusY, skala] dalam koordinat layar HP */
const CAMERA = [
  [10.75, 0.7, 400, 330, 1.45],
  [14.45, 0.7, 360, 640, 1.3],
  [17.25, 0.7, 360, 640, 1.4],
  [22.15, 0.6, 400, 690, 1.45],
  [24.25, 0.7, 360, 760, 1.4],
  [26.7, 0.45, 360, 600, 1.4],
  [27.95, 0.7, 360, 760, 1.4],
  [31.0, 0.7, 360, 800, 1.0],
  [35.95, 0.6, 400, 790, 1.4],
  [36.75, 0.6, 360, 790, 1.12],
  [38.85, 0.6, 360, 800, 1.0],
  [40.35, 0.8, 340, 1180, 1.5],
  [42.1, 0.7, 356, 1226, 1.72],
  [45.95, 0.6, 360, 1000, 1.15],
  [50.75, 0.6, 340, 1180, 1.45],
  [51.45, 0.6, 360, 430, 1.45],
  [55.25, 0.7, 380, 1100, 1.3],
  [56.95, 0.5, 360, 430, 1.45],
  [57.6, 0.7, 360, 840, 1.4],
  [60.35, 0.7, 360, 740, 1.4],
  [63.55, 0.5, 400, 860, 1.4],
  [64.2, 0.6, 360, 930, 1.35],
  [65.75, 0.6, 360, 620, 1.45],
  [67.75, 0.6, 360, 800, 1.0],
  [69.35, 0.7, 340, 1240, 1.45],
  [71.15, 0.7, 360, 960, 1.4],
  [74.45, 0.6, 360, 800, 1.0],
  [79.35, 0.6, 340, 1180, 1.4],
  [80.75, 0.6, 360, 640, 1.45],
  [82.65, 0.7, 360, 1080, 1.4],
  [85.45, 0.7, 360, 800, 1.0],
  [89.45, 0.5, 400, 1100, 1.4],
  [90.1, 0.6, 360, 820, 1.35],
  [92.2, 0.6, 360, 800, 1.0],
  [97.05, 0.7, 360, 1080, 1.35],
  [100.9, 0.6, 360, 800, 1.0],
  [102.0, 0.6, 360, 1150, 1.3],
  [103.2, 0.5, 360, 860, 1.25],
  [105.75, 0.6, 360, 700, 1.4],
  [109.55, 0.6, 360, 800, 1.0],
  [118.65, 0.7, 360, 300, 1.55],
  [122.55, 0.6, 360, 800, 1.0],
];

const KICKERS = [
  [11.2, 17.3, "Mulai dari Beranda"],
  [17.4, 27.95, "Izin 1 \u2022 Notifikasi"],
  [28.0, 57.55, "Izin 2 \u2022 Aksesibilitas"],
  [57.6, 71.2, "Izin 3 \u2022 Data penggunaan"],
  [71.25, 82.65, "Izin 4 \u2022 Di atas aplikasi lain"],
  [82.7, 92.9, "Izin 5 \u2022 Hemat baterai"],
  [97.2, 118.55, "Izin tambahan"],
  [118.6, 122.7, "Masih bingung?"],
];
/* Lima penanda di atas: menyala hijau saat izinnya selesai */
const SELESAI = [24.35, 57.05, 67.1, 81.95, 92.25];

/* Menu yang namanya berbeda di HP lain: hanya tulisannya, bukan layar tiruan */
const INFO = [
  { t0: 46.05, t1: 50.8, judul: "Belum ketemu?", kecil: "Di sebagian HP, TrueHabit ada di dalam menu ini",
    menu: [[47.35, "Aplikasi yang Diunduh"], [49.0, "Aplikasi Terinstal"]] },
  { t0: 109.75, t1: 113.3, judul: "Di sebagian HP lainnya", kecil: "Nama izinnya berbeda",
    menu: [[111.3, "Mulai Otomatis"]] },
  { t0: 113.4, t1: 118.55, judul: "Ada daftar aplikasi tidur?", kecil: "Pastikan TrueHabit tidak ada di dalamnya",
    menu: [[114.6, "Aplikasi Tidur"]], larang: 116.4 },
];

const CAPTIONS = [
  [0.0, 4.35, "Berikut ini tutorial untuk mengaktifkan <b>seluruh perizinan TrueHabit.</b>"],
  [4.74, 7.75, "Ada <b>lima izin</b> yang wajib banget kamu aktifkan,"],
  [7.87, 10.85, "supaya <b>TrueHabit</b> berjalan sempurna di HP kamu."],
  [11.3, 14.72, "Buka <b>TrueHabit,</b> lalu ketuk <b>tanda peringatan merah</b> di atas."],
  [14.92, 17.1, "Kartu yang sudah <b>hijau,</b> lewati saja."],
  [17.42, 19.5, "Izin pertama, <b>Notifikasi.</b>"],
  [19.67, 22.25, "Gunanya supaya <b>pengingat tugasmu muncul.</b>"],
  [22.44, 24.6, "Ketuk, lalu tekan <b>Izinkan.</b>"],
  [24.79, 27.8, "Kalau ada kartu <b>Alarm Tepat Waktu,</b> nyalakan juga."],
  [28.01, 30.3, "Izin kedua, <b>Aksesibilitas.</b>"],
  [30.45, 33.3, "Ini penting banget, supaya <b>layar hadangan</b> bisa muncul"],
  [33.4, 36.1, "saat kamu membuka aplikasi yang <b>diblokir.</b>"],
  [36.32, 39.05, "Langkahnya, tekan <b>Setuju dan Lanjutkan,</b>"],
  [39.18, 41.8, "lalu cari TrueHabit yang ada <b>gambar tangannya.</b>"],
  [41.95, 45.95, "Di bawah namanya bertulisan: <b>menutup aplikasi yang kamu blokir.</b>"],
  [46.1, 50.75, "Kalau belum ketemu, buka menu <b>Aplikasi yang Diunduh</b> atau <b>Aplikasi Terinstal.</b>"],
  [51.0, 53.88, "Ketuk, lalu geser sakelar yang <b>paling atas,</b>"],
  [53.97, 55.25, "bukan yang <b>Pintasan.</b>"],
  [55.4, 57.45, "Terakhir, tekan <b>Izinkan.</b>"],
  [57.63, 60.35, "Izin ketiga, <b>Akses Data Penggunaan.</b>"],
  [60.51, 64.1, "Gunanya untuk menghitung <b>berapa lama</b> kamu memakai aplikasi."],
  [64.29, 67.5, "Tekan <b>Setuju dan Lanjutkan,</b> lalu geser sakelarnya."],
  [67.7, 71.1, "Kalau yang terbuka <b>daftar aplikasi,</b> cari TrueHabit dulu."],
  [71.32, 74.45, "Izin keempat, <b>Tampilkan di Atas Aplikasi Lain.</b>"],
  [74.63, 77.45, "Gunanya supaya <b>layar pengingatnya</b> bisa muncul."],
  [77.58, 80.2, "Gulir daftarnya sampai ketemu <b>TrueHabit,</b>"],
  [80.4, 82.55, "ketuk, lalu <b>geser sakelarnya.</b>"],
  [82.78, 85.4, "Izin kelima, <b>Abaikan Hemat Baterai.</b>"],
  [85.55, 89.8, "Gunanya supaya <b>alarm tetap berbunyi</b> walaupun HP sedang hemat daya."],
  [89.99, 92.75, "Saat pertanyaannya muncul, tekan <b>Izinkan.</b>"],
  [93.01, 97.2, "Kalau semuanya sudah aktif tapi pemblokirnya masih suka <b>berhenti sendiri,</b>"],
  [97.35, 100.95, "ada satu izin tambahan, yaitu <b>Peluncuran Otomatis.</b>"],
  [101.09, 102.85, "Letaknya <b>berbeda</b> di tiap HP."],
  [103.03, 105.75, "Di sebagian HP, buka <b>Penggunaan baterai,</b>"],
  [105.86, 109.6, "lalu nyalakan <b>aktivitas latar belakang</b> dan <b>peluncuran otomatis.</b>"],
  [109.74, 113.25, "Di sebagian HP lainnya, namanya <b>Mulai Otomatis.</b>"],
  [113.4, 115.8, "Kalau HP kamu punya daftar <b>aplikasi tidur,</b>"],
  [115.92, 118.4, "pastikan TrueHabit <b>tidak ada</b> di dalamnya."],
  [118.63, 122.4, "Kalau masih bingung, ketik nama izinnya di <b>kolom pencarian Pengaturan.</b>"],
  [122.59, 127.2, "Selesai. Sekarang <b>TrueHabit</b> siap menemani harimu."],
];

/* ------------------------------------------------------------ BANGUN DOM */
const screenEl = $("#screen");
const SHOTS = "assets/images/shots/";
const place = (e, x, y, w, h) => Object.assign(e.style, { left: x * K + "px", top: y * K + "px", width: w * K + "px", height: h * K + "px" });

const BAR = '<span>09.41</span><svg viewBox="0 0 64 20" aria-hidden="true"><path d="M2 15h3v3H2zM7 11h3v7H7zM12 7h3v11h-3zM17 3h3v15h-3z"/><path d="M34 5a12 12 0 0 1 8.6 3.6l-1.7 1.8a9.6 9.6 0 0 0-13.8 0l-1.7-1.8A12 12 0 0 1 34 5zm0 5a7 7 0 0 1 5 2.1L34 17.4l-5-5.3A7 7 0 0 1 34 10z"/><path d="M48 5h12a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H48a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/></svg>';

SCENES.forEach((sc) => {
  const div = el("div", "scene");
  if (sc.strip) {
    const win = el("div", "strip");
    const long = el("img", "long");
    long.src = `${SHOTS}${sc.strip}_strip.jpg`;
    win.appendChild(long);
    const head = el("img", "head");
    head.src = `${SHOTS}${sc.strip}_kepala.jpg`;
    const foot = el("img", "foot");
    foot.src = SHOTS + "kaki.jpg";
    div.append(win, head, foot);
    sc.gulir.forEach(([t, d, y]) => tl.fromTo(long, { y: 0 }, { y: -y * K, duration: d, ease: "power2.inOut" }, t));
  } else {
    const img = el("img", "shot");
    img.src = `${SHOTS}${sc.img}.jpg`;
    div.appendChild(img);
  }
  div.appendChild(el("div", "bar " + sc.bar, BAR));

  if (sc.hadang) {
    const redup = el("div", "redupkan");
    const kartu = el("div", "hadangan");
    const foto = el("img");
    foto.src = SHOTS + "r02.jpg";
    const v = $(sc.hadang.maskot);
    place(v, 165, 641.5, 390, 390.5);
    kartu.append(foto, v);
    div.append(redup, kartu);
    tl.fromTo(redup, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.25, ease: "none" }, sc.hadang.t);
    tl.fromTo(kartu, sc.hadang.bawah ? { autoAlpha: 0, y: 260, scale: 0.94 } : { autoAlpha: 0, y: 0, scale: 0.72 },
      { autoAlpha: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.35)" }, sc.hadang.t);
  }

  (sc.nomor || []).forEach(([t, y], i) => {
    const n = el("div", "nomor", String(i + 1));
    n.style.left = 34 * K + "px";
    n.style.top = y * K + "px";
    div.appendChild(n);
    tl.fromTo(n, { autoAlpha: 0, scale: 0.2 }, { autoAlpha: 1, scale: 1, duration: 0.42, ease: "back.out(2)" }, t);
  });

  if (sc.notif) {
    const n = el("img", "notif");
    n.src = SHOTS + "notif.jpg";
    div.appendChild(n);
    tl.fromTo(n, { y: -150, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.5, ease: "back.out(1.3)" }, sc.notif.t0);
    tl.to(n, { y: -150, autoAlpha: 0, duration: 0.28, ease: "power2.in" }, sc.notif.t1 - 0.28);
  }

  (sc.spots || []).forEach((sp) => {
    const [bx, by, bw, bh] = sp.box;
    const spot = el("div", "spot" + (sp.color ? " " + sp.color : ""));
    place(spot, bx, by, bw, bh);
    spot.style.borderRadius = sp.r * K + "px";
    const glow = el("div", "glow");
    spot.appendChild(glow);
    div.appendChild(spot);
    if (sp.label) {
    const lbl = el("div", "lbl", sp.label);
    const estW = sp.label.length * 8.6 + 30;
    const lblH = 33;
    const centerX = bx * K + (bw * K) / 2;
    const leftScreen = Math.max(8, Math.min(460 - 8 - estW, centerX - estW / 2));
    lbl.style.left = leftScreen - bx * K - 4 + "px";
    if (sp.pos === "top") lbl.style.top = -(lblH + 10 + 4) + "px";
    else lbl.style.top = bh * K + 6 + "px";
    spot.appendChild(lbl);
    }
    const dur = sp.t1 - sp.t0;
    tl.fromTo(spot, { autoAlpha: 0, scale: 1.06 }, { autoAlpha: 1, scale: 1, duration: Math.min(0.32, dur * 0.4), ease: "power3.out" }, sp.t0);
    tl.to(spot, { autoAlpha: 0, duration: 0.16, ease: "power2.in" }, sp.t1 - 0.16);
    tl.fromTo(glow, { opacity: 0.2 }, { opacity: 0.95, duration: 0.45, yoyo: true, repeat: Math.max(1, Math.floor(dur / 0.45)), ease: "sine.inOut" }, sp.t0);
  });

  (sc.taps || []).forEach((tp) => {
    const tap = el("div", "tap");
    tap.style.left = tp.x * K + "px";
    tap.style.top = tp.y * K + "px";
    const ring = el("div", "ring");
    const dot = el("div", "dot");
    tap.append(ring, dot);
    div.appendChild(tap);
    gsap.set([ring, dot], { autoAlpha: 0 });
    tl.fromTo(dot, { autoAlpha: 0, scale: 1.7 }, { autoAlpha: 1, scale: 1, duration: 0.3, ease: "power2.out" }, tp.t - 0.4);
    tl.to(dot, { scale: 0.72, duration: 0.09, ease: "power2.in" }, tp.t - 0.06);
    tl.fromTo(ring, { autoAlpha: 0, scale: 0.35 }, { autoAlpha: 0.95, scale: 0.5, duration: 0.04, ease: "none" }, tp.t);
    tl.to(ring, { autoAlpha: 0, scale: 1.75, duration: 0.5, ease: "power2.out" }, tp.t + 0.04);
    tl.to(dot, { autoAlpha: 0, duration: 0.2, ease: "power1.in" }, tp.t + 0.2);
  });

  screenEl.appendChild(div);
  tl.fromTo(div, { autoAlpha: 0 }, { autoAlpha: 1, duration: FADE, ease: "none" }, sc.t0);
  tl.to(div, { autoAlpha: 0, duration: 0.18, ease: "none" }, sc.t1);

  if (sc.rayakan) confetti(sc.rayakan);
});

/* Pita perayaan saat kelima izin lengkap; posisinya tetap di setiap render */
function confetti(t) {
  const box = $("#confetti");
  const colors = ["#FFA726", "#FFD54F", "#66BB6A", "#42A5F5", "#EF5350"];
  for (let i = 0; i < 46; i++) {
    const r = (n) => { const v = Math.sin((i + 1) * n) * 43758.5453; return v - Math.floor(v); };
    const c = el("i");
    c.style.background = colors[i % colors.length];
    c.style.left = 60 + r(12.9) * 600 + "px";
    box.appendChild(c);
    tl.fromTo(c, { autoAlpha: 0, y: -60, rotation: r(4.1) * 360 }, { autoAlpha: 1, duration: 0.12, ease: "none" }, t + r(7.7) * 0.5);
    tl.to(c, { y: 760 + r(3.3) * 420, x: (r(9.1) - 0.5) * 180, rotation: "+=" + (260 + r(5.7) * 420), duration: 2.1 + r(2.2), ease: "power1.in" }, t + r(7.7) * 0.5);
    tl.to(c, { autoAlpha: 0, duration: 0.4 }, t + 2.3 + r(2.2) * 0.7);
  }
}

/* Judul langkah dan lima penanda izin */
const kickBox = $("#kickers");
KICKERS.forEach(([a, b, text]) => {
  const k = el("div", "kicker", text);
  kickBox.appendChild(k);
  tl.fromTo(k, { autoAlpha: 0, y: 10, scale: 0.92 }, { autoAlpha: 1, y: 0, scale: 1, duration: 0.34, ease: "back.out(1.25)" }, a);
  tl.to(k, { autoAlpha: 0, duration: 0.18, ease: "power1.in" }, b - 0.05);
});
const track = $("#penanda");
SELESAI.forEach((t, i) => {
  const s = el("div", "titik", `<span>${i + 1}</span><b>\u2713</b>`);
  track.appendChild(s);
  tl.fromTo(s.querySelector("b"), { autoAlpha: 0, scale: 0.3 }, { autoAlpha: 1, scale: 1, duration: 0.4, ease: "back.out(2.2)" }, t);
  tl.fromTo(s, { scale: 1 }, { scale: 1.28, duration: 0.16, yoyo: true, repeat: 1, ease: "power2.out" }, t);
});
tl.fromTo(track, { autoAlpha: 0, y: -16 }, { autoAlpha: 1, y: 0, duration: 0.4 }, 11.2);
tl.to(track, { autoAlpha: 0, duration: 0.3 }, 122.65);

/* Kartu nama menu */
const infoBox = $("#info");
INFO.forEach((f) => {
  const w = el("div", "info", `<div class="tirai"></div><div class="kartu"><div class="ij">${f.judul}</div><div class="ik">${f.kecil}</div><div class="im"></div></div>`);
  infoBox.appendChild(w);
  const list = w.querySelector(".im");
  f.menu.forEach(([t, name]) => {
    const m = el("div", "menu", `<span>${name}</span><em>\u203A</em>`);
    list.appendChild(m);
    tl.fromTo(m, { autoAlpha: 0, x: -36 }, { autoAlpha: 1, x: 0, duration: 0.42, ease: "back.out(1.4)" }, t);
  });
  if (f.larang) {
    const m = el("div", "menu larang", '<img src="assets/images/logo_icon.png" alt=""><span>TrueHabit</span><em>\u2715</em>');
    list.appendChild(m);
    tl.fromTo(m, { autoAlpha: 0, x: -36 }, { autoAlpha: 1, x: 0, duration: 0.42, ease: "back.out(1.4)" }, f.larang);
    tl.fromTo(m.querySelector("em"), { scale: 0 }, { scale: 1, duration: 0.4, ease: "back.out(2.4)" }, f.larang + 0.45);
  }
  tl.fromTo(w, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.25, ease: "none" }, f.t0);
  tl.fromTo(w.querySelector(".kartu"), { y: 46, scale: 0.92 }, { y: 0, scale: 1, duration: 0.5, ease: "back.out(1.4)" }, f.t0);
  tl.to(w, { autoAlpha: 0, duration: 0.22, ease: "power1.in" }, f.t1);
});

/* Teks narasi */
const capBox = $("#captions");
CAPTIONS.forEach(([a, b, html], i) => {
  const c = el("div", "caption", html);
  capBox.appendChild(c);
  tl.fromTo(c, { autoAlpha: 0, y: 12 }, { autoAlpha: 1, y: 0, duration: 0.24, ease: "power4.out" }, a);
  const until = i < CAPTIONS.length - 1 ? Math.min(b, CAPTIONS[i + 1][0] - 0.08) : 0;
  if (until) tl.to(c, { autoAlpha: 0, duration: 0.12, ease: "power1.in" }, until - 0.04);
});

/* ------------------------------------------------------------ KAMERA */
gsap.set("#stage", { x: 0, y: 0, scale: 1, transformOrigin: "0 0", autoAlpha: 0 });
let cur = { x: 0, y: 0, scale: 1 };
let dekat = false;
gsap.set(".tepi", { autoAlpha: 0 });
CAMERA.forEach(([t, d, ix, iy, s]) => {
  const next = s === 1 ? { x: 0, y: 0, scale: 1 }
    : { x: VX - (SX + ix * K) * s, y: VY - (SY + iy * K) * s, scale: s };
  tl.fromTo("#stage", { ...cur }, { ...next, duration: d, ease: "power3.inOut", immediateRender: false }, t);
  if ((s > 1) !== dekat) { dekat = s > 1; tl.to(".tepi", { autoAlpha: dekat ? 1 : 0, duration: d * 0.8, ease: "power1.inOut" }, t + (dekat ? 0 : d * 0.2)); }
  cur = next;
});
tl.fromTo("#stage", { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.4, ease: "power2.out" }, 4.45);
tl.to("#stage", { autoAlpha: 0, duration: 0.35, ease: "power2.in" }, 123.75);

/* ------------------------------------------------------------ PEMBUKA & PENUTUP */
tl.fromTo("#intro .i-glow", { autoAlpha: 0, scale: 0.7 }, { autoAlpha: 1, scale: 1, duration: 0.9, ease: "power2.out" }, 0.05);
tl.fromTo("#intro .i-logo", { autoAlpha: 0, scale: 0.4, rotation: -10 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.7, ease: "back.out(1.6)" }, 0.1);
tl.fromTo("#intro .i-title", { autoAlpha: 0, y: 26 }, { autoAlpha: 1, y: 0, duration: 0.5 }, 0.55);
tl.fromTo("#intro .i-pill", { autoAlpha: 0, y: 16, scale: 0.9 }, { autoAlpha: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.4)" }, 1.1);
tl.to("#intro", { autoAlpha: 0, duration: 0.4, ease: "power2.in" }, 4.35);

$("#outro .o-maskot").appendChild($("#maskot3"));
tl.fromTo("#outro", { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.4, ease: "power2.out" }, 123.8);
tl.fromTo("#outro .o-maskot", { scale: 0.5, rotation: -8 }, { scale: 1, rotation: 0, duration: 0.7, ease: "back.out(1.6)" }, 123.85);
tl.fromTo("#outro .o-big", { autoAlpha: 0, y: 24 }, { autoAlpha: 1, y: 0, duration: 0.5 }, 124.05);
tl.fromTo("#outro .o-mid", { autoAlpha: 0, y: 18 }, { autoAlpha: 1, y: 0, duration: 0.5 }, 124.25);
tl.fromTo("#outro .o-tag", { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.5 }, 124.6);

tl.fromTo(".progress-fill", { scaleX: 0 }, { scaleX: 1, duration: DURATION - 0.1, ease: "none" }, 0.05);
tl.set({}, {}, DURATION);

window.__timelines = window.__timelines || {};
window.__timelines["main"] = tl;
tl.seek(0, true);
