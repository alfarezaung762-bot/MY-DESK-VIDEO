import { THREE, lerp, seg, smooth, easeOutBackSoft, easeOutQuart, easeInCubic, tapRecoil, lerpRect, screenToLocal, roundRect } from "./lib.js";
import { buildPhone, buildShield, buildTapCursor, buildAppTile } from "./props.js";
import { pickShot } from "./cam.js";

/* Helper: draw green "✓ AKTIF" pill over red IZINKAN button on real perm_top.jpg */
function drawAktifBadge(ctx, bx, by, bw, bh, cardRect) {
  // Subtle green card border override
  ctx.lineWidth = 4;
  ctx.strokeStyle = "#43A047";
  roundRect(ctx, cardRect.x + 2, cardRect.y + 2, cardRect.w - 4, cardRect.h - 4, 22);
  ctx.stroke();

  // Solid green AKTIF pill covering red IZINKAN button
  roundRect(ctx, bx, by, bw, bh, 18);
  ctx.fillStyle = "#43A047";
  ctx.fill();
  ctx.fillStyle = "#FFFFFF";
  ctx.font = '700 20px Fredoka, "Segoe UI", sans-serif';
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText("✓ AKTIF", bx + bw / 2, by + bh / 2 + 1);
}

/* BEAT 01 — Selamat datang di TrueHabit (0.00 - 8.46) */
export function makeBeat01({ screens, imgs, glowTex }) {
  const g = new THREE.Group();
  const shield = buildShield(imgs.logo, glowTex);
  shield.group.position.set(0, 0.15, 0.4);
  g.add(shield.group);

  const phone = buildPhone(screens.habitmuIdle);
  g.add(phone.group);

  const distA = buildAppTile("video", 0x334155);
  const distB = buildAppTile("social", 0x6366f1);
  const distC = buildAppTile("stream", 0x2563eb);
  distA.badge.visible = distB.badge.visible = distC.badge.visible = false;
  g.add(distA.group, distB.group, distC.group);

  const shots = [
    { t0: 0, t1: 2.35, posA: [0.22, 0.20, 6.6], posB: [0.0, 0.15, 6.0], lookA: [0, 0.15, 0], lookB: [0, 0.15, 0], fovA: 40, fovB: 39, ease: easeOutQuart },
    { t0: 2.35, t1: 8.5, posA: [0.0, 0.30, 9.4], posB: [-0.18, 0.34, 7.6], lookA: [0, 0.24, 0], lookB: [0, 0.30, 0], fovA: 40, fovB: 39, ease: easeOutQuart },
  ];

  return {
    id: "b1", start: 0, end: 8.46, group: g,
    update(lt) {
      const pShieldIn = easeOutBackSoft(seg(lt, 0.0, 0.72));
      const pShieldOut = easeInCubic(seg(lt, 1.85, 2.35));
      shield.group.visible = lt < 2.35;
      shield.group.scale.setScalar(lerp(0.36, 0.86, pShieldIn) * lerp(1.0, 0.25, pShieldOut));
      shield.group.rotation.y = Math.sin(lt * 1.4) * 0.16;
      shield.group.position.set(0, lerp(0.76, 3.4, pShieldOut) + Math.sin(lt * 2.0) * 0.04, 0.4);
      shield.glow.material.opacity = 0.52 * (1 - pShieldOut);

      const pPhone = easeOutQuart(seg(lt, 2.35, 3.15));
      phone.group.visible = lt >= 2.35;
      phone.group.scale.setScalar(lerp(0.84, 0.96, pPhone));
      phone.group.position.set(0, lerp(-3.2, -0.15, pPhone) + Math.sin(lt * 1.5) * 0.025, -0.05);
      phone.group.rotation.y = lerp(-0.18, 0.07 * Math.sin(lt * 0.7), smooth(seg(lt, 2.35, 4.2)));
      phone.setSpotlight(null);

      const sweep = easeInCubic(seg(lt, 4.5, 6.0));
      const appear = easeOutBackSoft(seg(lt, 3.1, 3.7));
      const vis = lt > 3.05 && sweep < 0.99;
      distA.group.visible = distB.group.visible = distC.group.visible = vis;
      distA.group.scale.setScalar(0.38 * appear * (1 - sweep * 0.35));
      distB.group.scale.setScalar(0.38 * appear * (1 - sweep * 0.35));
      distC.group.scale.setScalar(0.36 * appear * (1 - sweep * 0.35));
      distA.group.position.set(lerp(-1.08, -4.4, sweep), 0.78 + Math.sin(lt * 2.2) * 0.06 + sweep * 0.65, 0.55);
      distB.group.position.set(lerp(1.08, 4.5, sweep), 0.16 + Math.cos(lt * 1.9) * 0.06 + sweep * 0.5, 0.60);
      distC.group.position.set(lerp(-1.02, -4.2, sweep), -0.82 + Math.sin(lt * 2.4 + 1) * 0.06 - sweep * 0.35, 0.52);
      distA.group.rotation.z = lerp(-0.16, -0.78, sweep);
      distB.group.rotation.z = lerp(0.14, 0.85, sweep);
      distC.group.rotation.z = lerp(0.12, -0.68, sweep);
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* BEAT 02 — Langkah 1: Pastikan Semua Izin Aktif (8.46 - 16.73)
   LIVE clickable IZINKAN -> green ✓ AKTIF badges synced 1:1 with pop/tap SFX! */
export function makeBeat02({ screens }) {
  const g = new THREE.Group();
  const phone = buildPhone(screens.realPermTop);
  phone.group.position.set(0, -0.15, 0);
  g.add(phone.group);

  const cursor = buildTapCursor();
  g.add(cursor.group);

  const pBtn1 = screenToLocal(405, 633);
  const pBtn2 = screenToLocal(405, 903);
  const pSet  = screenToLocal(270, 240);
  const pWarn = screenToLocal(335, 114);

  const R_PERM1 = { x: 24, y: 540, w: 492, h: 164, r: 22 };
  const R_PERM2 = { x: 24, y: 742, w: 492, h: 288, r: 22 };
  const R_SET   = { x: 16, y: 184, w: 508, h: 112, r: 20 };
  const R_WARN  = { x: 303, y: 80, w: 64, h: 66, r: 33 };

  const shots = [
    // Hold cleanly on realPermTop while clicking Notifikasi & Aksesibilitas
    { t0: 0, t1: 0.45, posA: [-0.14, 0.08, 7.6], posB: [0.0, -0.05, 7.2], lookA: [0, 0.04, 0], lookB: [0, -0.08, 0], fovA: 40, fovB: 39, ease: easeOutQuart },
    { t0: 0.45, t1: 3.25, posA: [0.0, -0.05, 7.2], posB: [0.0, -0.18, 7.1], lookA: [0, -0.08, 0], lookB: [0, -0.22, 0], fovA: 39, fovB: 39 },
    // Real Pengaturan page -> highlight & tap Perizinan Aplikasi
    { t0: 3.25, t1: 3.70, posA: [0.0, -0.18, 7.1], posB: [0.0, 0.85, 6.8], lookA: [0, -0.22, 0], lookB: [0, 0.82, 0], fovA: 39, fovB: 39, ease: easeOutQuart },
    { t0: 3.70, t1: 5.05, posA: [0.0, 0.85, 6.8], posB: [-0.04, 0.88, 6.7], lookA: [0, 0.82, 0], lookB: [0, 0.84, 0], fovA: 39, fovB: 39 },
    // Fast 0.45s snap straight onto red "!" icon -> hold
    { t0: 5.05, t1: 5.50, posA: [-0.04, 0.88, 6.7], posB: [0.34, 1.38, 5.4], lookA: [0, 0.84, 0], lookB: [0.24, 1.44, 0], fovA: 39, fovB: 38, ease: easeOutQuart },
    { t0: 5.50, t1: 6.75, posA: [0.34, 1.38, 5.4], posB: [0.36, 1.40, 5.3], lookA: [0.24, 1.44, 0], lookB: [0.26, 1.45, 0], fovA: 38, fovB: 38 },
    // Fast snap to real Izin Alarm & Pengingat popup
    { t0: 6.75, t1: 7.20, posA: [0.36, 1.40, 5.3], posB: [0.0, 0.02, 7.1], lookA: [0.26, 1.45, 0], lookB: [0, -0.02, 0], fovA: 38, fovB: 39, ease: easeOutQuart },
    { t0: 7.20, t1: 8.5, posA: [0.0, 0.02, 7.1], posB: [0.04, 0.04, 7.0], lookA: [0, -0.02, 0], lookB: [0, -0.02, 0], fovA: 39, fovB: 39 },
  ];

  return {
    id: "b2", start: 8.46, end: 16.73, group: g,
    update(lt) {
      const pulse = 0.5 + 0.5 * Math.sin(lt * 7.2);
      const r1 = tapRecoil(seg(lt, 1.05, 1.40));
      const r2 = tapRecoil(seg(lt, 2.15, 2.50));
      const rs = tapRecoil(seg(lt, 4.25, 4.60));
      const r3 = tapRecoil(seg(lt, 6.20, 6.55));
      phone.group.scale.setScalar(0.98 * r1 * r2 * rs * r3);
      phone.group.position.set(0, -0.15 + Math.sin(lt * 1.3) * 0.015, 0);
      phone.group.rotation.y = Math.sin(lt * 0.5) * 0.04;

      const perm1Done = lt >= 1.14; // 9.60s == sfx-pop-b2-a!
      const perm2Done = lt >= 2.24; // 10.70s == sfx-pop-b2-b!

      if (lt < 3.25) {
        phone.setScreen(screens.realPermTop);
        const onFirst = lt < 1.55;
        const box = onFirst ? R_PERM1 : lerpRect(R_PERM1, R_PERM2, easeOutQuart(seg(lt, 1.55, 1.85)));
        phone.setSpotlight({
          ...box,
          color: (onFirst ? perm1Done : perm2Done) ? "#2E7D32" : "#EF5350",
          label: onFirst ? (perm1Done ? "Notifikasi Aktif ✓" : "1. Izinkan Notifikasi") : (perm2Done ? "Aksesibilitas Aktif ✓" : "2. Izinkan Aksesibilitas"),
          labelPos: "top",
          dim: 0.22,
          pulse,
          extraKey: `${perm1Done ? 1 : 0}${perm2Done ? 1 : 0}`,
          extraDraw: (ctx) => {
            if (perm1Done) drawAktifBadge(ctx, 322, 596, 166, 74, R_PERM1);
            if (perm2Done) drawAktifBadge(ctx, 322, 864, 166, 76, R_PERM2);
          },
        });
      } else if (lt < 5.05) {
        phone.setScreen(screens.realSettings);
        phone.setSpotlight({
          ...R_SET, color: "#FF8F00", label: "Buka Pengaturan", labelPos: "bottom", dim: 0.22, pulse,
        });
      } else if (lt < 6.75) {
        phone.setScreen(screens.realHomeWarn);
        phone.setSpotlight({
          ...R_WARN, color: "#EF5350", label: "Ketuk Ikon !", labelPos: "bottom", dim: 0.26, pulse,
        });
      } else {
        phone.setScreen(screens.realPermPopup);
        phone.setSpotlight({
          x: 50, y: 356, w: 440, h: 470, r: 30,
          color: "#FF8F00", label: "Izin Alarm & Pengingat", labelPos: "top", dim: 0.14, pulse,
        });
      }

      // Live tap cursor placed EXACTLY on the clicked buttons synced to pop/tap SFX!
      if (lt >= 0.85 && lt < 1.45) {
        cursor.group.visible = true;
        cursor.group.position.set(pBtn1.x, pBtn1.y - 0.15, 0.18);
        cursor.pulse(seg(lt, 1.04, 1.40));
      } else if (lt >= 1.95 && lt < 2.55) {
        cursor.group.visible = true;
        cursor.group.position.set(pBtn2.x, pBtn2.y - 0.15, 0.18);
        cursor.pulse(seg(lt, 2.14, 2.50));
      } else if (lt >= 4.10 && lt < 4.72) {
        cursor.group.visible = true;
        cursor.group.position.set(pSet.x, pSet.y - 0.15, 0.18);
        cursor.pulse(seg(lt, 4.25, 4.68));
      } else if (lt >= 6.00 && lt < 6.68) {
        cursor.group.visible = true;
        cursor.group.position.set(pWarn.x, pWarn.y - 0.15, 0.18);
        cursor.pulse(seg(lt, 6.24, 6.65));
      } else {
        cursor.group.visible = false;
      }
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* BEAT 03 — Langkah 2: Tugas Baru — FAST-SNAP CAMERA + CALIBRATED SPOTLIGHTS! (16.73 - 26.98) */
export function makeBeat03({ screens }) {
  const g = new THREE.Group();
  const phone = buildPhone(screens.realHomeWarn);
  phone.group.position.set(0, -0.15, 0);
  g.add(phone.group);

  const cursor = buildTapCursor();
  const fabPos = screenToLocal(388, 1060);
  cursor.group.position.set(fabPos.x, fabPos.y - 0.15, 0.18);
  g.add(cursor.group);

  const shots = [
    // 0.00-2.05: "Kedua, ketuk Tugas Baru." (fast snap + hold)
    { t0: 0, t1: 0.45, posA: [0.18, -0.95, 6.8], posB: [0.30, -1.48, 5.4], lookA: [0.16, -1.18, 0], lookB: [0.22, -1.58, 0], fovA: 40, fovB: 38, ease: easeOutQuart },
    { t0: 0.45, t1: 2.05, posA: [0.30, -1.48, 5.4], posB: [0.32, -1.50, 5.35], lookA: [0.22, -1.58, 0], lookB: [0.22, -1.60, 0], fovA: 38, fovB: 38 },
    // 2.05-3.25: "Isi nama,"
    { t0: 2.05, t1: 2.45, posA: [0.32, -1.50, 5.35], posB: [-0.08, 0.68, 5.8], lookA: [0.22, -1.60, 0], lookB: [0.0, 0.64, 0], fovA: 38, fovB: 39, ease: easeOutQuart },
    { t0: 2.45, t1: 3.25, posA: [-0.08, 0.68, 5.8], posB: [-0.06, 0.68, 5.75], lookA: [0.0, 0.64, 0], lookB: [0.0, 0.64, 0], fovA: 39, fovB: 39 },
    // 3.25-4.20: "jam,"
    { t0: 3.25, t1: 3.65, posA: [-0.06, 0.68, 5.75], posB: [-0.26, -0.88, 5.6], lookA: [0.0, 0.64, 0], lookB: [-0.22, -0.92, 0], fovA: 39, fovB: 39, ease: easeOutQuart },
    { t0: 3.65, t1: 4.20, posA: [-0.26, -0.88, 5.6], posB: [-0.24, -0.88, 5.55], lookA: [-0.22, -0.92, 0], lookB: [-0.20, -0.92, 0], fovA: 39, fovB: 39 },
    // 4.20-5.25: "hari,"
    { t0: 4.20, t1: 4.60, posA: [-0.24, -0.88, 5.55], posB: [0.08, 0.72, 5.8], lookA: [-0.20, -0.92, 0], lookB: [0.0, 0.66, 0], fovA: 39, fovB: 39, ease: easeOutQuart },
    { t0: 4.60, t1: 5.25, posA: [0.08, 0.72, 5.8], posB: [0.06, 0.72, 5.75], lookA: [0.0, 0.66, 0], lookB: [0.0, 0.66, 0], fovA: 39, fovB: 39 },
    // 5.25-6.45: "lalu pilih Normal"
    { t0: 5.25, t1: 5.65, posA: [0.06, 0.72, 5.75], posB: [-0.22, -0.05, 5.7], lookA: [0.0, 0.66, 0], lookB: [-0.18, -0.08, 0], fovA: 39, fovB: 39, ease: easeOutQuart },
    { t0: 5.65, t1: 6.45, posA: [-0.22, -0.05, 5.7], posB: [-0.20, -0.05, 5.65], lookA: [-0.18, -0.08, 0], lookB: [-0.16, -0.08, 0], fovA: 39, fovB: 39 },
    // 6.45-10.25: "atau Pomodoro 25 menit fokus dan 5 menit istirahat."
    { t0: 6.45, t1: 6.90, posA: [-0.20, -0.05, 5.65], posB: [0.10, -0.32, 6.2], lookA: [-0.16, -0.08, 0], lookB: [0.02, -0.34, 0], fovA: 39, fovB: 39, ease: easeOutQuart },
    { t0: 6.90, t1: 10.5, posA: [0.10, -0.32, 6.2], posB: [0.14, -0.34, 6.1], lookA: [0.02, -0.34, 0], lookB: [0.04, -0.34, 0], fovA: 39, fovB: 39 },
  ];

  const R_FAB = { x: 256, y: 1014, w: 264, h: 92, r: 46 };
  const R_NAME = { x: 26, y: 316, w: 488, h: 132, r: 20 };
  const R_TIME = { x: 24, y: 790, w: 288, h: 118, r: 20 };
  const R_DAYS = { x: 22, y: 310, w: 496, h: 132, r: 22 };
  const R_NORMAL = { x: 28, y: 536, w: 242, h: 78, r: 18 };
  const R_POMO = { x: 26, y: 536, w: 488, h: 240, r: 22 };

  return {
    id: "b3", start: 16.73, end: 26.98, group: g,
    update(lt) {
      const pulse = 0.5 + 0.5 * Math.sin(lt * 7.2);
      const recoil = tapRecoil(seg(lt, 1.12, 1.50));
      phone.group.scale.setScalar(0.98 * recoil);
      phone.group.position.set(0, -0.15 + Math.sin(lt * 1.2) * 0.015, 0);
      phone.group.rotation.y = Math.sin(lt * 0.5) * 0.04;

      if (lt < 2.05) {
        phone.setScreen(screens.realHomeWarn);
        phone.setSpotlight({ ...R_FAB, color: "#FF8F00", label: "Ketuk + Tugas Baru", labelPos: "top", dim: 0.28, pulse });
      } else if (lt < 3.25) {
        phone.setScreen(screens.realCreateTop);
        phone.setSpotlight({ ...R_NAME, color: "#FF8F00", label: "1. Isi Nama Tugas", labelPos: "top", dim: 0.28, pulse });
      } else if (lt < 4.20) {
        phone.setScreen(screens.realCreateTop);
        const box = lerpRect(R_NAME, R_TIME, easeOutQuart(seg(lt, 3.25, 3.55)));
        phone.setSpotlight({ ...box, color: "#FF8F00", label: "2. Atur Jam", labelPos: "top", dim: 0.28, pulse });
      } else if (lt < 5.25) {
        phone.setScreen(screens.realCreateBottom);
        phone.setSpotlight({ ...R_DAYS, color: "#FF8F00", label: "3. Pilih Hari", labelPos: "top", dim: 0.26, pulse });
      } else if (lt < 6.45) {
        phone.setScreen(screens.realCreateBottom);
        phone.setSpotlight({ ...R_NORMAL, color: "#FF8F00", label: "4. Mode Normal", labelPos: "top", dim: 0.28, pulse });
      } else {
        phone.setScreen(screens.realCreateBottom);
        const box = lerpRect(R_NORMAL, R_POMO, easeOutQuart(seg(lt, 6.45, 6.80)));
        phone.setSpotlight({ ...box, color: "#00897B", label: "5. Pomodoro 25m / 5m", labelPos: "bottom", dim: 0.26, pulse });
      }

      // Tap synced to sfx-tap-b3 at 17.95s (lt = 1.22s)
      cursor.group.visible = lt > 0.92 && lt < 1.65;
      cursor.pulse(seg(lt, 1.12, 1.60));
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* BEAT 04 — Kenali Feature Card di Habitmu (26.98 - 34.71) */
export function makeBeat04({ screens }) {
  const g = new THREE.Group();
  const phone = buildPhone(screens.habitmuIdle);
  phone.group.position.set(0, -0.15, 0);
  g.add(phone.group);

  const shots = [
    { t0: 0, t1: 0.45, posA: [-0.22, 1.05, 6.8], posB: [-0.14, 1.12, 6.0], lookA: [0, 1.12, 0], lookB: [0, 1.15, 0], fovA: 40, fovB: 39, ease: easeOutQuart },
    { t0: 0.45, t1: 2.80, posA: [-0.14, 1.12, 6.0], posB: [-0.10, 1.12, 5.95], lookA: [0, 1.15, 0], lookB: [0, 1.15, 0], fovA: 39, fovB: 39 },
    { t0: 2.80, t1: 3.25, posA: [-0.10, 1.12, 5.95], posB: [0.14, 1.02, 5.4], lookA: [0, 1.15, 0], lookB: [0.08, 1.02, 0], fovA: 39, fovB: 38, ease: easeOutQuart },
    { t0: 3.25, t1: 4.90, posA: [0.14, 1.02, 5.4], posB: [0.16, 1.02, 5.38], lookA: [0.08, 1.02, 0], lookB: [0.08, 1.02, 0], fovA: 38, fovB: 38 },
    { t0: 4.90, t1: 5.35, posA: [0.16, 1.02, 5.38], posB: [-0.14, -0.15, 6.6], lookA: [0.08, 1.02, 0], lookB: [0, -0.12, 0], fovA: 38, fovB: 39, ease: easeOutQuart },
    { t0: 5.35, t1: 8.0, posA: [-0.14, -0.15, 6.6], posB: [-0.10, -0.15, 6.55], lookA: [0, -0.12, 0], lookB: [0, -0.12, 0], fovA: 39, fovB: 39 },
  ];

  const R_STATUS = { x: 24, y: 148, w: 492, h: 144, r: 28 };
  const R_RESET = { x: 150, y: 236, w: 230, h: 40, r: 14 };
  const R_LIST = { x: 22, y: 342, w: 496, h: 456, r: 24 };

  return {
    id: "b4", start: 26.98, end: 34.71, group: g,
    update(lt) {
      const pulse = 0.5 + 0.5 * Math.sin(lt * 7.0);
      phone.group.scale.setScalar(0.98);
      phone.group.position.set(0, -0.15 + Math.sin(lt * 1.3) * 0.015, 0);
      phone.group.rotation.y = Math.sin(lt * 0.5) * 0.04;

      if (lt < 2.80) {
        phone.setSpotlight({ ...R_STATUS, color: "#FF8F00", label: "Progres Harian", labelPos: "bottom", dim: 0.24, pulse });
      } else if (lt < 4.90) {
        const box = lerpRect(R_STATUS, R_RESET, easeOutQuart(seg(lt, 2.80, 3.15)));
        phone.setSpotlight({ ...box, color: "#F57C00", label: "Hitung Mundur Reset", labelPos: "bottom", dim: 0.30, pulse });
      } else {
        const box = lerpRect(R_RESET, R_LIST, easeOutQuart(seg(lt, 4.90, 5.25)));
        phone.setSpotlight({ ...box, color: "#FF8F00", label: "Daftar Tugas Harian", labelPos: "top", dim: 0.22, pulse });
      }
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}
