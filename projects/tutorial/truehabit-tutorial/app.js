import { createMotion } from "./kit/dom/motion.js";
import { createPhone3D } from "./kit/dom/phone3d.js";
import { createDunia } from "./kit/dom/dunia.js";
import { createLayar } from "./kit/dom/layar.js";
import { createAdegan } from "./kit/dom/adegan.js";
import { KOTAK } from "./kotak.js";

/* TrueHabit — Tutorial fitur 97,5 detik (HyperFrames + GSAP, 720x1280 -> 1080x1920 @60fps).
   Semua layar direkam dari kode TrueHabit v2.0.10. Letak sorotan diukur dari tombol aslinya (kotak.js),
   jadi cincinnya selalu di luar tulisan. Waktunya mengikuti narasi di voiceover.mp3. */
const DURATION = 97.5;
const gsap = window.gsap;
const tl = gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });
const $ = (s) => document.querySelector(s);
const world = $("#world");

try {
  await Promise.all(["700 48px Fredoka", "800 24px Nunito", "400 20px Roboto", "500 20px Roboto", "700 20px Roboto"].map((f) => document.fonts.load(f)));
  await document.fonts.ready;
} catch (_e) {}

const { E, rnd, IC, tile, pop, beat, H, confetti, captionsNyala } = createMotion({ tl, world });
const { ponsel, status, isi, sapu, tekan, sorot } = createPhone3D({ tl, E });
const { jalan, mobil } = createDunia({ tl, E, rnd });
const L = createLayar({ tl, E });
const { gambar, ubin, layar, klip, muncul, hilang, pose, angkat, denyut, hias } = createAdegan({ tl, E, rnd, tile, L, isi });

/* dp aplikasi (layar 360x800) ke px layar HP (372x827) */
const PX = 372 / 360;
const dp = (x, y, w, h) => [x * PX, y * PX, w * PX, h * PX];
const kotak = (hal, nama, x = 0, y = x) => {
  const [a, b, w, h] = KOTAK[hal][nama];
  return dp(a - x, b - y, w + 2 * x, h + 2 * y);
};
const titik = (hal, nama) => {
  const [x, y, w, h] = kotak(hal, nama);
  return [x + w / 2, y + h / 2];
};
const HP_Y = 250;

/** Setumpuk halaman di satu HP. `ke(nama, t, cara)`: naik, kanan, kiri, pudar, atau langsung. */
function halaman(hp) {
  let z = 1;
  return (t, jam, cara = "langsung", putih = false) => {
    const h = E(hp.layar, "div", "penuh", null, { background: "#fff", zIndex: z++ });
    if (jam) status(h, jam, putih);
    if (t != null) {
      muncul(h, t);
      const dari = { naik: { y: 827 }, kanan: { x: 372 }, kiri: { x: -372 } }[cara];
      if (dari) tl.fromTo(h, dari, { x: 0, y: 0, duration: 0.4, ease: "power3.out" }, t);
      if (cara === "pudar") tl.fromTo(h, { opacity: 0 }, { opacity: 1, duration: 0.18, ease: "none" }, t);
    }
    const lembar = (nama, a) => {
      const i = E(h, "img", "isi");
      i.src = "assets/images/app/" + nama + ".webp";
      if (a != null) muncul(i, a);
      return i;
    };
    return { h, lembar, klip: (id) => klip(id, h) };
  };
}
/** HP berputar; layar diganti saat sisinya menghadap penonton. Panggil sebagai isi daftar pose. */
const balik = (t, arah = 1, akhir = 5) => [
  [t - 0.22, 0.22, { rotationY: 90 * arah, scale: 0.95 }, "power2.in"],
  [t, 0.001, { rotationY: -90 * arah }, "none"],
  [t + 0.001, 0.46, { rotationY: akhir * arah, scale: 1 }, "power3.out"],
];
const judul = (b, html, t0, t1, o = {}) => {
  const h = H(b, html, o.top ?? 112, { size: o.size || 48, light: o.light });
  h.style.zIndex = 8;
  pop(h, t0, t1, { y: 22, d: 0.42 });
  return h;
};

hias(DURATION, [[8.4, -1], [12.4, 1], [14.2, 1], [16.75, -1], [26.9, 1], [45.5, -1], [65.0, 1], [73.95, -1], [81.75, 1], [83.45, -1], [90.0, 1]], 14);

/* ============================================================ PENANDA EMPAT LANGKAH */
{
  const baris = E(world, "div", "langkah", null, { zIndex: 20 });
  const garis = E(baris, "div", "langkah-garis", "<i></i>");
  tl.fromTo(baris, { autoAlpha: 0, y: -70 }, { autoAlpha: 1, y: 0, duration: 0.5, ease: "back.out(1.4)" }, 8.5);
  gsap.set(garis.firstChild, { scaleX: 0 });
  const mulai = [8.6, 16.8, 34.75, 65.15];
  const selesai = [16.6, 26.9, 56.9, 82.8];
  ["Izin", "Tugas", "Blokir", "Timer"].forEach((n, i) => {
    const e = E(baris, "div", "langkah-satu", `<div class="bulat"><b>${i + 1}</b><i>${IC.check}</i></div><span>${n}</span>`);
    const [b, s] = e.children;
    gsap.set(b.lastChild, { autoAlpha: 0, scale: 0.2 });
    tl.to(b, { backgroundColor: "#ff9800", color: "#ffffff", scale: 1.16, duration: 0.3, ease: "back.out(2)" }, mulai[i]);
    tl.to(s, { color: "#1c1b22", duration: 0.2, ease: "none" }, mulai[i]);
    tl.to(b, { backgroundColor: "#43a047", scale: 1, duration: 0.3 }, selesai[i]);
    tl.to(b.firstChild, { autoAlpha: 0, duration: 0.1, ease: "none" }, selesai[i]);
    tl.to(b.lastChild, { autoAlpha: 1, scale: 1, duration: 0.34, ease: "back.out(2.6)" }, selesai[i]);
    if (i < 3) tl.to(garis.firstChild, { scaleX: (i + 1) / 3, duration: 0.6, ease: "power2.inOut" }, selesai[i]);
  });
  tl.to(baris, { autoAlpha: 0, y: -70, duration: 0.35, ease: "power2.in" }, 83.3);
}

/* ============================================================ 01 SELAMAT DATANG (0 - 8.5) */
const b1 = beat(0, 8.55, true);
{
  const dunia = E(b1, "div", "penuh");
  const D = jalan(dunia, 690);
  D.gerak(0, 1.0, 1300, "power2.out");
  D.gerak(7.9, 8.6, 1300, "power2.in");
  D.ngebut(0.02, 0.9);
  const M = mobil(b1, 372, 1010, 690);
  tl.fromTo(M.m, { x: 560, y: -144 }, { x: 0, y: 0, duration: 0.85, ease: "power2.out" }, 0.02);
  M.roda(0.02, 0.98, 4, "power2.out");
  M.guncang(0.02, 0.74, 6);
  M.rem(0.82);
  M.kedip(0.96);
  M.lambai(0.92, 2);
  tl.to(M.m, { scale: 0.66, x: -6, y: 92, duration: 0.7, ease: "power3.inOut" }, 2.02);
  tl.to(D.awan, { autoAlpha: 0, duration: 0.4, ease: "none" }, 2.05);
  M.lambai(6.75, 3);
  M.roda(7.95, 8.55, 4, "power2.in");
  tl.to(M.m, { x: -760, y: 285, duration: 0.6, ease: "power2.in" }, 7.95);

  const sapa = E(b1, "div", "sapa", "Selamat datang di", { top: "104px" });
  const wm = E(b1, "div", "wordmark", "True<span>Habit</span>", { top: "160px", fontSize: "112px" });
  pop(sapa, 0.12, 2.1, { y: 20, d: 0.4 });
  tl.fromTo(wm, { autoAlpha: 0, y: 44, scale: 0.7 }, { autoAlpha: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.7)" }, 0.26);
  tl.to(wm, { y: -104, scale: 0.62, duration: 0.6, ease: "power3.inOut" }, 2.02);
  const h = H(b1, "Kunci distraksi dalam <em>4 langkah</em>", 160, { size: 42 });
  pop(h, 2.45, null, { y: 20, d: 0.45 });

  // Empat langkah sebagai peta video
  [["gembok-buka", "Aktifkan izin"], ["tambah", "Buat tugas"], ["gembok", "Pasang blokir"], ["main", "Mulai timer"]].forEach(([ic, teks], i) => {
    const k = E(b1, "div", "peta", `<div class="nomor"><b>${i + 1}</b><i>${IC.check}</i></div><span>${teks}</span><div class="ik">${ikon(ic)}</div>`, { top: 242 + i * 111 + "px" });
    tl.fromTo(k, { x: 720, rotation: 5 }, { x: 0, rotation: 0, duration: 0.55, ease: "back.out(1.25)" }, 2.75 + i * 0.42);
    const n = k.firstChild;
    gsap.set(n.lastChild, { autoAlpha: 0, scale: 0.2 });
    const t = 6.62 + i * 0.28;
    tl.to(n, { backgroundColor: "#43a047", duration: 0.2, ease: "none" }, t);
    tl.to(n.firstChild, { autoAlpha: 0, duration: 0.1, ease: "none" }, t);
    tl.to(n.lastChild, { autoAlpha: 1, scale: 1, duration: 0.32, ease: "back.out(2.6)" }, t);
    tl.to(k, { scale: 1.035, duration: 0.12, yoyo: true, repeat: 1, ease: "power1.inOut" }, t);
    tl.to(k, { x: -760, duration: 0.42, ease: "power2.in" }, 7.95 + i * 0.05);
  });
  // "kunci distraksi": godaan datang, terkunci, lalu jatuh
  [["video", 760, 296, 88, -132, 1], ["social", -120, 474, 86, 122, -1], ["stream", 760, 590, 84, -130, 1]].forEach(([k, x, y, u, dx, arah], i) => {
    const t = 5.05 + i * 0.26;
    const g = ubin(b1, k, x, y, u);
    tl.fromTo(g, { x: 0, rotation: arah * 36 }, { x: dx, rotation: 0, duration: 0.42, ease: "power2.in" }, t - 0.42);
    tl.fromTo(g.querySelector(".lockring"), { autoAlpha: 0, scale: 1.5 }, { autoAlpha: 1, scale: 1, duration: 0.16 }, t);
    tl.fromTo(g.querySelector(".lockbadge"), { autoAlpha: 0, scale: 0.2 }, { autoAlpha: 1, scale: 1.1, duration: 0.24, ease: "back.out(2.4)" }, t + 0.02);
    tl.to(g, { y: 1360 - y, rotation: arah * 120, duration: 0.8, ease: "back.in(1.4)" }, t + 0.42);
  });
  tl.to([wm, h], { y: "-=170", autoAlpha: 0, duration: 0.35, ease: "power2.in" }, 7.95);
  tl.to(dunia, { autoAlpha: 0, duration: 0.3, ease: "none" }, 8.22);
}
function ikon(n) {
  const jalur = {
    "gembok-buka": "M18 8h-1V6A5 5 0 0 0 7.500 4L9.200 5A3 3 0 0 1 15 6v2H6a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V10a2 2 0 0 0-2-2zm-6 9a2 2 0 1 1 0-4 2 2 0 0 1 0 4z",
    tambah: "M13 5v6h6v2h-6v6h-2v-6H5v-2h6V5z",
  }[n];
  return jalur ? `<svg viewBox="0 0 24 24"><path d="${jalur}" fill="#fff"/></svg>` : L.svg(n);
}

/* ============================================================ 02 LANGKAH 1: IZIN (8.46 - 16.73) */
const b2 = beat(8.4, 16.8);
{
  judul(b2, 'Pastikan semua<br><em class="green">izin sudah aktif</em>', 8.75, 12.3);
  judul(b2, 'Buka lewat<br><em>Pengaturan</em>', 12.5, 14.15);
  judul(b2, 'atau ketuk<br><em class="red">ikon merah</em>', 14.3, 16.6);
  const hp = ponsel(b2, 162, HP_Y);
  const hal = halaman(hp);
  const a = hal(null, "09.41");
  a.lembar("izin0");
  a.klip("v-izin");
  a.lembar("izin1", 12.2);
  const b = hal(12.55, "09.41", "langsung", true);
  b.lembar("pengaturan");
  const c = hal(14.4, "09.41");
  c.lembar("awas");
  pose(hp, { x: 800, y: 40, rotationY: -40, scale: 0.94 }, [
    [8.42, 0.7, { x: 0, y: 0, rotationY: -8, scale: 1 }, "power3.out"],
    [9.15, 3.1, { rotationY: 4 }, "sine.inOut"],
    ...balik(12.55),
    [13.05, 1.1, { rotationY: 1 }, "sine.inOut"],
    ...balik(14.4),
    [14.9, 0.5, { rotationY: 0, scale: 1.12, y: 52 }, "power3.inOut"],
    [16.35, 0.42, { x: -820, rotationY: 50, scale: 0.95 }, "power2.in"],
  ]);
  sapu(hp, 8.7);
  denyut(b2, 162, HP_Y, 396, 851, 11.55, { warna: "#66bb6a", dari: 1.012, ke: 1.07, d: 0.6 });
  const baris = dp(10, 138, 340, 66);
  sorot(hp, [[13.0, baris, 14]], 14.15);
  tekan(hp.depan, baris[0] + 150, baris[1] + 36, 13.72);
  const [ix, iy] = titik("awas", "ikon");
  sorot(hp, [[14.95, [ix - 19, iy - 19, 38, 38], 19]], 16.4, { warna: "#ff5252" });
  tekan(hp.depan, ix, iy + 2, 15.85, { warna: "#ff5252", dari: [60, 170] });
}

/* ============================================================ 03 LANGKAH 2: BUAT TUGAS (16.73 - 26.98) */
const b3 = beat(16.7, 27.0);
{
  judul(b3, 'Ketuk<br><em>Tugas Baru</em>', 16.98, 19.05);
  const isian = judul(b3, 'Isi <u>nama</u>, <u>jam</u>,<br>dan <u>hari</u>', 19.2, 21.95);
  [19.25, 20.38, 21.05].forEach((t, i) => {
    const u = isian.querySelectorAll("u")[i];
    tl.fromTo(u, { color: "#b9ab9e" }, { color: "#f57c00", duration: 0.12, ease: "none" }, t);
  });
  judul(b3, 'Pilih <em>Normal</em> atau<br><em class="teal">Pomodoro</em>', 22.1, 26.75);
  const hp = ponsel(b3, 162, HP_Y);
  const hal = halaman(hp);
  hal(null, "09.41").lembar("beranda");
  const f = hal(18.5, "09.41", "naik");
  f.lembar("form0");
  f.klip("v-ketik");
  f.lembar("form1", 20.38);
  // Menggulir formulir: isinya sama persis di kedua gambar, hanya bergeser 263 dp.
  const g = hal(20.38, null);
  g.h.style.background = "transparent";
  const atas = 88 * PX, geser = 263 * PX;
  const bingkai = E(g.h, "div", null, null, { position: "absolute", left: 0, top: atas + "px", width: "372px", height: (716 - 88) * PX + "px", overflow: "hidden", background: "#fafafa" });
  [["form1", 0, -geser], ["form2", geser, 0]].forEach(([n, a, b]) => {
    const i = E(bingkai, "img", null, null, { position: "absolute", left: 0, top: -atas + "px", width: "372px", height: "827px" });
    i.src = "assets/images/app/" + n + ".webp";
    if (a) i.style.clipPath = `inset(${atas}px 0 0 0)`;
    tl.fromTo(i, { y: a }, { y: b, duration: 0.3, ease: "power2.inOut" }, 20.38);
  });
  const j = hal(20.7, "09.41");
  j.lembar("form2");
  j.klip("v-jam");
  j.lembar("form3", 21.34);
  j.klip("v-mode");
  j.lembar("form4", 24.76);
  pose(hp, { x: 800, rotationY: -40, scale: 0.94 }, [
    [16.72, 0.66, { x: 0, rotationY: -7, scale: 1 }, "power3.out"],
    [17.4, 1.05, { rotationY: 3 }, "sine.inOut"],
    [18.5, 0.6, { rotationY: 0 }, "power2.out"],
    [19.1, 0.5, { scale: 1.08, y: 20 }, "power3.inOut"],
    [21.9, 0.6, { scale: 1.1, y: 26 }, "power3.inOut"],
    [24.5, 0.6, { scale: 1, y: -14, rotationY: -5 }, "power3.inOut"],
    [26.55, 0.42, { x: -820, rotationY: 50 }, "power2.in"],
  ]);
  const tombol = dp(173, 726, 170, 58);
  sorot(hp, [[17.3, tombol, 27]], 18.5);
  tekan(hp.depan, tombol[0] + tombol[2] / 2, tombol[1] + tombol[3] / 2, 18.3, { dari: [70, 120] });
  sorot(hp, [[19.12, dp(24, 244, 312, 56), 16]], 20.36);
  sorot(hp, [
    [20.72, kotak("form2", "jam"), 16],
    [21.05, dp(25, 400, 312, 43), 21],
    [22.05, dp(24, 493, 312, 64), 18],
    [23.35, dp(24, 568, 312, 83), 16],
  ], 24.55);
  const pm = titik("form2", "pomo");
  tekan(hp.depan, pm[0], pm[1], 23.32);

  // 25 menit fokus, 5 menit istirahat
  const s = E(b3, "div", "siklus", '<div class="f"><i></i><b>25</b><span>menit fokus</span></div><div class="r"><i></i><b>5</b><span>menit istirahat</span></div>', { top: "918px" });
  pop(s, 24.5, 26.6, { y: 90, s: 0.8, d: 0.5 });
  const [fi, ri] = s.querySelectorAll("i");
  tl.fromTo(fi, { scaleX: 0 }, { scaleX: 1, duration: 0.95, ease: "power1.inOut" }, 24.75);
  tl.fromTo(ri, { scaleX: 0 }, { scaleX: 1, duration: 0.5, ease: "power1.inOut" }, 25.78);
}

/* ============================================================ 04-06 HABITMU, BLOKIR, PILIH TARGET (26.98 - 50.71): satu HP */
const b4 = beat(26.9, 50.8);
{
  judul(b4, 'Pantau<br><em>progres harian</em>', 27.3, 30.2);
  judul(b4, 'Mulai lagi tiap<br><em>tengah malam</em>', 30.35, 32.4);
  judul(b4, 'Lengkap dengan<br><em>daftar tugasmu</em>', 32.52, 34.65);
  judul(b4, 'Ketuk<br><em>BLOKIR</em>', 34.95, 36.95);
  judul(b4, '<em class="red">Blokir Langsung:</em><br>sampai tugas selesai', 37.1, 41.05);
  judul(b4, '<em class="teal">Batas Pemakaian:</em><br>ada jatah waktunya', 41.2, 45.45);
  judul(b4, 'Centang aplikasi<br><em class="red">pengganggu</em>', 45.8, 47.5);
  judul(b4, 'Pilih tugas<br><em>pembuka kuncinya</em>', 47.62, 50.5);
  const hp = ponsel(b4, 162, HP_Y);
  const hal = halaman(hp);
  const hr = hal(null, "18.49");
  hr.lembar("centang-awal");
  hr.klip("v-habitmu");
  hr.lembar("centang-penuh", 30.24);
  const esok = hal(31.46, "00.00");
  esok.lembar("centang-awal");
  streakTetap(esok.h, 246, 142);
  hitungMundur(esok.h, 131.4, 187.5, [["23:59:59", null, null]]);
  tl.fromTo(esok.h, { clipPath: "inset(0% 0% 100% 0%)" }, { clipPath: "inset(0% 0% 0% 0%)", duration: 0.42, ease: "power1.inOut" }, 31.46);
  const sinar = E(hp.layar, "div", "sinar-reset", null, { zIndex: 14 });
  gsap.set(sinar, { autoAlpha: 0 });
  tl.fromTo(sinar, { autoAlpha: 1, y: -60 }, { y: 827, duration: 0.42, ease: "power1.inOut", immediateRender: false }, 31.46);
  hilang(sinar, 31.88, 0.08);
  const siang = hal(34.74, "19.17");
  siang.lembar("beranda");
  streakTetap(siang.h, 246, 142);
  const m = hal(36.62, "19.17", "pudar", true);
  m.lembar("mode0");
  m.klip("v-mode-batas");
  m.lembar("mode1", 43.0);
  const a = hal(45.5, "19.18", "kanan", true);
  a.lembar("atur0");
  a.klip("v-pilih-app");
  a.lembar("atur1", 47.5);
  a.klip("v-ke-tugas");
  a.lembar("atur2", 48.42);
  a.klip("v-pilih-tugas");
  a.lembar("atur3", 50.08);
  pose(hp, { x: 800, rotationY: -40, scale: 0.94 }, [
    [26.95, 0.7, { x: 0, rotationY: -9, scale: 1 }, "power3.out"],
    [27.7, 4.6, { rotationY: 8 }, "sine.inOut"],
    [32.35, 2.3, { rotationY: -7 }, "sine.inOut"],
    [34.8, 0.6, { rotationY: 0, scale: 1.1, y: 48 }, "power3.inOut"],
    [36.62, 0.6, { scale: 1.12, y: 36 }, "power3.inOut"],
    [40.9, 4.2, { scale: 1.14, y: 44 }, "sine.inOut"],
    [45.4, 0.6, { scale: 1.02, y: 0 }, "power3.inOut"],
    [46.0, 2.0, { rotationY: -4 }, "sine.inOut"],
    [48.0, 2.2, { rotationY: 4 }, "sine.inOut"],
    [50.35, 0.4, { y: -1250, rotationX: 18 }, "power2.in"],
  ]);
  sapu(hp, 27.2);

  // Kartu status terangkat; hitung mundurnya ditandai tanpa menyentuh hurufnya
  const st = angkat(hp, dp(20, 126, 320, 95), 28.1, 32.42, { z: 130, s: 1.13, dy: -6, r: 23 });
  gambar(st, "app/status-awal.webp");
  klip("v-status", st, "");
  muncul(gambar(st, "app/status-penuh.webp"), 30.24);
  const st2 = E(st, "div", "penuh");
  gambar(st2, "app/status-awal.webp", null, { position: "absolute", left: 0, top: 0, width: "100%", height: "100%" });
  streakTetap(st2, 226, 16);
  muncul(st2, 31.5, 0.12);
  // 05:10:51 berjalan cepat sampai 00:00:00, lalu hari baru
  hitungMundur(st, 111.4, 61.5, [["04:36:20", 30.55, 30.64], ["03:58:04", 30.64, 30.73], ["03:12:39", 30.73, 30.82], ["02:25:11", 30.82, 30.91], ["01:40:26", 30.91, 31.0], ["00:52:48", 31.0, 31.09], ["00:17:05", 31.09, 31.18], ["00:03:30", 31.18, 31.27], ["00:00:00", 31.27, 31.5], ["23:59:59", 31.5, null]]);
  const lk = E(st, "div", "lingkar", null, { left: 90 * PX + "px", top: 56.5 * PX + "px", width: 126 * PX + "px", height: 28 * PX + "px" });
  tl.fromTo(lk, { autoAlpha: 0, scale: 1.3 }, { autoAlpha: 1, scale: 1, duration: 0.35, ease: "back.out(1.8)" }, 30.45);
  tl.to(lk, { scale: 1.05, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }, 30.85);
  hilang(lk, 32.1, 0.15);
  const mlm = E(b4, "div", "malam", '<svg viewBox="0 0 24 24"><path d="M12.300 2a9 9 0 1 0 9.700 11.700A7.500 7.500 0 0 1 12.300 2z" fill="#ffd27a"/></svg><b>00.00</b>', { left: "418px", top: "470px" });
  pop(mlm, 31.24, 32.4, { y: 30, s: 0.5, d: 0.42 });
  // Empat kartu tugas terangkat bergiliran
  ["baca", "kamar", "konten", "lari"].forEach((n, i) => {
    const k = angkat(hp, dp(20, 276.7 + i * 85, 320, 68.7), 32.55 + i * 0.17, 34.72 - i * 0.04, { z: 80 + i * 16, s: 1.09, dy: -4, r: 17 });
    gambar(k, "app/kartu-" + n + ".webp");
  });

  const blokir = dp(249, 57, 93, 32);
  sorot(hp, [[35.4, blokir, 16]], 36.55);
  tekan(hp.depan, blokir[0] + blokir[2] / 2, blokir[1] + blokir[3] / 2, 36.38, { dari: [70, 160] });
  const pa = dp(42, 364, 276, 68), pb = dp(42, 443, 276, 68);
  sorot(hp, [[37.25, pa, 14]], 41.15, { warna: "#ff5252" });
  tekan(hp.depan, pa[0] + 190, pa[1] + 40, 38.6, { warna: "#ff5252" });
  const jejer = E(b4, "div", "jejer", null, { top: "884px" });
  pop(jejer, 39.1, 41.0, { y: 90, s: 0.8, d: 0.5 });
  [["obrol", "#7c83ff,#4f46e5"], ["main", "#ff5f7e,#d61f55"], ["film", "#38bdf8,#2563eb"]].forEach(([ic, w], i) => {
    const e = E(jejer, "div", "kotak", L.svg(ic) + '<div class="tutup">' + L.svg("gembok") + "</div>", { background: `linear-gradient(140deg,${w})` });
    const g = e.lastChild;
    const t = 39.62 + i * 0.3;
    tl.fromTo(g, { autoAlpha: 0, scale: 1.9 }, { autoAlpha: 1, scale: 1, duration: 0.24, ease: "power3.in" }, t - 0.24);
    tl.fromTo(e, { x: 0 }, { x: 4, duration: 0.045, yoyo: true, repeat: 3, ease: "sine.inOut" }, t);
  });
  sorot(hp, [[41.3, pb, 14]], 42.45, { warna: "#26a69a" });
  tekan(hp.depan, pb[0] + 190, pb[1] + 40, 42.3, { warna: "#26a69a" });
  sorot(hp, [[42.7, dp(42, 393, 276, 57), 14]], 43.44, { warna: "#26a69a" });
  const lj = titik("mode1", "lanjut");
  tekan(hp.depan, lj[0], lj[1], 43.58, { tahan: 0.12 });
  // Jatah menit terpakai sampai habis, lalu terkunci: kartu asli halaman App Blocker
  const jatah = E(b4, "div", "jatah", null, { top: "884px" });
  pop(jatah, 43.68, 45.5, { y: 90, s: 0.8, d: 0.42 });
  gambar(jatah, "app/batas-awal.webp");
  klip("v-jatah", jatah, "");
  muncul(gambar(jatah, "app/batas-habis.webp"), 45.0);
  tl.fromTo(jatah, { rotation: 0 }, { rotation: 1.2, duration: 0.05, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, 44.92);

  // Ikon aplikasi netral di atas tempat ikon, lalu dicentang satu per satu
  const ikonApp = [["Belanja", "#fbbf24,#ea8a0a", "belanja"], ["Film", "#38bdf8,#2563eb", "film"], ["Game Santai", "#38c172,#1f8f5a", "game"], ["Media Sosial", "#7c83ff,#4f46e5", "obrol"], ["Musik", "#a78bfa,#6d4fe0", "musik"], ["Video Pendek", "#ff5f7e,#d61f55", "main"]];
  const rak = E(a.h, "div", "penuh", null, { zIndex: 15, background: "transparent" });
  ikonApp.forEach(([n, w, ic]) => {
    const y = KOTAK.atur0[n][1] + 12;
    E(rak, "div", "ikon-baris", ic === "belanja" || ic === "game" ? ikonLain(ic) : L.svg(ic), { position: "absolute", left: 27.6 * PX + "px", top: (y - 20) * PX + "px", width: 40 * PX + "px", height: 40 * PX + "px", background: `linear-gradient(140deg,${w})` });
  });
  hilang(rak, 47.74, 0.2);
  const kotakCentang = (hal2, n) => [304 * PX, (KOTAK[hal2][n][1] + 12) * PX];
  const [c1, c2, c3] = ["Film", "Media Sosial", "Video Pendek"].map((n) => kotakCentang("atur0", n));
  tekan(hp.depan, ...c1, 46.08, { warna: "#ef5350", lanjut: [[...c2, 46.52], [...c3, 46.95]] });
  const [d1, d2] = ["Merapikan Kamar", "Lari Pagi 10 Putaran"].map((n) => kotakCentang("atur2", n));
  tekan(hp.depan, ...titik("atur0", "LANJUT"), 47.72, { dari: [60, 120], lanjut: [[...d1, 48.63], [...d2, 49.1]] });
  sorot(hp, [[49.55, dp(12, 274, 336, 72), 16], [49.98, dp(12, 430, 336, 72), 16]], 50.4);
}
/** Streak tidak ikut kembali ke nol saat hari berganti. (x, y) dalam dp. */
function streakTetap(parent, x, y) {
  gambar(parent, "app/streak-1.webp", null, { position: "absolute", left: x * PX + "px", top: y * PX + "px", width: 86 * PX + "px", height: 63 * PX + "px" });
}
/** Tulisan "Reset: ..." dengan huruf yang sama seperti di aplikasi. daftar = [[teks, dari, sampai], ...] */
function hitungMundur(parent, x, y, daftar) {
  for (const [teks, a, b] of daftar) {
    const e = E(parent, "div", "reset", "Reset: " + teks, { left: x * PX + "px", top: y * PX + "px" });
    if (a != null) muncul(e, a);
    if (b != null) hilang(e, b);
  }
}
function ikonLain(n) {
  const d = {
    belanja: "M7 18a2 2 0 1 0 0 4 2 2 0 0 0 0-4zm10 0a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM1 2v2h2l3.600 7.600-1.350 2.450C4.520 15.370 5.480 17 7 17h12v-2H7.420l1.100-2h7.450c.750 0 1.410-.410 1.750-1.030l3.580-6.490A1 1 0 0 0 20.420 4H5.210l-.940-2z",
    game: "M21 6H3a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h18a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2zM11 13H8v3H6v-3H3v-2h3V8h2v3h3zm4.500 2a1.500 1.500 0 1 1 0-3 1.500 1.500 0 0 1 0 3zm4-3a1.500 1.500 0 1 1 0-3 1.500 1.500 0 0 1 0 3z",
  }[n];
  return `<svg viewBox="0 0 24 24"><path d="${d}" fill="#fff"/></svg>`;
}

/* ============================================================ 07 LAYAR PENGINGAT (50.71 - 56.94), gelap */
tl.fromTo("#bgdark1", { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.18, ease: "none" }, 50.68);
tl.to("#bgdark1", { autoAlpha: 0, duration: 0.05, ease: "none" }, 58.62);
const b7 = beat(50.7, 57.05);
{
  judul(b7, 'Kalau tergoda<br><em>membukanya…</em>', 50.95, 52.4, { light: true });
  judul(b7, '<em>Layar pengingat</em><br>langsung muncul', 52.55, 54.5, { light: true });
  judul(b7, 'Pilih <em>karakter video</em><br>kesukaanmu', 54.6, 56.75, { light: true });
  const hp = ponsel(b7, 162, HP_Y, { gelap: true });
  const U = L.utama(hp.layar, "19.20");
  status(hp.layar, "19.20", true);
  const vp = U.ikon["Video Pendek"];
  tl.fromTo(vp, { scale: 1 }, { scale: 1.13, duration: 0.18, yoyo: true, repeat: 3, ease: "sine.inOut" }, 51.3);
  tekan(hp.depan, 143, 549, 52.08, { dari: [90, 170] });
  const F = E(hp.layar, "div", "penuh");
  L.feed(F, 52.18, 52.9);
  gsap.set(F, { transformOrigin: "143px 549px" });
  tl.fromTo(F, { autoAlpha: 0, scale: 0.16 }, { autoAlpha: 1, scale: 1, duration: 0.22, ease: "power2.out" }, 52.18);
  const O = L.pengingat(hp.layar);
  L.pengingatMasuk(O, 52.56);
  klip("v-ingat-6", E(O.video, "div"), "");
  const v5 = E(O.video, "div");
  klip("v-ingat-5", v5, "");
  muncul(v5, 55.98);
  denyut(b7, 162, HP_Y, 396, 851, 52.6, { warna: "#ff7043", dari: 1.012, ke: 1.07, d: 0.6 });
  pose(hp, { y: 1080, rotationX: 20, rotationY: -6, scale: 1 }, [
    [50.78, 0.62, { y: 0, rotationX: 0, rotationY: 5 }, "power3.out"],
    [51.45, 1.05, { rotationY: 0, scale: 1.03 }, "sine.inOut"],
    [52.56, 0.1, { scale: 0.97 }, "power2.out"],
    [52.66, 0.5, { scale: 1.08, y: 16 }, "back.out(2)"],
    [53.2, 1.2, { rotationY: -4 }, "sine.inOut"],
    [54.5, 0.6, { y: -118, scale: 0.74, rotationY: 10, rotationX: 3 }, "power3.inOut"],
    [55.15, 0.8, { rotationY: -6 }, "sine.inOut"],
    [56.0, 0.4, { scale: 0.81, y: -94, rotationY: 0, rotationX: 0 }, "back.out(2)"],
    [56.66, 0.36, { y: -1250, rotationX: -16 }, "power2.in"],
  ]);
  sapu(hp, 53.0, 1.1);

  const kartu = ["8", "6", "5", "7", "1"].map((n) => {
    const e = E(b7, "div", "kk", null, { left: "242px", top: "806px" });
    klip("v-pilih-" + n, E(e, "div", "bingkai"), "");
    return e;
  });
  const tempat = (o) => {
    const j = Math.abs(o);
    return { x: Math.sign(o) * (j <= 1 ? j * 214 : 214 + (j - 1) * 150), z: -Math.min(j, 3) * 190, rotationY: -Math.max(-1, Math.min(1, o)) * 38, zIndex: 10 - Math.round(j * 2) };
  };
  kartu.forEach((e, i) => {
    gsap.set(e, { transformPerspective: 1000, ...tempat(i), y: 700 });
    muncul(e, 54.52);
    tl.to(e, { y: 0, duration: 0.5, ease: "back.out(1.2)" }, 54.56 + i * 0.04);
    [[55.05, 1], [55.45, 2]].forEach(([t, c]) => {
      const { zIndex, ...p } = tempat(i - c);
      tl.to(e, { ...p, duration: 0.36, ease: "power3.inOut" }, t);
      tl.set(e, { zIndex }, t + 0.18);
    });
    if (i !== 2) tl.to(e, { x: (i - 2) * 330 + (i < 2 ? -140 : 140), autoAlpha: 0, duration: 0.38, ease: "power2.in" }, 56.62);
  });
  const terpilih = kartu[2];
  const garis = E(terpilih, "div", "pilih");
  const ok = E(terpilih, "div", "ok", IC.check);
  tl.fromTo(garis, { autoAlpha: 0, scale: 1.25 }, { autoAlpha: 1, scale: 1, duration: 0.25, ease: "back.out(2)" }, 55.95);
  tl.fromTo(ok, { autoAlpha: 0, scale: 0.2 }, { autoAlpha: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, 56.0);
  tl.to(terpilih, { scale: 0.93, duration: 0.08, yoyo: true, repeat: 1, ease: "power1.inOut" }, 55.92);
  tl.to(terpilih, { y: 420, autoAlpha: 0, duration: 0.38, ease: "power2.in" }, 56.64);
  tekan(b7, 372, 948, 55.95, { z: 0, dari: [150, 190], s: 1.25 });
}

/* ============================================================ 08 ALARM LAYAR PENUH (56.94 - 65.04) */
const b8 = beat(56.95, 65.1);
{
  judul(b8, 'Saat jam tugas<br><em>tiba…</em>', 57.15, 58.5, { light: true });
  judul(b8, '<em>Alarm layar penuh</em><br>muncul sendiri', 58.7, 61.95);
  judul(b8, 'Ketuk<br><em>Kerjakan Sekarang</em>', 62.1, 64.85);
  for (let i = 0; i < 7; i++) {
    const g = E(b8, "div", "gema", null, { left: "-40px", top: "274px", width: "800px", height: "800px" });
    gsap.set(g, { autoAlpha: 0 });
    tl.fromTo(g, { autoAlpha: 0.6, scale: 0.42 }, { autoAlpha: 0, scale: 1.08, duration: 1.1, ease: "power1.out", immediateRender: false }, 58.68 + i * 0.46);
  }
  const hp = ponsel(b8, 162, HP_Y, { gelap: true });
  const mati = E(hp.layar, "div", "mati", '<div class="jam"><div>06.59</div><div>07.00</div></div><div class="tgl">Layar mati</div>');
  const [j1, j2] = mati.querySelectorAll(".jam div");
  tl.fromTo(j1, { y: 0 }, { y: -96, duration: 0.4, ease: "power3.inOut" }, 57.95);
  tl.fromTo(j2, { y: 96 }, { y: 0, duration: 0.4, ease: "power3.inOut" }, 57.95);
  const hal = halaman(hp);
  const al = hal(58.62, "07.00");
  al.lembar("awal-alarm");
  al.klip("v-alarm");
  const tm = hal(63.62, "07.00", "naik");
  tm.lembar("timer0");
  tm.lembar("timer1", 64.62);
  tl.fromTo("#flash", { opacity: 0 }, { opacity: 0.9, duration: 0.07, ease: "none" }, 58.55);
  tl.to("#flash", { opacity: 0, duration: 0.5, ease: "power2.out" }, 58.62);
  for (const t of [58.68, 60.3]) tl.fromTo(hp.badan, { x: -4, rotation: -0.7 }, { x: 4, rotation: 0.7, duration: 0.05, yoyo: true, repeat: 17, ease: "sine.inOut", immediateRender: false }, t);
  tl.to(hp.badan, { x: 0, rotation: 0, duration: 0.08 }, 61.28);
  [[52, 1], [668, -1]].forEach(([x, s]) => {
    const g = E(b8, "div", "getar", '<svg width="90" height="300" viewBox="0 0 90 300"><path d="M74 96Q48 150 74 204"/><path d="M44 66Q4 150 44 234"/></svg>', { left: x - 45 + "px", top: "480px" });
    gsap.set(g, { scaleX: s, autoAlpha: 0 });
    for (const t of [58.7, 60.32]) {
      tl.fromTo(g, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.1, ease: "none", immediateRender: false }, t);
      tl.fromTo(g, { x: 0 }, { x: -9 * s, duration: 0.09, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }, t);
      tl.to(g, { autoAlpha: 0, duration: 0.15, ease: "none" }, t + 0.85);
    }
  });
  pose(hp, { y: 1080, rotationX: 18, rotationY: 6, scale: 1 }, [
    [57.0, 0.62, { y: 0, rotationX: 0, rotationY: -6 }, "power3.out"],
    [57.65, 0.9, { rotationY: 2 }, "sine.inOut"],
    [58.62, 0.32, { scale: 1.05, rotationY: 0 }, "back.out(2.2)"],
    [59.0, 2.9, { scale: 1.01, rotationY: -4 }, "sine.inOut"],
    [61.95, 0.5, { rotationY: 0, scale: 1.06, y: 12 }, "power2.inOut"],
    [63.62, 0.5, { scale: 1, y: 0 }, "power3.out"],
    [64.72, 0.38, { x: -820, rotationY: 50 }, "power2.in"],
  ]);
  const kerja = dp(24, 652, 312, 55);
  sorot(hp, [[62.35, kerja, 16]], 63.55);
  tekan(hp.depan, kerja[0] + kerja[2] / 2, kerja[1] + kerja[3] / 2, 63.4);
}

/* ============================================================ 09-10 LANGKAH 4: TIMER, POMODORO, HASIL (65.04 - 83.41): satu HP */
const b9 = beat(65.0, 83.5);
{
  judul(b9, 'Tugas bertimer <em class="red">bukan</em><br>dicentang manual', 65.35, 68.0, { size: 46 });
  judul(b9, 'Ketuk, lalu<br><em>mulai timernya</em>', 68.2, 70.2);
  judul(b9, 'Yang aktif <em>disorot</em><br>dan <em>naik ke atas</em>', 70.4, 73.85);
  judul(b9, '<em class="teal">Pomodoro:</em><br>ada alarm tiap sesi', 74.25, 79.4);
  judul(b9, 'Tuntas, langsung<br><em class="green">tercentang</em>', 79.6, 81.65);
  judul(b9, 'dan blokirnya<br><em class="green">terbuka</em>', 81.8, 83.2);
  const hp = ponsel(b9, 162, HP_Y);
  const hal = halaman(hp);
  hal(null, "19.30").lembar("beranda");
  const d = hal(66.86, "19.30", "pudar", true);
  d.lembar("tanya_timer");
  const t0 = hal(69.2, "19.30", "naik");
  t0.lembar("pomo0");
  t0.lembar("pomo1", 69.95);
  const r = hal(70.4, "19.30", "kiri");
  r.lembar("beranda");
  r.lembar("fokus", 71.72);
  const p2 = hal(74.0, "19.31", "naik");
  p2.lembar("pomo1");
  p2.klip("v-pomo");
  p2.lembar("akhir-pomo", 75.42);
  const is = hal(75.6, "19.55");
  is.lembar("istirahat");
  is.klip("v-istirahat");
  const h2 = hal(79.55, "22.30");
  h2.lembar("beranda-lama");
  h2.klip("v-centang");
  const ut = hal(81.92, null);
  const U = L.utama(ut.h, "22.31");
  status(ut.h, "22.31", true);
  pose(hp, { x: 800, rotationY: -40, scale: 0.94 }, [
    [65.02, 0.66, { x: 0, rotationY: -6, scale: 1 }, "power3.out"],
    [65.75, 0.7, { rotationY: 0, scale: 1.05, y: 10 }, "power2.inOut"],
    [66.86, 0.5, { scale: 1.1, y: 28 }, "power3.out"],
    [69.2, 0.5, { scale: 1, y: 0 }, "power3.inOut"],
    [70.45, 1.2, { rotationY: -5 }, "sine.inOut"],
    [71.7, 2.1, { rotationY: 4 }, "sine.inOut"],
    [74.0, 0.6, { rotationY: 0 }, "power2.inOut"],
    [75.6, 0.32, { scale: 1.05 }, "back.out(2.2)"],
    [76.0, 1.9, { scale: 1.01, rotationY: -4 }, "sine.inOut"],
    [77.95, 0.45, { rotationY: 0, scale: 1.05, y: 6 }, "power2.inOut"],
    ...balik(79.55),
    [80.1, 1.55, { rotationY: -4 }, "sine.inOut"],
    ...balik(81.92, 1, 0),
    [82.4, 0.4, { scale: 1.08, y: 34 }, "power2.out"],
    [83.12, 0.36, { x: -820, rotationY: 50 }, "power2.in"],
  ]);

  // Mengetuk kotak centang tugas bertimer: aplikasi menawarkan timernya
  const cx = 52 * PX, cy = 480.5 * PX;
  sorot(hp, [[65.95, dp(20, 446.7, 320, 68.7), 16]], 66.84, { warna: "#ff5252" });
  tekan(hp.depan, cx, cy, 66.68, { warna: "#ff5252", dari: [110, 180] });
  const mulai = kotak("tanya_timer", "mulai");
  sorot(hp, [[68.3, mulai, 16]], 69.15);
  tekan(hp.depan, mulai[0] + mulai[2] / 2, mulai[1] + mulai[3] / 2, 69.0);

  // Kartu yang aktif naik ke paling atas
  const lama = angkat(hp, dp(20, 446.7, 320, 68.7), 70.85, null, { z: 130, s: 1.12, dy: -4, r: 17 });
  gambar(lama, "app/kartu-konten.webp");
  tl.to(lama, { y: (277 - 446.7) * PX, duration: 0.55, ease: "power3.inOut" }, 71.32);
  hilang(lama, 71.86, 0.08);
  const baru = angkat(hp, dp(20, 277, 320, 99), 71.8, 73.0, { z: 130, s: 1.12, dy: 0, r: 17 });
  gambar(baru, "app/kartu-fokus.webp");
  sorot(hp, [[72.95, dp(20, 277, 320, 99), 16]], 73.85);

  // Alarm istirahat Pomodoro
  for (let i = 0; i < 5; i++) {
    const g = E(b9, "div", "gema", null, { left: "-40px", top: "274px", width: "800px", height: "800px", borderColor: "#26a69a", zIndex: -1 });
    gsap.set(g, { autoAlpha: 0 });
    tl.fromTo(g, { autoAlpha: 0.55, scale: 0.42 }, { autoAlpha: 0, scale: 1.08, duration: 1.1, ease: "power1.out", immediateRender: false }, 75.62 + i * 0.5);
  }
  const ist = dp(24, 657, 312, 55);
  sorot(hp, [[77.75, ist, 16]], 79.0, { warna: "#26a69a" });
  tekan(hp.depan, ist[0] + ist[2] / 2, ist[1] + ist[3] / 2, 78.75, { warna: "#26a69a" });
  denyut(b9, 162, HP_Y, 396, 851, 81.35, { warna: "#66bb6a", dari: 1.012, ke: 1.07, d: 0.6 });

  [["Media Sosial", 82.2, 0], ["Video Pendek", 82.42, 1], ["Film", 82.64, 2]].forEach(([n, t, i]) => {
    const ic = U.ikon[n], kunci = ic.querySelector(".kunci"), buka = ic.querySelector(".buka");
    gsap.set(kunci, { autoAlpha: 1 });
    tl.to(kunci, { autoAlpha: 0, scale: 1.7, duration: 0.3, ease: "power2.out" }, t);
    tl.fromTo(buka, { autoAlpha: 0, scale: 0.2 }, { autoAlpha: 1, scale: 1, duration: 0.32, ease: "back.out(2.6)" }, t + 0.06);
    tl.fromTo(ic, { y: 0 }, { y: -9, duration: 0.13, yoyo: true, repeat: 1, ease: "power1.out" }, t);
    denyut(ut.h, 20 + i * 86, 512, 74, 74, t, { warna: "#7be08a", ke: 1.7, d: 0.5 }).style.borderRadius = "24px";
  });
}

/* ============================================================ 11 CAMPAIGN (83.41 - 89.96) */
tl.fromTo("#bgdark2", { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.14, ease: "none" }, 87.6);
tl.to("#bgdark2", { autoAlpha: 0, duration: 0.12, ease: "none" }, 90.0);
const b11 = beat(83.4, 90.15);
{
  const sinar = E(b11, "div", "sinar-emas");
  tl.fromTo(sinar, { rotation: 0, autoAlpha: 0 }, { rotation: 10, autoAlpha: 0.7, duration: 0.9, ease: "none" }, 87.5);
  tl.to(sinar, { rotation: 32, autoAlpha: 1, duration: 1.8, ease: "none" }, 88.4);
  const pendar = E(b11, "div", "pendar", null, { left: "60px", top: "290px", width: "600px", height: "600px" });
  tl.fromTo(pendar, { autoAlpha: 0, scale: 0.7 }, { autoAlpha: 0.8, scale: 1.2, duration: 0.35 }, 88.24);
  judul(b11, 'Jaga konsistensimu<br>di <em>Campaign</em>', 83.7, 85.62, { top: 74, size: 52 });
  judul(b11, '<em>30 hari</em><br>beruntun', 85.78, 87.45, { top: 74, size: 52 });
  judul(b11, 'Buka <em>Pro Access</em><br>gratis', 87.78, 89.95, { top: 74, size: 52, light: true });
  const hp = ponsel(b11, 162, 232);
  const hal = halaman(hp);
  const c = hal(null, "20.00");
  c.lembar("campaign0");
  c.klip("v-campaign");
  c.lembar("campaign1", 85.1);
  const k = hal(85.95, "20.00");
  k.lembar("kalender-1");
  k.klip("v-kalender");
  const h = hal(87.68, "20.00", "langsung", true);
  h.h.style.background = "#0b0910";
  h.lembar("awal-hadiah");
  h.klip("v-hadiah");
  pose(hp, { x: 800, rotationY: -40, scale: 0.94 }, [
    [83.42, 0.66, { x: 0, rotationY: -6, scale: 1 }, "power3.out"],
    [84.1, 1.6, { rotationY: 3 }, "sine.inOut"],
    ...balik(85.95),
    [86.45, 1.0, { rotationY: -4 }, "sine.inOut"],
    ...balik(87.68, 1, 0),
    [88.22, 0.4, { scale: 1.1, y: 26 }, "back.out(2.4)"],
    [88.7, 1.1, { rotationY: 4 }, "sine.inOut"],
    [89.82, 0.32, { y: 1200, rotationX: -18 }, "power2.in"],
  ]);
  sorot(hp, [[85.02, dp(186, 542, 157, 233), 20]], 85.76);
  const ks = angkat(hp, [16.5, 95, 339, 80.6], 86.15, 87.46, { z: 110, s: 1.12, dy: -8, r: 20 });
  const ks0 = E(ks, "img");
  ks0.src = "assets/images/app/kalender-1.webp";
  Object.assign(ks0.style, { width: "372px", height: "827px", left: "-16.5px", top: "-95px" });
  klip("v-kalender-kartu", ks, "");
  tekan(hp.depan, 186, 717, 88.06, { dari: [110, 170], warna: "#c79bff" });
}

/* ============================================================ 12 BANTUAN DAN PENUTUP (89.96 - 97.5) */
const b12 = beat(89.95, 97.5, false, true);
{
  judul(b12, 'Masih bingung?<br>Ketuk <em class="teal">tanda tanya</em>', 90.2, 93.75, { top: 74, size: 52 });
  const hp = ponsel(b12, 162, 232);
  const hal = halaman(hp);
  hal(null, "20.01").lembar("beranda");
  const q = hal(91.86, "20.01", "pudar", true);
  q.lembar("bantuan");
  pose(hp, { y: 1100, rotationX: 18, scale: 1 }, [
    [90.02, 0.62, { y: 0, rotationX: 0, rotationY: 4 }, "power3.out"],
    [90.7, 1.1, { rotationY: 0, scale: 1.02 }, "sine.inOut"],
    [91.86, 0.5, { scale: 1.1, y: 30 }, "power3.out"],
    [93.7, 0.4, { x: -820, rotationY: 50 }, "power2.in"],
  ]);
  const [tx, ty] = titik("beranda", "tanya");
  sorot(hp, [[90.95, [tx - 21.7, ty - 21.7, 43.4, 43.4], 22]], 91.84, { warna: "#26a69a" });
  tekan(hp.depan, tx, ty + 4, 91.68, { warna: "#26a69a", dari: [120, 110] });
  sorot(hp, [[92.35, kotak("bantuan", "tour"), 16]], 93.66);
  tekan(hp.depan, 200, kotak("bantuan", "tour")[1] + 50, 93.2);

  const dunia = E(b12, "div", "penuh", null, { zIndex: 9 });
  muncul(dunia, 93.72);
  tl.fromTo(dunia, { clipPath: "circle(0px at 690px 830px)" }, { clipPath: "circle(1500px at 690px 830px)", duration: 0.6, ease: "power2.inOut" }, 93.72);
  const D = jalan(dunia, 700);
  D.gerak(93.72, 95.0, 1800, "power2.out");
  D.ngebut(93.9, 94.7);
  const M = mobil(dunia, 372, 1046, 660);
  tl.fromTo(M.m, { x: 860, y: -221 }, { x: 0, y: 0, duration: 0.85, ease: "power2.out" }, 93.95);
  M.roda(93.95, 94.95, 5, "power2.out");
  M.guncang(93.95, 94.68, 6);
  M.rem(94.76);
  M.kedip(94.92);
  M.lambai(95.0, 5);
  tl.set(D.awan, { autoAlpha: 0 }, 93.72);
  const lg = gambar(dunia, "logo_icon.png", "logo-tile", { left: "277px", top: "66px", width: "166px", height: "166px" });
  tl.fromTo(lg, { autoAlpha: 0, scale: 0.3, rotation: -14 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.6, ease: "back.out(1.8)" }, 94.2);
  const wm = E(dunia, "div", "wordmark", "True<span>Habit</span>", { top: "252px", fontSize: "104px" });
  tl.fromTo(wm, { autoAlpha: 0, y: 30 }, { autoAlpha: 1, y: 0, duration: 0.45 }, 94.45);
  const tg = E(dunia, "div", null, "Small Things Make a Big Change", { position: "absolute", left: "0", right: "0", top: "376px", textAlign: "center", font: "800 28px Nunito, sans-serif", letterSpacing: "0.5px", color: "#5d4632" });
  tl.fromTo(tg, { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.45 }, 94.75);
  confetti(dunia, 360, 420, 95.05, 30, 19);
}

/* ============================================================ NARASI */
captionsNyala($("#captions"), [
  [0.0, 1.83, "Selamat datang di <b>TrueHabit.</b>"],
  [2.19, 8.2, "Di video singkat ini, kamu bakal lihat cara <b>kunci distraksi</b> biar tugas harianmu beneran tuntas."],
  [8.7, 12.13, "Pertama, pastikan <b>semua izin aplikasi</b> sudah aktif."],
  [12.44, 16.45, "Buka lewat <b>Pengaturan</b>, atau langsung ketuk <b>ikon peringatan merah</b> di atas."],
  [16.98, 18.92, "Kedua, ketuk <b>Tugas Baru.</b>"],
  [19.23, 21.57, "Isi <b>nama, jam, hari,</b>"],
  [21.85, 26.68, "lalu pilih <b>Normal</b> atau <b>Pomodoro</b> 25 menit fokus dan 5 menit istirahat."],
  [27.24, 32.3, "Di <b>Habitmu,</b> kartu status menampilkan <b>progres harian</b> dan hitung mundur reset tengah malam,"],
  [32.51, 34.46, "lengkap dengan <b>kartu daftar tugasmu.</b>"],
  [34.95, 36.73, "Ketiga, ketuk <b>Blokir.</b>"],
  [37.08, 40.95, "Pilih <b>Blokir Langsung</b> untuk mengunci aplikasi sebelum tugas selesai,"],
  [41.17, 45.4, "atau <b>Batas Pemakaian</b> untuk memberi jatah waktu harian sebelum terkunci."],
  [45.86, 47.42, "Centang <b>aplikasi pengganggu,</b>"],
  [47.58, 50.51, "lalu tentukan tugas mana yang menjadi <b>kunci pembukanya.</b>"],
  [50.91, 52.33, "Kalau tergoda membukanya,"],
  [52.53, 56.76, "<b>layar pengingat</b> langsung muncul bersama <b>karakter video</b> yang bisa kamu kustom."],
  [57.13, 58.41, "Saat jam tugas tiba,"],
  [58.61, 61.83, "<b>alarm layar penuh</b> otomatis muncul meski layar mati."],
  [62.08, 64.81, "Cukup ketuk <b>Kerjakan Sekarang</b> untuk langsung mulai."],
  [65.27, 67.93, "Keempat, tugas <b>tidak bisa dicentang manual.</b>"],
  [68.19, 70.1, "Ketuk kartunya untuk <b>mulai timer.</b>"],
  [70.36, 73.79, "Kartu aktif otomatis <b>disorot</b> dan naik ke <b>paling atas.</b>"],
  [74.19, 79.27, "Di <b>Pomodoro,</b> alarm layar penuh muncul di tiap sesi dan menunggu kamu <b>menekan mulai.</b>"],
  [79.57, 83.16, "Saat tuntas, tugas <b>otomatis tercentang</b> dan <b>blokir terbuka.</b>"],
  [83.63, 85.52, "Jaga konsistensimu di <b>Campaign.</b>"],
  [85.76, 89.76, "Raih <b>30 hari beruntun</b> untuk membuka <b>akses Pro</b> secara gratis."],
  [90.15, 90.84, "Masih bingung?"],
  [91.1, 93.7, "Ketuk <b>tombol tanda tanya</b> untuk panduan interaktif."],
  [94.02, 96.68, "Mulai hari produktifmu bersama <b>TrueHabit.</b>"],
]);

tl.fromTo(".progress-fill", { scaleX: 0 }, { scaleX: 1, duration: DURATION - 0.1, ease: "none" }, 0.05);
tl.set({}, {}, DURATION);

window.__timelines = window.__timelines || {};
window.__timelines["main"] = tl;
tl.seek(0, true);
