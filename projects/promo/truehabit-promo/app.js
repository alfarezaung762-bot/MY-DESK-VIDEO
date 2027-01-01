import { createHook3D } from "./hook3d.js";
import { createMotion } from "./kit/dom/motion.js";
import { createPhone3D } from "./kit/dom/phone3d.js";
import { createDunia } from "./kit/dom/dunia.js";
import { createLayar } from "./kit/dom/layar.js";
import { createAdegan } from "./kit/dom/adegan.js";

/* TrueHabit — Video Promo 60 detik (Three.js + HyperFrames + GSAP, 720x1280 -> 1080x1920 @60fps).
   Semua layar aplikasi digambar dari kode TrueHabit v2.0.10; waktunya mengikuti narasi di voiceover.mp3. */
const DURATION = 60.84;
const gsap = window.gsap;
const tl = gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });
const $ = (s) => document.querySelector(s);
const world = $("#world");

/* Huruf harus siap sebelum tekstur jam dinding 3D dibuat. */
try {
  await Promise.all(["700 48px Fredoka", "800 24px Nunito", "400 20px Roboto", "500 20px Roboto", "700 20px Roboto"].map((f) => document.fonts.load(f)));
  await document.fonts.ready;
} catch (_e) {}

const hook3d = createHook3D($("#hook-gl"));
const { E, rnd, IC, tile, pop, beat, H, confetti, captionsNyala } = createMotion({ tl, world });
const { ponsel, status, isi, sapu, tekan } = createPhone3D({ tl, E });
const { jalan, mobil } = createDunia({ tl, E, rnd });
const L = createLayar({ tl, E });

const { gambar, ubin, layar, klip, muncul, hilang, pose, angkat, gembok, denyut, hias } = createAdegan({ tl, E, rnd, tile, L, isi });
hias(DURATION, [[12.0, -1], [16.15, -1], [18.35, 1], [36.45, -1], [39.35, 1], [43.1, -1], [54.6, 1]]);

/* ============================================================ BEAT 1: 3D OVER-THE-SHOULDER BED HOOK */
const b1 = beat(0, 8.25, true);
{
  // Dark ink headlines pop cleanly over the bright warm bedroom wall!
  const h1 = H(b1, "Cuma lihat HP<br><em>sebentar\u2026</em>", 56, { size: 60 });
  const h2 = H(b1, "Eh, tau-tau<br><em class=\"red\">2 jam hilang!</em>", 56, { size: 60 });
  const h3 = H(b1, "Tugasmu makin<br><em>menumpuk!</em>", 56, { size: 60 });
  pop(h1, 0.12, 2.6, { d: 0.45 });
  pop(h2, 2.82, 5.0);
  pop(h3, 5.2, 8.1);

  // Compact clock pill hovering cleanly above the 3D scene so character + wall clock shine!
  const cp = E(b1, "div", "clockpill");
  E(cp, "div", "lab", "SCROLL");
  const dw = E(cp, "div", "digwrap");
  const digs = [["0:05", 0.3, 1.6], ["0:32", 1.6, 2.5], ["1:04", 2.5, 3.3], ["1:35", 3.3, 4.0], ["1:52", 4.0, 4.55], ["2:00", 4.55, null]];
  digs.forEach(([txt, a, b], i) => {
    const d = E(dw, "div", "dig" + (i === digs.length - 1 ? " red" : ""), txt);
    if (i === 0) {
      tl.to(d, { autoAlpha: 0, duration: 0.05, ease: "none" }, b);
    } else {
      tl.fromTo(d, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.05, ease: "none" }, a);
      if (b != null) tl.to(d, { autoAlpha: 0, duration: 0.05, ease: "none" }, b);
    }
  });
  pop(cp, 0.25, null, { y: -14, s: 0.8 });
  tl.fromTo(cp, { x: 0 }, { x: 6, duration: 0.06, yoyo: true, repeat: 7, ease: "none" }, 4.55);

  // Kartu tugas asli dari Beranda v2.0.10
  [["baca", 798, -2], ["kamar", 857, 1.5], ["konten", 916, -1], ["lari", 975, 2]].forEach(([n, y, rot], i) => {
    const card = gambar(b1, "app/kartu-" + n + ".webp", "kartu-tugas", { top: y + "px" });
    tl.fromTo(card, { autoAlpha: 0, y: 520, rotation: rot + 8 }, { autoAlpha: 1, y: 0, rotation: rot, duration: 0.5, ease: "back.out(1.5)" }, 5.3 + i * 0.48);
  });
  const bd = E(b1, "div", "badge-red", "4 TUGAS MENUMPUK!", { left: "360px", top: "1088px" });
  gsap.set(bd, { xPercent: -50 });
  pop(bd, 7.05, null, { y: 20, s: 0.5, d: 0.5, ease: "back.out(2.2)" });
  tl.fromTo(bd, { rotation: 0 }, { rotation: 2.5, duration: 0.08, yoyo: true, repeat: 5, ease: "none" }, 7.5);
}

// Drive Three.js 3D hook synchronously with GSAP timeline & hide canvas cleanly after Beat 1
const hookClock = { t: 0 };
tl.to(hookClock, {
  t: 8.35,
  duration: 8.35,
  ease: "none",
  onUpdate: () => hook3d.draw(hookClock.t),
}, 0);
tl.to("#hook-gl", { autoAlpha: 0, duration: 0.28, ease: "power2.in" }, 8.05);

/* ============================================================ BEAT 2: "JANGAN CUMA ANDALIN NIAT" — niatnya ditabrak godaan sampai jatuh */
const b2 = beat(8.1, 10.35);
{
  const a = E(b2, "div", "niat", "Jangan cuma<br>andalin", { top: "330px" });
  const n = E(b2, "div", "niat-kata", "niat.<i></i>", { top: "520px" });
  pop(a, 8.2, null, { y: 40, s: 0.8, d: 0.5 });
  pop(n, 8.42, null, { y: 60, s: 0.5, d: 0.5, ease: "back.out(2)" });
  gsap.set(n, { transformOrigin: "8% 78%" });
  const garis = n.querySelector("i");
  gsap.set(garis, { scaleX: 0 });
  [["video", -190, 560, 142, 8.95, 46, -560, 34], ["social", 770, 520, 138, 9.2, -46, 560, -40], ["stream", 780, 150, 122, 9.45, 0, 0, 30]].forEach(([k, x, y, u, t, dorong, balik, putar], i) => {
    const g = ubin(b2, k, x, y, u);
    const ke = [{ x: 232 }, { x: -204 }, { x: -262, y: 306 }][i];
    tl.fromTo(g, { x: 0, y: 0, rotation: 0, scale: 0.8 }, { ...ke, rotation: putar, scale: 1, duration: 0.3, ease: "power2.in" }, t - 0.3);
    tl.to(g, { x: [balik * 0.5, balik * 0.45, 90][i], duration: 0.7, ease: "power1.out" }, t + 0.02);
    tl.to(g, { y: 860, rotation: putar * -5, duration: 0.7, ease: "back.in(1.4)" }, t + 0.02);
    tl.to(n, { rotation: [4, -5, 17][i], x: dorong * 0.28, duration: 0.1, ease: "power2.out" }, t);
    tl.to(n, { rotation: [1.500, -1, 13][i], x: 0, duration: 0.14, ease: "power1.inOut" }, t + 0.1);
    denyut(b2, [150, 460, 470][i], [570, 550, 520][i], 110, 110, t, { warna: "#ffb74d", ke: 2.4, d: 0.45 }).style.borderRadius = "50%";
  });
  tl.to(garis, { scaleX: 1, duration: 0.18, ease: "power3.out" }, 9.52);
  tl.to(n, { y: 860, rotation: 48, duration: 0.4, ease: "power2.in" }, 9.74);
  tl.to(a, { scale: 1.06, duration: 0.5, ease: "power2.in" }, 9.7);
}

/* ============================================================ FLASH + BEAT 3: MASKOT DATANG MENYETIR, MEMBAWA APLIKASINYA */
tl.fromTo("#flash", { opacity: 0 }, { opacity: 1, duration: 0.08, ease: "none" }, 10.12);
tl.to("#flash", { opacity: 0, duration: 0.45, ease: "power2.out" }, 10.22);
tl.to("#bgdark1", { autoAlpha: 0, duration: 0.05, ease: "none" }, 10.2);

const b3 = beat(10.2, 16.5);
{
  const dunia = E(b3, "div", "penuh");
  const D = jalan(dunia, 690);
  D.gerak(10.2, 11.05, 1300, "power2.out");
  D.gerak(11.8, 12.6, 1500, "power2.in");
  D.ngebut(10.2, 10.95);
  D.ngebut(11.85, 12.5);
  const M = mobil(b3, 372, 1010, 690);
  tl.fromTo(M.m, { x: 860, y: -221 }, { x: 0, y: 0, duration: 0.78, ease: "power2.out" }, 10.2);
  M.roda(10.2, 11.0, 4, "power2.out");
  M.guncang(10.2, 10.86, 6);
  M.rem(10.9);
  M.kedip(11.02);
  M.lambai(11.0, 2);
  M.roda(11.82, 12.5, 4, "power2.in");
  tl.to(M.badan, { rotation: 2.6, duration: 0.16, ease: "power2.out" }, 11.84);
  tl.to(M.m, { x: -980, y: 252, duration: 0.62, ease: "power2.in" }, 11.86);
  tl.to(dunia, { autoAlpha: 0, duration: 0.4, ease: "power1.inOut" }, 12.02);

  const logo = gambar(b3, "logo_icon.png", "logo-tile", { left: "280px", top: "78px", width: "160px", height: "160px" });
  const wm = E(b3, "div", "wordmark", "True<span>Habit</span>", { top: "258px", fontSize: "96px" });
  tl.fromTo(logo, { autoAlpha: 0, scale: 0.3, rotation: -14, y: -60 }, { autoAlpha: 1, scale: 1, rotation: 0, y: 0, duration: 0.6, ease: "back.out(1.9)" }, 10.3);
  tl.fromTo(wm, { autoAlpha: 0, y: 40, scale: 0.8 }, { autoAlpha: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.6)" }, 10.5);
  tl.to(wm, { autoAlpha: 0, y: -30, duration: 0.2, ease: "power2.in" }, 11.8);
  tl.to(logo, { x: -146, y: -66, scale: 0.55, duration: 0.6, ease: "power3.inOut" }, 11.84);
  const wm2 = E(b3, "div", "wordmark", "True<span>Habit</span>", { top: "61px", left: "272px", textAlign: "left", fontSize: "62px", right: "auto" });
  tl.fromTo(wm2, { autoAlpha: 0, x: -20 }, { autoAlpha: 1, x: 0, duration: 0.4 }, 12.3);

  // HP menyusul di belakang mobil, seperti ditarik.
  const hp = ponsel(b3, 162, 238);
  layar(hp, "beranda");
  klip("v-satu", hp.layar);
  muncul(layar(hp, "akhir-satu"), 16.1);
  status(hp.layar, "18.39");
  pose(hp, { x: 800, y: -206, rotationY: -46, rotationX: 6, rotation: 8, scale: 0.9 }, [
    [11.98, 0.8, { x: 0, y: 0, rotationY: -15, rotationX: 3, rotation: 0, scale: 1 }, "power3.out"],
    [12.8, 1.5, { rotationY: 11, rotationX: 2 }, "sine.inOut"],
    [14.35, 0.62, { rotationY: -7, scale: 1.07, y: -4 }, "power3.inOut"],
    [15.0, 1.05, { rotationY: 5 }, "sine.inOut"],
    [16.08, 0.42, { x: -820, rotationY: 58, scale: 0.92 }, "power2.in"],
  ]);
  sapu(hp, 12.3);

  const c1 = E(b3, "div", "chip", "Kurangi distraksi", { left: "360px", top: "158px" });
  const c2 = E(b3, "div", "chip green", "Tugas utama selesai \u2713", { left: "360px", top: "158px" });
  gsap.set([c1, c2], { xPercent: -50 });
  pop(c1, 12.5, 14.6, { y: 16, s: 0.7, d: 0.45 });
  pop(c2, 14.85, 16.15, { y: 16, s: 0.7, d: 0.45 });

  // Tiap godaan membentur perisai, terkunci, lalu terpental.
  [["video", -170, 380, 118, 13.24, 176, 24, -1], ["social", 770, 560, 114, 13.8, -196, -10, 1], ["stream", -170, 800, 110, 14.24, 176, -40, -1]].forEach(([k, x, y, u, t, dx, dy, arah]) => {
    const g = ubin(b3, k, x, y, u);
    tl.fromTo(g, { x: 0, y: 0, rotation: arah * 40 }, { x: dx, y: dy, rotation: 0, duration: 0.5, ease: "power2.in" }, t - 0.5);
    tl.fromTo(g.querySelector(".lockring"), { autoAlpha: 0, scale: 1.5 }, { autoAlpha: 1, scale: 1, duration: 0.16 }, t);
    tl.fromTo(g.querySelector(".lockbadge"), { autoAlpha: 0, scale: 0.2 }, { autoAlpha: 1, scale: 1.15, duration: 0.22, ease: "back.out(2.4)" }, t + 0.02);
    tl.to(g, { x: dx + arah * 330, duration: 0.95, ease: "power1.out" }, t + 0.1);
    tl.to(g, { y: dy + 760, duration: 0.95, ease: "back.in(1.5)" }, t + 0.1);
    tl.to(g, { rotation: arah * 200, duration: 0.95, ease: "power1.in" }, t + 0.1);
    const p = E(b3, "div", "perisai", null, { left: "138px", top: "214px", width: "444px", height: "899px" });
    tl.fromTo(p, { autoAlpha: 0, scale: 0.985 }, { autoAlpha: 1, scale: 1.012, duration: 0.07, ease: "power2.out" }, t);
    tl.to(p, { autoAlpha: 0, scale: 1.04, duration: 0.42, ease: "power2.out" }, t + 0.07);
    tl.to(hp.badan, { x: -arah * 7, duration: 0.05, yoyo: true, repeat: 3, ease: "sine.inOut" }, t);
  });

  // Kartu "Baca Buku" terangkat, tercentang, lalu turun ke "Sudah selesai".
  const k = angkat(hp, [20.7, 285.9, 330.7, 71], 14.42, null, { z: 150, s: 1.16, dy: -4 });
  gambar(k, "app/kartu-baca.webp");
  const ck = E(k, "div", "centang-asli", IC.check, { left: "21.2px", top: "23.9px", width: "30.6px", height: "30.6px" });
  tl.fromTo(ck, { autoAlpha: 0, scale: 0.2 }, { autoAlpha: 1, scale: 1, duration: 0.34, ease: "back.out(2.6)" }, 14.78);
  denyut(k, 6, 9, 60, 60, 14.8, { warna: "#66bb6a", ke: 2.2, d: 0.5 }).style.borderRadius = "50%";
  tl.to(k, { y: 328, z: 0, scale: 1, duration: 0.36, ease: "power2.inOut" }, 15.06);
  hilang(k, 15.4, 0.12);
  confetti(b3, 230, 600, 14.86, 22, 41);
}

/* ============================================================ BEAT 4: DUA MODE DI HALAMAN APP BLOCKER YANG ASLI */
const b4 = beat(16.3, 23.3);
{
  const h1 = H(b4, "Hilangkan gangguan<br>atau <em class=\"teal\">atur batas?</em>", 62, { size: 54 });
  pop(h1, 16.69, 20.95);
  const h2 = H(b4, "Semua ada di<br><em>tanganmu!</em>", 62, { size: 60 });
  pop(h2, 21.12, 23.05);
  const hp = ponsel(b4, 162, 238);
  layar(hp, "blokir");
  const batas = E(hp.layar, "div", "penuh");
  const l1 = E(batas, "img", "isi"); l1.src = "assets/images/app/batas0.webp";
  klip("v-batas", batas);
  const l2 = E(batas, "img", "isi"); l2.src = "assets/images/app/batas30.webp";
  muncul(l2, 21.0);
  muncul(batas, 18.6);
  const u2 = layar(hp, "ubah-batas"), u1 = layar(hp, "ubah-langsung"), u3 = layar(hp, "ubah-batas");
  muncul(u2, 21.0, 0.16);
  muncul(u1, 21.78, 0.1);
  muncul(u3, 22.38, 0.1);
  status(hp.layar, "09.41", true);
  pose(hp, { x: 820, rotationY: -60, rotationX: 4, scale: 0.94 }, [
    [16.28, 0.75, { x: 0, rotationY: -17, scale: 1 }, "power3.out"],
    [17.05, 1.28, { rotationY: -6 }, "sine.inOut"],
    [18.34, 0.26, { rotationY: 90, scale: 0.95 }, "power2.in"],
    [18.6, 0.001, { rotationY: -90 }, "none"],
    [18.61, 0.5, { rotationY: 16, scale: 1 }, "power3.out"],
    [19.15, 1.7, { rotationY: 5 }, "sine.inOut"],
    [20.98, 0.55, { rotationY: 0, rotationX: 0, scale: 1.12, y: 34 }, "power3.inOut"],
    [22.8, 0.34, { y: -1200, rotationX: 20, scale: 0.95 }, "power2.in"],
  ]);
  sapu(hp, 16.7);
  sapu(hp, 18.75);

  const a = angkat(hp, [16.5, 301.7, 339, 92], 17.0, 18.34, { z: 120, s: 1.17, dy: -8 });
  gambar(a, "app/kartu-langsung.webp");
  const b = angkat(hp, [16.5, 301.7, 339, 107.5], 18.98, 20.98, { z: 120, s: 1.17, dy: -8 });
  const b0 = E(b, "img"); b0.src = "assets/images/app/batas0.webp";
  Object.assign(b0.style, { width: "372px", height: "827px", left: "-16.5px", top: "-301.7px" });
  klip("v-batas-kartu", b, "");

  // Ikon aplikasi di daftar, lalu gembok menancap di atasnya.
  const ikon = (y, w, ic, t0, t1) => {
    const e = E(hp.depan, "div", "ikon-baris", L.svg(ic), { left: "31.6px", top: y + "px", width: "41.4px", height: "41.4px", background: "linear-gradient(140deg," + w + ")" });
    muncul(e, t0);
    hilang(e, t1);
  };
  ikon(570, "#7c83ff,#4f46e5", "obrol", 16.28, 18.6);
  ikon(671.5, "#ff5f7e,#d61f55", "main", 16.28, 18.6);
  ikon(585.2, "#7c83ff,#4f46e5", "obrol", 18.6, 21.0);
  ikon(686.6, "#ff5f7e,#d61f55", "main", 18.6, 21.0);
  for (const [y, t] of [[606, 17.55], [707.5, 17.85]]) hilang(gembok(hp, 70, y, t), 18.6);
  for (const [y, t] of [[621.2, 20.6], [722.6, 20.78]]) hilang(gembok(hp, 70, y, t), 20.98, 0.1);
  denyut(b4, 162, 238, 396, 851, 20.74, { warna: "#ef5350", ke: 1.14, d: 0.5 });
  tekan(hp.depan, 200, 404, 21.76, { lanjut: [[200, 486, 22.36]] });
}

/* ============================================================ BEAT 5: LAYAR PENGINGAT (gelap). Karakternya bergerak, tanpa suara. */
tl.fromTo("#bgdark2", { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.16, ease: "none" }, 22.98);
tl.to("#bgdark2", { autoAlpha: 0, duration: 0.05, ease: "none" }, 31.2);

const b5 = beat(22.98, 29.95);
{
  const h1 = H(b5, "Tergoda <em>buka?</em>", 92, { light: true, size: 76 });
  pop(h1, 23.16, 24.3);
  const h2 = H(b5, "Layar pengingat<br><em>langsung muncul</em>", 58, { light: true, size: 54 });
  pop(h2, 24.45, 27.0);
  const h3 = H(b5, "Karakter video<br><em>pilihanmu sendiri</em>", 58, { light: true, size: 54 });
  pop(h3, 27.12, 29.75);

  const hp = ponsel(b5, 162, 244, { gelap: true });
  const U = L.utama(hp.layar, "09.41");
  status(hp.layar, "09.41", true);
  const vp = U.ikon["Video Pendek"];
  E(vp.querySelector(".kotak"), "div", "lencana", "99+");
  tl.fromTo(vp, { scale: 1 }, { scale: 1.14, duration: 0.17, yoyo: true, repeat: 2, ease: "sine.inOut" }, 23.3);
  tekan(hp.depan, 143, 549, 23.78, { dari: [90, 170] });
  const F = E(hp.layar, "div", "penuh");
  L.feed(F, 23.9, 24.5);
  gsap.set(F, { transformOrigin: "143px 549px" });
  tl.fromTo(F, { autoAlpha: 0, scale: 0.16 }, { autoAlpha: 1, scale: 1, duration: 0.24, ease: "power2.out" }, 23.88);

  const O = L.pengingat(hp.layar);
  L.pengingatMasuk(O, 24.38);
  const v8 = E(O.video, "div");
  klip("v-ingat-8", v8, "");
  const v1 = E(O.video, "div");
  klip("v-ingat-1", v1, "");
  muncul(v1, 28.5);
  for (const w of ["#ff7043", "#ffa726"]) denyut(b5, 162, 244, 396, 851, w === "#ff7043" ? 24.4 : 24.52, { warna: w, ke: 1.55, d: 0.8 });

  pose(hp, { y: 1080, rotationX: 22, rotationY: -8, scale: 1 }, [
    [23.0, 0.58, { y: 0, rotationX: 0, rotationY: 7 }, "power3.out"],
    [23.6, 0.76, { rotationY: 2, scale: 1.05 }, "sine.inOut"],
    [24.38, 0.1, { scale: 0.96, rotationY: 0 }, "power2.out"],
    [24.48, 0.5, { scale: 1.1, y: 22 }, "back.out(2.2)"],
    [25.0, 2.0, { rotationY: -6, scale: 1.13 }, "sine.inOut"],
    [27.02, 0.62, { y: -122, scale: 0.74, rotationY: 14, rotationX: 4 }, "power3.inOut"],
    [27.66, 0.8, { rotationY: -8 }, "sine.inOut"],
    [28.52, 0.42, { scale: 0.82, y: -96, rotationY: 0, rotationX: 0 }, "back.out(2)"],
    [29.5, 0.42, { y: -1250, rotationX: -18 }, "power2.in"],
  ]);
  tl.fromTo(hp.badan, { x: 0 }, { x: 8, duration: 0.045, yoyo: true, repeat: 7, ease: "sine.inOut" }, 24.4);
  sapu(hp, 24.9, 1.1);

  // Barisan karakter yang bergerak; yang tengah diketuk lalu langsung tampil di layar pengingat.
  const kartu = ["5", "6", "1", "7", "8"].map((n) => {
    const e = E(b5, "div", "kk", null, { left: "242px", top: "806px" });
    const f = E(e, "div", "bingkai");
    klip("v-pilih-" + n, f, "");
    return e;
  });
  const tempat = (o) => {
    const j = Math.abs(o);
    return { x: Math.sign(o) * (j <= 1 ? j * 214 : 214 + (j - 1) * 150), z: -Math.min(j, 3) * 190, rotationY: -Math.max(-1, Math.min(1, o)) * 38, zIndex: 10 - Math.round(j * 2) };
  };
  kartu.forEach((e, i) => {
    gsap.set(e, { transformPerspective: 1000, ...tempat(i), y: 700 });
    muncul(e, 27.04);
    tl.to(e, { y: 0, duration: 0.55, ease: "back.out(1.3)" }, 27.1 + i * 0.05);
    [[27.62, 1], [28.02, 2]].forEach(([t, c]) => {
      const { zIndex, ...p } = tempat(i - c);
      tl.to(e, { ...p, duration: 0.36, ease: "power3.inOut" }, t);
      tl.set(e, { zIndex }, t + 0.18);
    });
    if (i !== 2) tl.to(e, { x: (i - 2) * 330 + (i < 2 ? -140 : 140), autoAlpha: 0, duration: 0.45, ease: "power2.in" }, 29.45);
  });
  const terpilih = kartu[2];
  const garis = E(terpilih, "div", "pilih");
  const ok = E(terpilih, "div", "ok", IC.check);
  tl.fromTo(garis, { autoAlpha: 0, scale: 1.25 }, { autoAlpha: 1, scale: 1, duration: 0.25, ease: "back.out(2)" }, 28.46);
  tl.fromTo(ok, { autoAlpha: 0, scale: 0.2 }, { autoAlpha: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, 28.52);
  tl.to(terpilih, { scale: 0.93, duration: 0.08, yoyo: true, repeat: 1, ease: "power1.inOut" }, 28.42);
  tl.to(terpilih, { y: 420, autoAlpha: 0, duration: 0.42, ease: "power2.in" }, 29.48);
  tekan(b5, 372, 948, 28.46, { z: 0, dari: [150, 190], s: 1.25 });
  denyut(b5, 274, 476, 172, 172, 28.52, { warna: "#ffa726", ke: 1.6, d: 0.6 }).style.borderRadius = "30px";
}

/* ============================================================ BEAT 6-7: ALARM -> TIMER -> SELESAI -> TERCENTANG -> TERBUKA */
const b6 = beat(29.8, 47.75);
{
  const h1 = H(b6, "Jam tugas <em>tiba?</em>", 92, { light: true, size: 72 });
  pop(h1, 29.86, 31.05);
  // Gelombang bunyi di belakang HP
  for (let i = 0; i < 8; i++) {
    const g = E(b6, "div", "gema", null, { left: "-40px", top: "264px", width: "800px", height: "800px" });
    gsap.set(g, { autoAlpha: 0 });
    tl.fromTo(g, { autoAlpha: 0.75, scale: 0.42 }, { autoAlpha: 0, scale: 1.35, duration: 1.15, ease: "power1.out", immediateRender: false }, 31.25 + i * 0.42);
  }
  const A = ponsel(b6, 162, 238, { gelap: true });
  const mati = E(A.layar, "div", "mati", '<div class="jam"><div>06.59</div><div>07.00</div></div><div class="tgl">Layar mati</div>');
  const [j1, j2] = mati.querySelectorAll(".jam div");
  tl.fromTo(j1, { y: 0 }, { y: -96, duration: 0.4, ease: "power3.inOut" }, 30.55);
  tl.fromTo(j2, { y: 96 }, { y: 0, duration: 0.4, ease: "power3.inOut" }, 30.55);

  const al = E(A.layar, "div", "penuh");
  const al0 = E(al, "img", "isi"); al0.src = "assets/images/app/awal-alarm.webp";
  klip("v-alarm", al);
  status(al, "07.00");
  muncul(al, 31.2);
  const tm = E(A.layar, "div", "penuh", null, { background: "#fff" });
  const lembar = (parent, nama, t) => {
    const i = E(parent, "img", "isi");
    i.src = "assets/images/app/" + nama + ".webp";
    if (t != null) muncul(i, t);
    return i;
  };
  lembar(tm, "timer0");
  lembar(tm, "timer1", 36.35);
  lembar(tm, "timer2", 37.35);
  klip("v-timer", tm);
  lembar(tm, "akhir-timer", 40.66);
  status(tm, "07.00");
  muncul(tm, 35.26);
  tl.fromTo(tm, { y: 827 }, { y: 0, duration: 0.4, ease: "power3.out" }, 35.26);
  const rm = E(A.layar, "div", "penuh", null, { background: "#fff" });
  lembar(rm, "beranda");
  klip("v-centang", rm);
  lembar(rm, "akhir-centang", 45.08);
  status(rm, "18.49");
  muncul(rm, 40.28);
  tl.fromTo(rm, { x: -372 }, { x: 0, duration: 0.34, ease: "power3.out" }, 40.28);
  const ut = E(A.layar, "div", "penuh");
  const U = L.utama(ut, "18.50");
  status(ut, "18.50", true);
  muncul(ut, 43.36);

  const B = ponsel(b6, 162, 238, { gelap: true });
  lembar(B.layar, "pomo0");
  lembar(B.layar, "pomo1", 37.0);
  klip("v-pomo", B.layar);
  lembar(B.layar, "akhir-pomo", 39.33);
  status(B.layar, "19.30");
  pose(B, { x: 860, rotationY: -60, scale: 0.8 }, [
    [36.42, 0.66, { x: 152, rotationY: -24 }, "power3.out"],
    [37.1, 2.1, { rotationY: -17 }, "sine.inOut"],
    [39.3, 0.42, { x: 900, rotationY: -56 }, "power2.in"],
  ]);
  pose(A, { y: 1080, rotationX: 18, rotationY: 8, scale: 1 }, [
    [29.85, 0.62, { y: 0, rotationX: 0, rotationY: -8 }, "power3.out"],
    [30.5, 0.65, { rotationY: 3, scale: 1.03 }, "sine.inOut"],
    [31.2, 0.32, { scale: 1.09, rotationY: 0 }, "back.out(2.4)"],
    [31.6, 2.9, { scale: 1.02, rotationY: -5 }, "sine.inOut"],
    [34.55, 0.45, { rotationY: 0, scale: 1.06, y: -14 }, "power2.inOut"],
    [35.3, 0.5, { scale: 1, y: 0 }, "back.out(1.8)"],
    [36.42, 0.62, { x: -152, rotationY: 24, scale: 0.8 }, "power3.inOut"],
    [37.1, 2.1, { rotationY: 17 }, "sine.inOut"],
    [39.3, 0.5, { x: 0, rotationY: 0, scale: 1.04 }, "back.out(1.4)"],
    [40.4, 0.55, { rotationY: -13, scale: 1 }, "power3.inOut"],
    [41.0, 2.05, { rotationY: 9 }, "sine.inOut"],
    [43.1, 0.26, { rotationY: 90, scale: 0.94 }, "power2.in"],
    [43.36, 0.001, { rotationY: -90 }, "none"],
    [43.37, 0.55, { rotationY: 0, scale: 1.17, y: 74 }, "power3.out"],
    [46.0, 0.5, { scale: 0.96, y: 10 }, "power3.inOut"],
    [47.3, 0.4, { x: -840, rotationY: 55 }, "power2.in"],
  ]);
  for (const [t, n] of [[31.25, 21], [32.95, 21]]) tl.fromTo(A.badan, { x: -5, rotation: -0.9 }, { x: 5, rotation: 0.9, duration: 0.05, yoyo: true, repeat: n, ease: "sine.inOut", immediateRender: false }, t);
  tl.to(A.badan, { x: 0, rotation: 0, duration: 0.08 }, 34.12);
  sapu(A, 31.35);
  sapu(A, 35.5);
  sapu(A, 40.6);

  tl.fromTo("#flash", { opacity: 0 }, { opacity: 0.9, duration: 0.07, ease: "none", immediateRender: false }, 31.13);
  tl.to("#flash", { opacity: 0, duration: 0.5, ease: "power2.out" }, 31.2);
  // Garis getar di kiri dan kanan HP
  [[52, 1], [668, -1]].forEach(([x, s]) => {
    const g = E(b6, "div", "getar", '<svg width="90" height="300" viewBox="0 0 90 300"><path d="M74 96Q48 150 74 204"/><path d="M44 66Q4 150 44 234"/></svg>', { left: x - 45 + "px", top: "470px" });
    gsap.set(g, { scaleX: s, autoAlpha: 0 });
    for (const t of [31.28, 32.98]) {
      tl.fromTo(g, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.1, ease: "none", immediateRender: false }, t);
      tl.fromTo(g, { x: 0 }, { x: -9 * s, duration: 0.09, yoyo: true, repeat: 11, ease: "sine.inOut", immediateRender: false }, t);
      tl.to(g, { autoAlpha: 0, duration: 0.15, ease: "none" }, t + 1.0);
    }
  });

  const h2 = H(b6, "Alarm layar penuh<br><em>tetap bunyi!</em>", 60, { size: 56 });
  const h3 = H(b6, "Satu ketuk,<br><em>langsung mulai!</em>", 60, { size: 56 });
  pop(h2, 31.25, 34.45);
  pop(h3, 34.58, 36.35);
  const tb = E(A.depan, "div", "tekan-tombol", null, { left: "24px", top: "676px", width: "325px", height: "56px" });
  gsap.set(tb, { autoAlpha: 0, z: 1 });
  tl.fromTo(tb, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.07, yoyo: true, repeat: 1, ease: "none", immediateRender: false }, 35.1);
  tekan(A.depan, 186, 703, 35.1);

  const h4 = H(b6, "Timer Normal<br>atau <em class=\"teal\">Pomodoro</em>", 60, { size: 56 });
  pop(h4, 36.5, 39.25);
  const cN = E(b6, "div", "chip", "Normal", { left: "206px", top: "1022px", fontSize: "28px" });
  const cP = E(b6, "div", "chip teal", "Pomodoro 25 / 5", { left: "514px", top: "1022px", fontSize: "26px" });
  gsap.set([cN, cP], { xPercent: -50 });
  pop(cN, 37.3, 39.25, { y: 16, s: 0.6, d: 0.45 });
  pop(cP, 38.0, 39.25, { y: 16, s: 0.6, d: 0.45 });

  const h5 = H(b6, "Begitu <em class=\"green\">tuntas\u2026</em>", 96, { size: 66 });
  pop(h5, 39.4, 40.35, { d: 0.4 });
  denyut(b6, 162, 238, 396, 851, 39.36, { warna: "#66bb6a", ke: 1.4, d: 0.8 });
  confetti(b6, 360, 560, 39.4, 40, 11);
  tekan(A.depan, 186, 768, 40.2, { dari: [110, 150], tahan: 0.14 });

  const t1 = H(b6, "Tugas <em class=\"green\">otomatis<br>tercentang</em>", 58, { size: 56 });
  const t2 = H(b6, "Aplikasi pengganggu<br><em class=\"green\">terbuka lagi</em>", 58, { size: 54 });
  const t3 = H(b6, "Tanpa kehilangan<br><em class=\"green\">waktu</em>", 58, { size: 58 });
  pop(t1, 40.5, 43.1);
  pop(t2, 43.2, 45.98);
  pop(t3, 46.04, 47.5);
  const st = angkat(A, [20.7, 130.2, 330.7, 98.2], 40.62, 43.08, { z: 120, s: 1.14, dy: -14, r: 22 });
  const st0 = E(st, "img"); st0.src = "assets/images/app/beranda.webp";
  Object.assign(st0.style, { width: "372px", height: "827px", left: "-20.7px", top: "-130.2px" });
  klip("v-status", st, "");
  denyut(b6, 162, 238, 396, 851, 42.2, { warna: "#66bb6a", ke: 1.35, d: 0.8 });
  confetti(b6, 360, 420, 42.25, 34, 29);

  // Gembok lepas satu per satu, lalu aplikasinya bisa dibuka lagi.
  [["Media Sosial", 43.95], ["Video Pendek", 44.3], ["Film", 44.65]].forEach(([n, t], i) => {
    const ic = U.ikon[n], kunci = ic.querySelector(".kunci"), buka = ic.querySelector(".buka");
    gsap.set(kunci, { autoAlpha: 1 });
    tl.fromTo(kunci.firstChild, { rotation: 0 }, { rotation: 16, duration: 0.05, yoyo: true, repeat: 5, ease: "sine.inOut" }, t - 0.32);
    tl.to(kunci, { autoAlpha: 0, scale: 1.7, duration: 0.3, ease: "power2.out" }, t);
    tl.fromTo(buka, { autoAlpha: 0, scale: 0.2 }, { autoAlpha: 1, scale: 1, duration: 0.32, ease: "back.out(2.6)" }, t + 0.06);
    tl.fromTo(ic, { y: 0 }, { y: -9, duration: 0.13, yoyo: true, repeat: 1, ease: "power1.out" }, t);
    const p = denyut(ut, 18 + ((4 + i) % 4) * 86 + 2, 512, 74, 74, t, { warna: "#7be08a", ke: 1.8, d: 0.5 });
    p.style.borderRadius = "24px";
  });
  tekan(A.depan, 143, 549, 45.12, { dari: [90, 170], warna: "#43a047" });
  const F = E(ut, "div", "penuh");
  L.feed(F, 45.24, 46.3);
  gsap.set(F, { transformOrigin: "143px 549px" });
  tl.fromTo(F, { autoAlpha: 0, scale: 0.16 }, { autoAlpha: 1, scale: 1, duration: 0.26, ease: "power2.out" }, 45.24);

  // Balasan untuk pembuka: "2 jam hilang" kembali ke nol.
  const tirai = E(b6, "div", "tirai", null, { zIndex: 4 });
  t3.style.zIndex = 5;
  tl.fromTo(tirai, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.25, ease: "none" }, 46.02);
  hilang(tirai, 47.28, 0.16);
  const pil = E(b6, "div", "pil-waktu", '<div class="lab">WAKTU YANG HILANG</div>', { top: "560px", zIndex: 6 });
  pop(pil, 46.06, null, { y: 60, s: 0.6, d: 0.45 });
  [["2:00", "#e53935", null, 46.42], ["1:30", "#ef6c2f", 46.42, 46.54], ["1:00", "#f59322", 46.54, 46.66], ["0:30", "#c9a227", 46.66, 46.78], ["0:00", "#43a047", 46.78, null]].forEach(([x, w, a, b]) => {
    const e = E(pil, "div", "angka", x, { color: w });
    if (a != null) muncul(e, a);
    if (b != null) hilang(e, b);
  });
  tl.fromTo(pil, { "--w": "#ef5350" }, { "--w": "#43a047", duration: 0.05, ease: "none" }, 46.78);
  tl.to(pil, { scale: 1.09, duration: 0.12, yoyo: true, repeat: 1, ease: "power1.inOut" }, 46.8);
  confetti(b6, 360, 630, 46.82, 26, 53);
  tl.to(pil, { x: -760, duration: 0.38, ease: "power2.in" }, 47.32);
}

/* ============================================================ BEAT 8: CAMPAIGN 30 HARI, sampai medalinya terbuka */
tl.to("#bgdark3", { autoAlpha: 1, duration: 0.16, ease: "none" }, 47.5);
tl.to("#bgdark3", { autoAlpha: 0, duration: 0.02, ease: "none" }, 54.64);
const b8 = beat(47.5, 54.66);
{
  const sinar = E(b8, "div", "sinar-emas");
  tl.fromTo(sinar, { rotation: 0, scale: 0.7, opacity: 0.55 }, { rotation: 46, scale: 1.05, duration: 7.4, ease: "none" }, 47.5);
  tl.to(sinar, { opacity: 1, duration: 0.3, ease: "power2.out" }, 51.86);
  const pendar = E(b8, "div", "pendar", null, { left: "60px", top: "270px", width: "600px", height: "600px" });
  tl.fromTo(pendar, { scale: 0.3, autoAlpha: 0 }, { scale: 1, autoAlpha: 0.8, duration: 0.6 }, 47.7);
  tl.to(pendar, { autoAlpha: 0.28, duration: 0.5 }, 48.6);
  tl.to(pendar, { autoAlpha: 0.95, scale: 1.25, duration: 0.3 }, 51.86);
  const r = rnd(61);
  for (let i = 0; i < 26; i++) {
    const u = 6 + r() * 14;
    const e = E(b8, "div", "debu-emas", null, { left: r() * 720 + "px", top: 200 + r() * 1000 + "px", width: u + "px", height: u + "px" });
    tl.fromTo(e, { y: 60, autoAlpha: 0.1 }, { y: -260 - r() * 260, autoAlpha: 0.5 + r() * 0.5, duration: 7.3, ease: "none" }, 47.5);
  }
  const h1 = H(b8, "Serunya lagi:", 92, { light: true, size: 72 });
  const h2 = H(b8, "Konsisten <em>30 hari</em>", 88, { light: true, size: 62 });
  const h3 = H(b8, "Dapat <em>Pro Access</em>", 88, { light: true, size: 64 });
  pop(h1, 47.66, 48.68);
  pop(h2, 48.76, 51.0);
  pop(h3, 51.9, 54.58);

  const medali = gambar(b8, "badge_streak_30.png", null, { position: "absolute", left: "130px", top: "300px", width: "460px", height: "460px", objectFit: "contain" });
  gsap.set(medali, { transformPerspective: 1200 });
  tl.fromTo(medali, { autoAlpha: 0, rotationY: -560, scale: 0.35, y: 160 }, { autoAlpha: 1, rotationY: 0, scale: 1, y: 0, duration: 0.95, ease: "power3.out" }, 47.62);
  tl.to(medali, { scale: 0.5, y: 150, autoAlpha: 0, duration: 0.42, ease: "power2.in" }, 48.5);

  const hp = ponsel(b8, 162, 226, { gelap: true });
  const kl = E(hp.layar, "div", "penuh", null, { background: "#fafafa" });
  const k0 = E(kl, "img", "isi"); k0.src = "assets/images/app/kalender-1.webp";
  klip("v-kalender", kl);
  status(kl, "20.00");
  const hd = E(hp.layar, "div", "penuh", null, { background: "#0b0910" });
  const d0 = E(hd, "img", "isi"); d0.src = "assets/images/app/awal-hadiah.webp";
  klip("v-hadiah", hd);
  muncul(hd, 51.26);
  status(hd, "20.00", true);
  pose(hp, { y: 1130, rotationX: 24, rotationY: -14, scale: 1 }, [
    [48.45, 0.66, { y: 0, rotationX: 0, rotationY: -12 }, "power3.out"],
    [49.15, 1.8, { rotationY: 7 }, "sine.inOut"],
    [51.0, 0.26, { rotationY: 90, scale: 0.94 }, "power2.in"],
    [51.26, 0.001, { rotationY: -90 }, "none"],
    [51.27, 0.42, { rotationY: 0, scale: 1.03 }, "power3.out"],
    [51.84, 0.4, { scale: 1.12, y: 22 }, "back.out(2.6)"],
    [52.4, 2.0, { rotationY: 5 }, "sine.inOut"],
    [54.34, 0.32, { y: 1250, rotationX: -20 }, "power2.in"],
  ]);
  sapu(hp, 49.0, 1.1);
  const ks = angkat(hp, [16.5, 95, 339, 80.6], 49.1, 51.0, { z: 120, s: 1.16, dy: -10, r: 20 });
  const ks0 = E(ks, "img"); ks0.src = "assets/images/app/kalender-1.webp";
  Object.assign(ks0.style, { width: "372px", height: "827px", left: "-16.5px", top: "-95px" });
  klip("v-kalender-kartu", ks, "");
  tl.to(ks, { scale: 1.26, duration: 0.12, yoyo: true, repeat: 1, ease: "power1.inOut" }, 50.93);
  denyut(b8, 162, 226, 396, 851, 50.92, { warna: "#ffd27a", ke: 1.3, d: 0.6 });

  tekan(hp.depan, 186, 717, 51.74, { dari: [110, 170], warna: "#c79bff" });
  for (let i = 0; i < 3; i++) {
    const c = E(b8, "div", "cincin-ledak", null, { left: "110px", top: "240px", width: "500px", height: "500px" });
    gsap.set(c, { autoAlpha: 0 });
    tl.fromTo(c, { autoAlpha: 0.9, scale: 0.4 }, { autoAlpha: 0, scale: 2.2 + i * 0.4, duration: 0.9, ease: "power2.out", immediateRender: false }, 51.88 + i * 0.12);
  }
  confetti(b8, 360, 460, 51.9, 44, 23);
  const stp = E(b8, "div", "stamp", "GRATIS!", { left: "322px", top: "884px", fontSize: "70px" });
  tl.fromTo(stp, { autoAlpha: 0, scale: 2.8, rotation: -22 }, { autoAlpha: 1, scale: 1, rotation: -8, duration: 0.3, ease: "back.out(1.4)" }, 53.42);
  tl.fromTo(hp.badan, { x: 0 }, { x: 6, duration: 0.045, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, 53.56);
  tl.to(stp, { y: 1150, duration: 0.32, ease: "power2.in" }, 54.34);
  tl.fromTo("#flash", { opacity: 0 }, { opacity: 1, duration: 0.06, ease: "none", immediateRender: false }, 54.57);
  tl.to("#flash", { opacity: 0, duration: 0.32, ease: "power2.out" }, 54.67);
  confetti(b8, 480, 900, 53.6, 26, 67);
}

/* ============================================================ BEAT 9: PENUTUP — distraksi ditolak, kemudi kembali di tanganmu */
const b9 = beat(54.6, 60.84, false, true);
{
  const hA = H(b9, "Hilangkan<br><em>distraksi.</em>", 118, { size: 100 });
  pop(hA, 54.68, 55.98, { y: 40, s: 0.8 });
  const jaga = gambar(b9, "maskot/stop.webp", null, { position: "absolute", left: "148px", top: "470px", width: "424px", height: "647px" });
  gsap.set(jaga, { transformOrigin: "50% 100%" });
  tl.fromTo(jaga, { y: 760, scale: 0.8, rotation: 7 }, { y: 0, scale: 1, rotation: 0, duration: 0.42, ease: "back.out(1.5)" }, 54.6);
  tl.to(jaga, { scale: 1.07, rotation: -2.5, duration: 0.1, ease: "power2.out" }, 55.06);
  tl.to(jaga, { scale: 1, rotation: 0, duration: 0.5, ease: "elastic.out(1,0.5)" }, 55.16);
  for (let i = 0; i < 3; i++) {
    const c = E(b9, "div", "gema", null, { left: "-90px", top: "560px", width: "600px", height: "600px" });
    gsap.set(c, { autoAlpha: 0 });
    tl.fromTo(c, { autoAlpha: 0.95, scale: 0.12 }, { autoAlpha: 0, scale: 2, duration: 0.8, ease: "power2.out", immediateRender: false }, 55.06 + i * 0.13);
  }
  [["video", 44, 408, 128, -420, -260], ["social", 552, 420, 124, 420, -320], ["stream", 566, 800, 116, 430, 260], ["social", 34, 836, 108, -430, 120], ["video", 556, 1000, 96, 360, 420]].forEach(([k, x, y, u, dx, dy], i) => {
    const g = ubin(b9, k, x, y, u);
    tl.fromTo(g, { x: dx, y: dy * 0.6, rotation: dx > 0 ? 50 : -50 }, { x: 0, y: 0, rotation: dx > 0 ? -10 : 10, duration: 0.34, ease: "power3.out" }, 54.62 + i * 0.03);
    tl.to(g, { x: dx * -0.05, duration: 0.14, ease: "sine.inOut" }, 54.98);
    tl.to(g, { x: dx * 1.7, y: dy * 1.5, rotation: dx > 0 ? 260 : -260, scale: 0.7, duration: 0.7, ease: "power2.out" }, 55.14 + i * 0.02);
  });

  tl.to(jaga, { y: 860, rotation: 6, duration: 0.3, ease: "power2.in" }, 55.72);

  // Dunia jalan menyapu masuk bersama mobilnya.
  const dunia = E(b9, "div", "penuh");
  tl.fromTo(dunia, { clipPath: "circle(0px at 690px 830px)" }, { clipPath: "circle(1500px at 690px 830px)", duration: 0.55, ease: "power2.inOut" }, 55.86);
  muncul(dunia, 55.86);
  const D = jalan(dunia, 700);
  D.gerak(55.86, 58.3, 3000);
  D.gerak(58.3, 59.05, 460, "power2.out");
  D.ngebut(56.0, 57.95);
  const M = mobil(dunia, 372, 1026, 760);
  tl.fromTo(M.m, { x: 900, y: -231 }, { x: 0, y: 0, duration: 0.7, ease: "power3.out" }, 55.9);
  M.roda(55.9, 58.3, 9);
  M.roda(58.3, 59.0, 1, "power2.out");
  M.guncang(56.1, 58.8, 5);
  tl.to(M.m, { x: -16, duration: 0.7, yoyo: true, repeat: 1, ease: "sine.inOut" }, 56.6);
  M.sorot(56.3, 57.9);
  const hB = H(dunia, "Waktunya<br><em>pegang kendali</em> lagi.", 128, { size: 74 });
  pop(hB, 56.02, 57.86, { y: 40, s: 0.8 });
  tl.to(M.m, { scale: 0.86, y: 26, duration: 0.7, ease: "power3.inOut" }, 57.86);
  tl.to(D.awan, { autoAlpha: 0, duration: 0.5, ease: "none" }, 57.9);
  M.rem(58.95);
  M.kedip(59.1);
  M.lambai(59.12, 4);

  const lg = gambar(dunia, "logo_icon.png", "logo-tile", { left: "282px", top: "52px", width: "156px", height: "156px" });
  tl.fromTo(lg, { autoAlpha: 0, scale: 0.3, rotation: -14 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.6, ease: "back.out(1.8)" }, 57.95);
  const wm = E(dunia, "div", "wordmark", "True<span>Habit</span>", { top: "226px", fontSize: "94px" });
  tl.fromTo(wm, { autoAlpha: 0, y: 30 }, { autoAlpha: 1, y: 0, duration: 0.45 }, 58.15);
  const gp = E(dunia, "div", "gp", IC.play + "Download di Google Play", { left: "360px", top: "346px" });
  gsap.set(gp, { xPercent: -50 });
  tl.fromTo(gp, { autoAlpha: 0, scale: 0.5, y: 30 }, { autoAlpha: 1, scale: 1, y: 0, duration: 0.5, ease: "back.out(1.9)" }, 58.4);
  tl.to(gp, { scale: 1.05, duration: 0.4, yoyo: true, repeat: 3, ease: "sine.inOut" }, 59.0);
  const sub = E(dunia, "div", null, "Versi Akses Awal tersedia sekarang", { position: "absolute", left: "0", right: "0", top: "456px", textAlign: "center", font: "800 27px Nunito, sans-serif", color: "#4a3728" });
  const tg = E(dunia, "div", null, "Small Things Make a Big Change", { position: "absolute", left: "0", right: "0", top: "500px", textAlign: "center", font: "700 23px Nunito, sans-serif", letterSpacing: "0.5px", color: "#7a5b3c" });
  tl.fromTo(sub, { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.45 }, 58.65);
  tl.fromTo(tg, { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.45 }, 58.85);
}

/* ============================================================ NARASI */
const CAPTIONS = [
  [0.0, 2.4, "Niatnya cuma lihat HP sebentar\u2026"],
  [2.82, 4.8, "eh tau-tau <b>dua jam hilang,</b>"],
  [5.2, 7.5, "dan kamu sadar <b>tugasmu</b> malah makin menumpuk?"],
  [8.27, 9.95, "Jangan cuma andalin <b>niat.</b>"],
  [10.28, 11.7, "Kenalin <b>TrueHabit</b> \u2014"],
  [11.84, 16.2, "aplikasi fokus yang bantu <b>kurangi distraksi</b> sebelum tugas utamamu selesai."],
  [16.69, 20.85, "Mau langsung <b>hilangkan gangguan</b> atau atur <b>batas pemakaian</b> sebelum tugas selesai?"],
  [21.16, 22.75, "Semua ada di <b>tanganmu!</b>"],
  [23.16, 24.0, "Tergoda buka?"],
  [24.4, 29.5, "<b>Layar pengingat</b> langsung memblokir aktivitasmu, lengkap dengan <b>karakter video</b> pilihanmu sendiri!"],
  [29.86, 30.85, "Jam tugas tiba?"],
  [31.23, 34.3, "<b>Alarm layar penuh</b> tetap bunyi walau layar mati."],
  [34.58, 36.1, "Satu ketuk \u2014 <b>langsung mulai!</b>"],
  [36.52, 39.1, "Kerjakan pakai timer <b>Normal</b> atau <b>Pomodoro</b>"],
  [39.4, 40.3, "Begitu <b>tuntas,</b>"],
  [40.45, 45.95, "tugas <b>otomatis tercentang</b> dan aplikasi pengganggu bisa kamu pakai kembali"],
  [46.04, 47.4, "tanpa harus <b>kehilangan waktu</b> buat ngerjain tugas!"],
  [47.66, 48.6, "Serunya lagi:"],
  [48.74, 53.3, "kalau kamu <b>konsisten 30 hari</b> di Campaign, kamu bisa langsung dapat <b>Pro Access</b> \u2014"],
  [53.45, 54.3, "<b>gratis!</b>"],
  [54.7, 55.7, "<b>Hilangkan</b> distraksi"],
  [56.0, 57.75, "Waktunya <b>pegang kendali</b> lagi."],
  [58.0, 60.84, "<b>Download TrueHabit</b> sekarang di <b>Google Play Store!</b>"],
];
captionsNyala($("#captions"), CAPTIONS);

tl.fromTo(".progress-fill", { scaleX: 0 }, { scaleX: 1, duration: DURATION - 0.1, ease: "none" }, 0.05);
tl.set({}, {}, DURATION);

window.__timelines = window.__timelines || {};
window.__timelines["main"] = tl;
tl.seek(0, true);
hook3d.draw(0);
