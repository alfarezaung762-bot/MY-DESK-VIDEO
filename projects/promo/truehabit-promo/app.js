import { createHook3D } from "./hook3d.js";
import { createMotion } from "./kit/dom/motion.js";

/* TrueHabit — Video Promo 60 detik (Three.js 3D Hook + HyperFrames + GSAP, 720x1280 -> 1080x1920 @60fps) */
const DURATION = 60.84;
const tl = window.gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });
const $ = (s) => document.querySelector(s);
const world = $("#world");

/* Ensure Fredoka font is ready before generating 3D clock canvas texture */
try {
  await Promise.all([
    document.fonts.load("700 48px Fredoka"),
    document.fonts.load("800 24px Nunito"),
  ]);
  await document.fonts.ready;
} catch (_e) {}

const hook3d = createHook3D($("#hook-gl"));
const { E, IC, tile, pop, beat, H, phone, layerImg, tapAt, confetti, captions } = createMotion({ tl, world });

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

  const tasks = [
    ["Baca Buku", "06:17  \u2022  10m", "#FFA726", 832, -2],
    ["Merapikan Kamar", "19:17  \u2022  1m", "#FFA726", 886, 1.5],
    ["Membuat Konten Video", "15:18  \u2022  3j Pomodoro", "#EF5350", 940, -1],
    ["Lari Pagi 10 Putaran", "10:19  \u2022  1m", "#66BB6A", 994, 2],
  ];
  tasks.forEach(([t, m, c, y, rot], i) => {
    const card = E(b1, "div", "tcard", null, { top: y + "px" });
    E(card, "div", "bar", null, { background: c });
    E(card, "div", "cb");
    E(card, "div", "tt", t);
    E(card, "div", "mm", m);
    tl.fromTo(card, { autoAlpha: 0, y: 520, rotation: rot + 8 }, { autoAlpha: 1, y: 0, rotation: rot, duration: 0.5, ease: "back.out(1.5)" }, 5.3 + i * 0.48);
  });
  const bd = E(b1, "div", "badge-red", "4 TUGAS MENUMPUK!", { left: "360px", top: "1106px" });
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

/* ============================================================ BEAT 2: "JANGAN CUMA ANDALIN NIAT" */
const b2 = beat(8.1, 10.35);
{
  const n = E(b2, "div", "niat", "Jangan cuma<br>andalin <s>niat.<i style=\"position:absolute;left:-6px;right:-6px;top:52%;height:12px;background:#ef5350;border-radius:6px;transform-origin:left center;\"></i></s>");
  pop(n, 8.27, null, { y: 40, s: 0.8, d: 0.55 });
  gsap.set(n.querySelector("s i"), { scaleX: 0 });
  tl.to(n.querySelector("s i"), { scaleX: 1, duration: 0.35, ease: "power3.out" }, 9.15);
}

/* ============================================================ FLASH + BEAT 3: BRAND REVEAL */
tl.fromTo("#flash", { opacity: 0 }, { opacity: 1, duration: 0.08, ease: "none" }, 10.12);
tl.to("#flash", { opacity: 0, duration: 0.45, ease: "power2.out" }, 10.22);
tl.to("#bgdark1", { autoAlpha: 0, duration: 0.05, ease: "none" }, 10.2);

const b3 = beat(10.2, 16.5);
{
  const logo = E(b3, "img", "logo-tile", null, { left: "260px", top: "330px", width: "200px", height: "200px" });
  logo.src = "assets/images/logo_icon.png";
  const wm = E(b3, "div", "wordmark", "True<span>Habit</span>", { top: "566px" });
  tl.fromTo(logo, { autoAlpha: 0, scale: 0.3, rotation: -14 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.7, ease: "back.out(1.8)" }, 10.28);
  tl.fromTo(wm, { autoAlpha: 0, y: 30 }, { autoAlpha: 1, y: 0, duration: 0.5 }, 10.55);
  tl.to(wm, { autoAlpha: 0, duration: 0.2, ease: "power2.in" }, 11.7);
  tl.to(logo, { x: -190, y: -340, scale: 0.42, rotation: 0, duration: 0.6, ease: "power3.inOut" }, 11.84);
  const wm2 = E(b3, "div", "wordmark", "True<span>Habit</span>", { top: "62px", left: "232px", textAlign: "left", fontSize: "62px", right: "auto" });
  tl.fromTo(wm2, { autoAlpha: 0, x: -20 }, { autoAlpha: 1, x: 0, duration: 0.4 }, 12.3);

  const p = phone(b3, 162, 262, false);
  layerImg(p.ps, "assets/images/real/home_list.jpg");
  tl.fromTo(p.ph, { autoAlpha: 0, y: 560 }, { autoAlpha: 1, y: 0, duration: 0.7, ease: "back.out(1.2)" }, 11.95);
  tl.to(p.ph, { autoAlpha: 0, y: 560, duration: 0.3, ease: "power2.in" }, 16.15);

  const c1 = E(b3, "div", "chip", "Kurangi distraksi", { left: "360px", top: "172px" });
  const c2 = E(b3, "div", "chip green", "Tugas utama selesai \u2713", { left: "360px", top: "172px" });
  gsap.set([c1, c2], { xPercent: -50 });
  pop(c1, 12.4, 14.62, { y: 16, s: 0.7, d: 0.45 });
  pop(c2, 14.7, 16.3, { y: 16, s: 0.7, d: 0.45 });

  const sw = [
    ["video", 22, 440, 104, 13.2, -420],
    ["social", 594, 590, 100, 13.75, 420],
    ["stream", 30, 740, 96, 14.2, -420],
  ];
  sw.forEach(([k, x, y, s, t, fx], i) => {
    const t_ = tile(b3, k, x, y, s);
    tl.fromTo(t_, { autoAlpha: 0, scale: 0.3 }, { autoAlpha: 1, scale: 1, duration: 0.45, ease: "back.out(1.8)" }, 12.5 + i * 0.12);
    const ring = t_.querySelector(".lockring");
    const badge = t_.querySelector(".lockbadge");
    tl.fromTo(ring, { autoAlpha: 0, scale: 1.4 }, { autoAlpha: 1, scale: 1, duration: 0.25 }, t);
    tl.fromTo(badge, { autoAlpha: 0, scale: 0.3 }, { autoAlpha: 1, scale: 1, duration: 0.25, ease: "back.out(2)" }, t);
    tl.to(t_, { x: fx, y: -80, rotation: fx > 0 ? 40 : -40, scale: 0.3, autoAlpha: 0, duration: 0.45, ease: "power2.in" }, t + 0.35);
  });

  const ok = E(b3, "div", null, IC.check, { position: "absolute", left: "275px", top: "560px", width: "170px", height: "170px", borderRadius: "50%", background: "#43a047", boxShadow: "0 14px 30px rgba(0,0,0,.3)" });
  ok.firstChild.setAttribute("style", "position:absolute;left:30px;top:30px;width:110px;height:110px");
  tl.fromTo(ok, { autoAlpha: 0, scale: 0.2 }, { autoAlpha: 1, scale: 1, duration: 0.5, ease: "back.out(2)" }, 14.72);
  tl.to(ok, { autoAlpha: 0, scale: 0.8, duration: 0.3 }, 15.85);
}

/* ============================================================ BEAT 4: PILIHAN MODE */
const b4 = beat(16.4, 23.3);
{
  const h = H(b4, "Hilangkan gangguan<br>atau <em class=\"teal\">atur batas?</em>", 62, { size: 52 });
  pop(h, 16.7, null);
  const a = E(b4, "div", "mode a", '<div class="ic">' + IC.lock + '</div><div class="mt">Blokir Langsung</div><div class="ms">Hilangkan gangguan sampai tugas selesai.</div>', { top: "216px" });
  const b = E(b4, "div", "mode b", '<div class="ic">' + IC.timer + '</div><div class="mt">Batas Pemakaian</div><div class="ms">Atur jatah waktu sampai tugas selesai.</div>', { top: "462px" });
  tl.fromTo(a, { autoAlpha: 0, x: -700 }, { autoAlpha: 1, x: 0, duration: 0.6, ease: "power3.out" }, 16.9);
  tl.fromTo(b, { autoAlpha: 0, x: 700 }, { autoAlpha: 1, x: 0, duration: 0.6, ease: "power3.out" }, 18.45);

  // Habitmu Task Card ("BELUM SELESAI" -> "Belajar Bahasa Inggris 10 menit")
  const cw = E(b4, "div", "cropwin", null, { top: "768px", height: "270px" });
  const ci = E(cw, "img");
  ci.src = "assets/images/real/home_active.jpg";
  Object.assign(ci.style, { width: "676px", height: "1502px", left: "-28px", top: "-445px" });
  tl.fromTo(cw, { autoAlpha: 0, y: 160 }, { autoAlpha: 1, y: 0, duration: 0.6, ease: "back.out(1.3)" }, 19.7);

  const pill = E(b4, "div", "chip", "PILIHAN ADA DI TANGANMU", { left: "360px", top: "708px" });
  gsap.set(pill, { xPercent: -50 });
  pop(pill, 21.2, null, { y: 14, s: 0.6, d: 0.45 });
  tl.fromTo(a, { scale: 1 }, { scale: 1.04, duration: 0.18, yoyo: true, repeat: 1, ease: "power1.inOut" }, 21.2);
  tl.fromTo(b, { scale: 1 }, { scale: 1.04, duration: 0.18, yoyo: true, repeat: 1, ease: "power1.inOut" }, 21.3);
  tapAt(b4, 360, 331, 22.05);
  tapAt(b4, 360, 577, 22.5);
}

/* ============================================================ BEAT 5: LAYAR PENGINGAT (gelap) */
tl.fromTo("#bgdark2", { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.3, ease: "none" }, 22.9);
tl.to("#bgdark2", { autoAlpha: 0, duration: 0.05, ease: "none" }, 31.2);

const b5 = beat(23.1, 29.95);
{
  const h1 = H(b5, "Tergoda <em>buka?</em>", 100, { light: true, size: 76 });
  pop(h1, 23.16, 24.35);
  const bt = tile(b5, "video", 235, 470, 250);
  tl.fromTo(bt, { autoAlpha: 0, scale: 0.3, rotation: -12 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.8)" }, 23.25);
  tl.to(bt, { scale: 0.9, duration: 0.1, ease: "power2.in" }, 23.68);
  tl.to(bt, { scale: 1, duration: 0.15 }, 23.8);
  tl.to(bt, { scale: 1.7, autoAlpha: 0, duration: 0.3, ease: "power2.in" }, 24.35);
  tapAt(b5, 360, 595, 23.75);

  const h2 = H(b5, "Layar pengingat<br><em>langsung muncul</em>", 62, { light: true, size: 50 });
  const h3 = H(b5, "Karakter video<br><em>pilihanmu sendiri</em>", 62, { light: true, size: 50 });
  pop(h2, 24.45, 27.0);
  pop(h3, 27.1, 29.7);

  const A = phone(b5, 162, 250, true);
  A.ps.innerHTML =
    '<div class="bo"><div class="card"><div class="crest">' + IC.lock + '</div>' +
    '<div class="t">Akses ke Video Pendek Dikunci</div>' +
    '<div class="s">Mode Fokus TrueHabit sedang berjalan.</div>' +
    '<div class="vid"><img class="c1" src="assets/images/char_video_8.png" alt="" /><img class="c2" src="assets/images/char_video_1.png" alt="" /><span class="pill">\u25B6 ANIMASI</span></div>' +
    '<div class="todo">Selesaikan dulu: Baca Buku, Merapikan Kamar<br>(+2 lainnya)</div>' +
    '<div class="btn1">Tutup</div><div class="btn2">Kerjakan Tugas</div></div></div>';
  gsap.set(A.ps.querySelector(".c2"), { autoAlpha: 0 });
  tl.fromTo(A.ph, { autoAlpha: 0, scale: 0.5, y: 80 }, { autoAlpha: 1, scale: 1, y: 0, duration: 0.55, ease: "back.out(1.7)" }, 24.45);
  tl.to(A.ph, { x: -176, scale: 0.8, duration: 0.6, ease: "power3.inOut" }, 27.05);
  tl.to(A.ps.querySelector(".c2"), { autoAlpha: 1, duration: 0.3 }, 28.0);

  const B = phone(b5, 162, 250, false);
  layerImg(B.ps, "assets/images/real/char_gallery.jpg");
  tl.fromTo(B.ph, { autoAlpha: 0, x: 700, scale: 0.8 }, { autoAlpha: 1, x: 176, scale: 0.8, duration: 0.7, ease: "power3.out" }, 27.1);
  const cB = E(b5, "div", "chip teal", "Pilih karakter video", { left: "540px", top: "1060px", fontSize: "24px" });
  gsap.set(cB, { xPercent: -50 });
  pop(cB, 27.8, 29.7, { y: 14, s: 0.7, d: 0.4 });
}

/* ============================================================ BEAT 6: ALARM -> TIMER -> SELESAI */
const b6 = beat(29.8, 40.7);
{
  const h1 = H(b6, "Jam tugas <em>tiba?</em>", 100, { light: true, size: 70 });
  pop(h1, 29.86, 31.0);
  const P = phone(b6, 162, 262, true);
  const lk = E(P.ps, "div", "lk layer", '<div class="tm">09:41</div><div class="tx">Layar Terkunci</div>');
  const al = E(P.ps, "div", "al layer",
    '<div class="sm">T U G A S &nbsp; H A R I &nbsp; I N I</div><div class="ti">Belajar Bahasa Inggris</div><div class="ch">Waktunya fokus</div>' +
    '<div class="bell"><i class="c1"></i><i class="c2"></i>' + IC.bell + '</div><div class="go">KERJAKAN SEKARANG</div><div class="sn">Tunda 5 Menit</div>');
  const tr = layerImg(P.ps, "assets/images/real/timer_run.jpg");
  const td = layerImg(P.ps, "assets/images/real/timer_done.jpg");
  gsap.set([al, tr, td], { autoAlpha: 0 });
  tl.fromTo(P.ph, { autoAlpha: 0, y: 500 }, { autoAlpha: 1, y: 0, duration: 0.65, ease: "back.out(1.2)" }, 29.9);

  tl.fromTo("#flash", { opacity: 0 }, { opacity: 0.9, duration: 0.07, ease: "none", immediateRender: false }, 31.15);
  tl.to("#flash", { opacity: 0, duration: 0.5, ease: "power2.out" }, 31.22);
  tl.to(lk, { autoAlpha: 0, duration: 0.05, ease: "none" }, 31.22);
  tl.fromTo(al, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.05, ease: "none" }, 31.22);
  const bell = al.querySelector(".bell svg");
  gsap.set(bell, { transformOrigin: "50% 12%" });
  tl.fromTo(bell, { rotation: -14 }, { rotation: 14, duration: 0.09, yoyo: true, repeat: 40, ease: "none" }, 31.25);
  tl.to(bell, { rotation: 0, duration: 0.1 }, 35.0);
  tl.fromTo(P.ph, { x: 0 }, { x: 6, duration: 0.05, yoyo: true, repeat: 17, ease: "none" }, 31.3);

  const h2 = H(b6, "Alarm layar penuh<br><em>tetap bunyi!</em>", 62, { size: 54 });
  const h3 = H(b6, "Satu ketuk,<br><em>langsung mulai!</em>", 62, { size: 54 });
  pop(h2, 31.23, 34.45);
  pop(h3, 34.58, 36.45);
  tapAt(b6, 360, 889, 35.1);
  tl.to(al, { autoAlpha: 0, duration: 0.25, ease: "none" }, 35.4);
  tl.fromTo(tr, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.25, ease: "none" }, 35.4);
  tl.fromTo(P.ph, { scale: 1 }, { scale: 1.04, duration: 0.15, yoyo: true, repeat: 1, ease: "power1.inOut" }, 35.4);

  const h4 = H(b6, "Normal atau<br><em class=\"teal\">Pomodoro</em>", 62, { size: 54 });
  pop(h4, 36.52, 39.2);
  const cN = E(b6, "div", "chip", "Normal", { left: "110px", top: "610px", fontSize: "26px" });
  const cP = E(b6, "div", "chip teal", "Pomodoro 25 / 5", { left: "560px", top: "820px", fontSize: "24px" });
  gsap.set([cN, cP], { xPercent: -50 });
  pop(cN, 37.3, 39.3, { y: 16, s: 0.6, d: 0.45 });
  pop(cP, 38.0, 39.3, { y: 16, s: 0.6, d: 0.45 });

  tl.to(tr, { autoAlpha: 0, duration: 0.2, ease: "none" }, 39.4);
  tl.fromTo(td, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.2, ease: "none" }, 39.4);
  const h5 = H(b6, "Begitu <em class=\"green\">tuntas\u2026</em>", 100, { size: 66 });
  pop(h5, 39.4, 40.7, { d: 0.4 });
  confetti(b6, 360, 640, 39.5, 34, 11);
  tl.to(P.ph, { autoAlpha: 0, y: 500, duration: 0.35, ease: "power2.in" }, 40.4);
}

/* ============================================================ BEAT 7: TERCENTANG & TERBUKA */
const b7 = beat(40.4, 47.75);
{
  const h1 = H(b7, "Tugas <em class=\"green\">otomatis<br>tercentang</em>", 58, { size: 54 });
  const h2 = H(b7, "Aplikasi pengganggu<br><em class=\"green\">terbuka lagi</em>", 62, { size: 52 });
  const h3 = H(b7, "Tanpa kehilangan<br><em class=\"green\">waktu</em>", 62, { size: 56 });
  pop(h1, 40.5, 43.1);
  pop(h2, 43.2, 46.0);
  pop(h3, 46.04, 47.5);

  const cw = E(b7, "div", "cropwin", null, { top: "300px", height: "167px" });
  const ci = E(cw, "img");
  ci.src = "assets/images/real/home_active.jpg";
  Object.assign(ci.style, { width: "676px", height: "1503px", left: "-28px", top: "-819px" });
  pop(cw, 40.6, null, { y: 50, s: 0.85, d: 0.55 });
  const ring = E(b7, "div", null, null, { position: "absolute", left: "92px", top: "347px", width: "56px", height: "56px", borderRadius: "50%", border: "6px solid #43a047", boxShadow: "0 0 18px rgba(67,160,71,.7)" });
  gsap.set(ring, { autoAlpha: 0 });
  tl.fromTo(ring, { autoAlpha: 0, scale: 0.6 }, { autoAlpha: 1, scale: 1.25, duration: 0.45, yoyo: true, repeat: 3, ease: "sine.inOut" }, 41.1);
  tl.to(ring, { autoAlpha: 0, duration: 0.2 }, 43.0);
  const chk = E(b7, "div", "chip green", "\u2713 Otomatis tercentang", { left: "360px", top: "500px" });
  gsap.set(chk, { xPercent: -50 });
  pop(chk, 41.5, null, { y: 16, s: 0.6, d: 0.45 });

  const pl = E(b7, "div", null, '<svg viewBox="0 0 100 100" width="200" height="200"><g class="shk"><path d="M32 46V32a18 18 0 0 1 36 0v14" fill="none" stroke="#8da0ac" stroke-width="10" stroke-linecap="round"/></g><rect x="20" y="46" width="60" height="44" rx="12" class="body" fill="#ff9800"/><circle cx="50" cy="66" r="6" fill="#fff"/></svg>', { position: "absolute", left: "260px", top: "570px", width: "200px", height: "200px" });
  tl.fromTo(pl, { autoAlpha: 0, scale: 0.4 }, { autoAlpha: 1, scale: 1, duration: 0.5, ease: "back.out(1.8)" }, 43.15);
  const shk = pl.querySelector(".shk");
  tl.to(shk, { svgOrigin: "68 46", rotation: 38, y: -6, duration: 0.45, ease: "back.out(1.6)" }, 43.45);
  tl.to(pl.querySelector(".body"), { attr: { fill: "#43a047" }, duration: 0.3 }, 43.5);

  [["video", 130], ["social", 306], ["stream", 482]].forEach(([k, x], i) => {
    const t_ = tile(b7, k, x, 820, 108);
    tl.fromTo(t_, { autoAlpha: 0, scale: 0.3, y: 40 }, { autoAlpha: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.8)" }, 44.28 + i * 0.32);
    tl.fromTo(t_.querySelector(".okbadge"), { autoAlpha: 0, scale: 0.3 }, { autoAlpha: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, 44.5 + i * 0.32);
  });
  const c2 = E(b7, "div", "chip green", "Tugas beres \u2022 waktu aman \u2713", { left: "360px", top: "990px" });
  gsap.set(c2, { xPercent: -50 });
  pop(c2, 46.1, 47.5, { y: 16, s: 0.6, d: 0.45 });
}

/* ============================================================ BEAT 8: CAMPAIGN */
const b8 = beat(47.55, 54.8);
{
  const h1 = H(b8, "Serunya lagi:", 90, { size: 70 });
  const h2 = H(b8, "Konsisten <em>30 hari</em>", 70, { size: 58 });
  const h3 = H(b8, "Dapat <em>Pro Access</em>", 70, { size: 58 });
  pop(h1, 47.66, 48.7);
  pop(h2, 48.74, 51.2);
  pop(h3, 51.32, 54.7);

  const medal = E(b8, "img", null, null, { position: "absolute", left: "210px", top: "190px", width: "300px", height: "300px", objectFit: "contain" });
  medal.src = "assets/images/badge_streak_30.png";
  tl.fromTo(medal, { autoAlpha: 0, scaleX: 0.05, scaleY: 0.9 }, { autoAlpha: 1, scaleX: 1, scaleY: 1, duration: 0.7, ease: "back.out(1.5)" }, 47.8);
  tl.to(medal, { y: -10, duration: 0.9, yoyo: true, repeat: 6, ease: "sine.inOut" }, 48.6);

  const days = [["1", 48.9, 49.25], ["5", 49.25, 49.6], ["10", 49.6, 49.95], ["15", 49.95, 50.3], ["20", 50.3, 50.65], ["25", 50.65, 51.0], ["30", 51.0, null]];
  const cwrap = E(b8, "div", "cnt", null, { top: "520px" });
  days.forEach(([d, a, b], i) => {
    const e = E(b8, "div", "cnt", "Hari ke-<b>" + d + "</b> dari 30", { top: "520px" });
    if (i === 0) {
      gsap.set(e, { autoAlpha: 0 });
      tl.fromTo(e, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.05, ease: "none" }, 48.85);
      tl.to(e, { autoAlpha: 0, duration: 0.05, ease: "none" }, b);
    } else {
      tl.fromTo(e, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.05, ease: "none" }, a);
      if (b != null) tl.to(e, { autoAlpha: 0, duration: 0.05, ease: "none" }, b);
    }
  });
  cwrap.remove();
  const pb = E(b8, "div", "pbar", "<i></i>", { top: "592px" });
  tl.fromTo(pb, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.2 }, 48.8);
  tl.fromTo(pb.firstChild, { scaleX: 0.03 }, { scaleX: 1, duration: 2.3, ease: "none" }, 48.9);

  const cw = E(b8, "div", "cropwin", null, { top: "690px", height: "300px" });
  const ci = E(cw, "img");
  ci.src = "assets/images/real/campaign_30d.jpg";
  Object.assign(ci.style, { width: "676px", height: "1503px", left: "-28px", top: "-733px" });
  tl.fromTo(cw, { autoAlpha: 0, y: 200 }, { autoAlpha: 1, y: 0, duration: 0.6, ease: "back.out(1.3)" }, 51.3);

  const st = E(b8, "div", "stamp", "GRATIS!", { left: "295px", top: "825px", fontSize: "66px" });
  gsap.set(st, { rotation: -8 });
  tl.fromTo(st, { autoAlpha: 0, scale: 2.6, rotation: -20 }, { autoAlpha: 1, scale: 1, rotation: -8, duration: 0.35, ease: "back.out(1.2)" }, 53.45);
  confetti(b8, 480, 830, 53.55, 30, 23);
}

/* ============================================================ BEAT 9: PENUTUP */
const b9 = beat(54.6, 60.84, false, true);
{
  const hA = H(b9, "Hilangkan<br><em>distraksi.</em>", 400, { size: 104 });
  pop(hA, 54.7, 55.95, { y: 40, s: 0.8 });
  [["video", 60, 250, 110, -500, 1], ["social", 560, 280, 104, 500, 1], ["stream", 300, 880, 100, 0, 700]].forEach(([k, x, y, s, fx, fy], i) => {
    const t_ = tile(b9, k, x, y, s);
    tl.fromTo(t_, { autoAlpha: 0, scale: 0.5 }, { autoAlpha: 1, scale: 1, duration: 0.3, ease: "back.out(1.8)" }, 54.7 + i * 0.05);
    tl.to(t_, { x: fx, y: fy === 1 ? -200 : 500, rotation: fx > 0 ? 50 : -50, autoAlpha: 0, scale: 0.4, duration: 0.5, ease: "power2.in" }, 55.2 + i * 0.1);
  });
  const hB = H(b9, "Waktunya<br>pegang kendali<br><em>lagi.</em>", 330, { size: 82 });
  pop(hB, 56.0, 57.85, { y: 40, s: 0.8 });

  const lg = E(b9, "img", "logo-tile", null, { left: "245px", top: "170px", width: "230px", height: "230px" });
  lg.src = "assets/images/logo_icon.png";
  tl.fromTo(lg, { autoAlpha: 0, scale: 0.3, rotation: -14 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.7, ease: "back.out(1.8)" }, 57.95);
  const wm = E(b9, "div", "wordmark", "True<span>Habit</span>", { top: "440px", fontSize: "100px" });
  tl.fromTo(wm, { autoAlpha: 0, y: 30 }, { autoAlpha: 1, y: 0, duration: 0.5 }, 58.2);
  const gp = E(b9, "div", "gp", IC.play + "Download di Google Play", { left: "360px", top: "600px" });
  gsap.set(gp, { xPercent: -50 });
  tl.fromTo(gp, { autoAlpha: 0, scale: 0.5, y: 30 }, { autoAlpha: 1, scale: 1, y: 0, duration: 0.55, ease: "back.out(1.9)" }, 58.4);
  tl.fromTo(gp, { scale: 1 }, { scale: 1.05, duration: 0.42, yoyo: true, repeat: 3, ease: "sine.inOut" }, 59.0);
  const sub = E(b9, "div", null, "Versi Akses Awal tersedia sekarang", { position: "absolute", left: "0", right: "0", top: "730px", textAlign: "center", font: "800 28px Nunito, sans-serif", color: "#4a3728" });
  const tg = E(b9, "div", null, "Small Things Make a Big Change", { position: "absolute", left: "0", right: "0", top: "782px", textAlign: "center", font: "700 24px Nunito, sans-serif", letterSpacing: "0.5px", color: "#6e5d52" });
  tl.fromTo(sub, { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.45 }, 58.7);
  tl.fromTo(tg, { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.45 }, 58.9);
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
  [31.23, 34.3, "<b>Alarm layar penuh</b> tetap bunyi walau HP mati."],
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
captions($("#captions"), CAPTIONS);

tl.fromTo(".progress-fill", { scaleX: 0 }, { scaleX: 1, duration: DURATION - 0.1, ease: "none" }, 0.05);
tl.set({}, {}, DURATION);

window.__timelines = window.__timelines || {};
window.__timelines["main"] = tl;
tl.seek(0, true);
hook3d.draw(0);
