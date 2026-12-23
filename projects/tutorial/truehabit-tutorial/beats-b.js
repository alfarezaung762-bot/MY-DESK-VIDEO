import { THREE, lerp, seg, smooth, easeOutBackSoft, easeOutQuart, easeInOutSine, tapRecoil, lerpRect, screenToLocal, roundRect } from "./lib.js";
import { buildPhone, buildBell3D, buildTapCursor } from "./props.js";
import { pickShot } from "./cam.js";

/* BEAT 05 — Langkah 3: Ketuk BLOKIR & Pilih Mode (34.71 - 45.63)
   Calibrated BLOKIR + FAST 0.50s camera snaps into Blokir Langsung / Batas Pemakaian! */
export function makeBeat05({ screens }) {
  const g = new THREE.Group();
  const phone = buildPhone(screens.realHomeWarn);
  phone.group.position.set(0, -0.15, 0);
  g.add(phone.group);

  const cursor = buildTapCursor();
  const bPos = screenToLocal(443, 113);
  cursor.group.position.set(bPos.x, bPos.y - 0.15, 0.18);
  g.add(cursor.group);

  const shots = [
    // 0.00-1.55: "Ketiga, ketuk Blokir." (fast snap + hold)
    { t0: 0, t1: 0.45, posA: [0.22, 1.15, 6.8], posB: [0.44, 1.38, 5.4], lookA: [0.26, 1.30, 0], lookB: [0.36, 1.44, 0], fovA: 40, fovB: 38, ease: easeOutQuart },
    { t0: 0.45, t1: 1.55, posA: [0.44, 1.38, 5.4], posB: [0.46, 1.40, 5.35], lookA: [0.36, 1.44, 0], lookB: [0.38, 1.45, 0], fovA: 38, fovB: 38 },
    // 1.55-6.00: FAST 0.50s snap straight to Blokir Langsung -> HOLD steady!
    { t0: 1.55, t1: 2.05, posA: [0.46, 1.40, 5.35], posB: [-0.14, 0.28, 6.5], lookA: [0.38, 1.45, 0], lookB: [0, 0.26, 0], fovA: 38, fovB: 39, ease: easeOutQuart },
    { t0: 2.05, t1: 6.00, posA: [-0.14, 0.28, 6.5], posB: [-0.08, 0.26, 6.45], lookA: [0, 0.26, 0], lookB: [0, 0.24, 0], fovA: 39, fovB: 39 },
    // 6.00-10.92: FAST 0.50s snap down to Batas Pemakaian -> HOLD steady!
    { t0: 6.00, t1: 6.50, posA: [-0.08, 0.26, 6.45], posB: [0.14, -0.36, 6.5], lookA: [0, 0.24, 0], lookB: [0, -0.34, 0], fovA: 39, fovB: 39, ease: easeOutQuart },
    { t0: 6.50, t1: 11.2, posA: [0.14, -0.36, 6.5], posB: [0.10, -0.36, 6.45], lookA: [0, -0.34, 0], lookB: [0, -0.34, 0], fovA: 39, fovB: 39 },
  ];

  const R_BLOKIR = { x: 372, y: 80, w: 142, h: 66, r: 33 };
  const R_DIRECT = { x: 56, y: 398, w: 428, h: 182, r: 24 };
  const R_LIMIT  = { x: 56, y: 600, w: 428, h: 182, r: 24 };

  return {
    id: "b5", start: 34.71, end: 45.63, group: g,
    update(lt) {
      const pulse = 0.5 + 0.5 * Math.sin(lt * 7.2);
      const recoil = tapRecoil(seg(lt, 1.09, 1.48));
      phone.group.scale.setScalar(0.98 * recoil);
      phone.group.position.set(0, -0.15 + Math.sin(lt * 1.3) * 0.015, 0);
      phone.group.rotation.y = Math.sin(lt * 0.45) * 0.04;

      if (lt < 1.55) {
        phone.setScreen(screens.realHomeWarn);
        phone.setSpotlight({ ...R_BLOKIR, color: "#FF8F00", label: "Ketuk BLOKIR", labelPos: "bottom", dim: 0.28, pulse });
      } else if (lt < 6.00) {
        phone.setScreen(screens.blockerModes);
        // labelPos: "bottom" so "Pilih Mode" title at top of dialog is NEVER covered!
        phone.setSpotlight({ ...R_DIRECT, color: "#FF8F00", label: "Blokir Langsung", labelPos: "bottom", dim: 0.22, pulse });
      } else {
        phone.setScreen(screens.blockerModes);
        const box = lerpRect(R_DIRECT, R_LIMIT, easeOutQuart(seg(lt, 6.00, 6.40)));
        phone.setSpotlight({ ...box, color: "#00897B", label: "Batas Pemakaian", labelPos: "bottom", dim: 0.22, pulse });
      }

      // Tap synced to sfx-tap-b5 at 35.90s (lt = 1.19s)
      cursor.group.visible = lt > 0.88 && lt < 1.52;
      cursor.pulse(seg(lt, 1.08, 1.50));
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* BEAT 06 — Pilih Aplikasi Pengganggu & Tugas Pembuka Kunci (45.63 - 50.71)
   LIVE interactive checking 0 -> 1 -> 2 -> 3 synced to 3 pop SFX! ZERO IG logo! */
export function makeBeat06({ screens }) {
  const g = new THREE.Group();
  const phone = buildPhone(screens.selectApps0);
  phone.group.position.set(0, -0.15, 0);
  g.add(phone.group);

  const cursor = buildTapCursor();
  g.add(cursor.group);

  const chk1 = screenToLocal(469, 423);
  const chk2 = screenToLocal(469, 519);
  const chk3 = screenToLocal(469, 615);
  const keyCard = screenToLocal(270, 644);
  const bacaChk = screenToLocal(438, 837);

  const shots = [
    // 0.00-2.40: "Centang aplikasi pengganggu,"
    { t0: 0, t1: 0.40, posA: [-0.20, 0.25, 7.2], posB: [0.0, 0.14, 6.6], lookA: [0, 0.18, 0], lookB: [0, 0.12, 0], fovA: 40, fovB: 39, ease: easeOutQuart },
    { t0: 0.40, t1: 2.40, posA: [0.0, 0.14, 6.6], posB: [0.04, 0.10, 6.55], lookA: [0, 0.12, 0], lookB: [0, 0.10, 0], fovA: 39, fovB: 39 },
    // 2.40-3.45: "...lalu tentukan" -> Syarat Pembuka Kunci card
    { t0: 2.40, t1: 2.80, posA: [0.04, 0.10, 6.55], posB: [0.08, -0.26, 6.1], lookA: [0, 0.10, 0], lookB: [0, -0.26, 0], fovA: 39, fovB: 39, ease: easeOutQuart },
    { t0: 2.80, t1: 3.45, posA: [0.08, -0.26, 6.1], posB: [0.10, -0.26, 6.05], lookA: [0, -0.26, 0], lookB: [0, -0.26, 0], fovA: 39, fovB: 39 },
    // 3.45-5.08: "...tugas mana yang menjadi kunci pembukanya." -> REAL Pilih Tugas Pengunci bottom sheet!
    { t0: 3.45, t1: 3.80, posA: [0.10, -0.26, 6.05], posB: [0.0, -0.58, 6.3], lookA: [0, -0.26, 0], lookB: [0, -0.60, 0], fovA: 39, fovB: 39, ease: easeOutQuart },
    { t0: 3.80, t1: 5.20, posA: [0.0, -0.58, 6.3], posB: [0.02, -0.60, 6.25], lookA: [0, -0.60, 0], lookB: [0, -0.60, 0], fovA: 39, fovB: 39 },
  ];

  return {
    id: "b6", start: 45.63, end: 50.71, group: g,
    update(lt) {
      const pulse = 0.5 + 0.5 * Math.sin(lt * 7.2);
      const rc1 = tapRecoil(seg(lt, 0.88, 1.12));
      const rc2 = tapRecoil(seg(lt, 1.28, 1.52));
      const rc3 = tapRecoil(seg(lt, 1.68, 1.92));
      const rcK = tapRecoil(seg(lt, 3.05, 3.35));
      const rcB = tapRecoil(seg(lt, 4.15, 4.45));
      phone.group.scale.setScalar(0.98 * rc1 * rc2 * rc3 * rcK * rcB);
      phone.group.position.set(0, -0.15 + Math.sin(lt * 1.3) * 0.015, 0);
      phone.group.rotation.y = Math.sin(lt * 0.5) * 0.04;

      if (lt < 2.40) {
        // LIVE 0 -> 1 -> 2 -> 3 checkbox ticks synced to 46.58 / 46.98 / 47.38 SFX!
        const scr = lt < 0.95 ? screens.selectApps0
          : (lt < 1.35 ? screens.selectApps1
            : (lt < 1.75 ? screens.selectApps2 : screens.selectApps3));
        phone.setScreen(scr);
        phone.setSpotlight({
          x: 24, y: 376, w: 492, h: 286, r: 22,
          color: "#FF8F00", label: "Centang Aplikasi", labelPos: "top", dim: 0.22, pulse,
        });
      } else if (lt < 3.45) {
        phone.setScreen(screens.realBlockerPage);
        phone.setSpotlight({
          x: 20, y: 582, w: 500, h: 124, r: 22,
          color: "#EF5350", label: "Syarat Pembuka Kunci", labelPos: "bottom", dim: 0.24, pulse,
        });
      } else {
        const bacaChecked = lt >= 4.25; // 49.88s == sfx-pop-b6-lock!
        phone.setScreen(screens.realLockTasks);
        phone.setSpotlight({
          x: 20, y: 660, w: 500, h: 224, r: 22,
          color: "#FF8F00",
          label: bacaChecked ? "baca buku Dipilih ✓" : "Pilih Tugas Pembuka",
          labelPos: "bottom",
          dim: 0.16,
          pulse,
          extraKey: bacaChecked ? "baca1" : "baca0",
          extraDraw: (ctx) => {
            if (bacaChecked) {
              // Pixel-exact live orange checked box (425..450, 824..849) matching Belajar Bahasa Inggris above!
              roundRect(ctx, 424, 823, 28, 28, 6);
              ctx.fillStyle = "#FF9800";
              ctx.fill();
              ctx.strokeStyle = "#FFFFFF";
              ctx.lineWidth = 4;
              ctx.lineCap = "round";
              ctx.lineJoin = "round";
              ctx.beginPath();
              ctx.moveTo(430, 837);
              ctx.lineTo(436, 843);
              ctx.lineTo(446, 831);
              ctx.stroke();
            }
          },
        });
      }

      if (lt >= 0.72 && lt < 1.15) {
        cursor.group.visible = true;
        cursor.group.position.set(chk1.x, chk1.y - 0.15, 0.18);
        cursor.pulse(seg(lt, 0.85, 1.12));
      } else if (lt >= 1.16 && lt < 1.55) {
        cursor.group.visible = true;
        cursor.group.position.set(chk2.x, chk2.y - 0.15, 0.18);
        cursor.pulse(seg(lt, 1.25, 1.52));
      } else if (lt >= 1.56 && lt < 1.98) {
        cursor.group.visible = true;
        cursor.group.position.set(chk3.x, chk3.y - 0.15, 0.18);
        cursor.pulse(seg(lt, 1.65, 1.95));
      } else if (lt >= 2.95 && lt < 3.42) {
        cursor.group.visible = true;
        cursor.group.position.set(keyCard.x, keyCard.y - 0.15, 0.18);
        cursor.pulse(seg(lt, 3.08, 3.40));
      } else if (lt >= 4.08 && lt < 4.58) {
        cursor.group.visible = true;
        cursor.group.position.set(bacaChk.x, bacaChk.y - 0.15, 0.18);
        cursor.pulse(seg(lt, 4.18, 4.55));
      } else {
        cursor.group.visible = false;
      }
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* BEAT 07 — Layar Pengingat & Karakter Video Real Bright Gallery (50.71 - 56.94) */
export function makeBeat07({ screens }) {
  const g = new THREE.Group();
  const phone = buildPhone(screens.blockOverlay);
  phone.group.position.set(0, -0.15, 0);
  g.add(phone.group);

  const shots = [
    { t0: 0, t1: 0.45, posA: [0.22, 0.18, 7.0], posB: [-0.08, 0.12, 6.4], lookA: [0, 0.12, 0], lookB: [0, 0.10, 0], fovA: 40, fovB: 39, ease: easeOutQuart },
    { t0: 0.45, t1: 3.25, posA: [-0.08, 0.12, 6.4], posB: [-0.12, 0.10, 6.35], lookA: [0, 0.10, 0], lookB: [0, 0.10, 0], fovA: 39, fovB: 39 },
    { t0: 3.25, t1: 3.70, posA: [-0.12, 0.10, 6.35], posB: [0.12, 0.02, 6.8], lookA: [0, 0.10, 0], lookB: [0, 0.08, 0], fovA: 39, fovB: 39, ease: easeOutQuart },
    { t0: 3.70, t1: 6.5, posA: [0.12, 0.02, 6.8], posB: [0.16, -0.02, 6.7], lookA: [0, 0.08, 0], lookB: [0, 0.08, 0], fovA: 39, fovB: 39 },
  ];

  return {
    id: "b7", start: 50.71, end: 56.94, group: g,
    update(lt) {
      const pulse = 0.5 + 0.5 * Math.sin(lt * 7.0);
      phone.group.scale.setScalar(0.98);
      phone.group.position.set(0, -0.15 + Math.sin(lt * 1.3) * 0.015, 0);
      phone.group.rotation.y = Math.sin(lt * 0.5) * 0.05;

      if (lt < 3.25) {
        phone.setScreen(screens.blockOverlay);
        phone.setSpotlight({
          x: 62, y: 358, w: 416, h: 520, r: 26,
          color: "#FFA726", label: "Layar Pengingat", labelPos: "top", dim: 0.12, pulse,
        });
      } else {
        phone.setScreen(screens.realCharGallery);
        phone.setSpotlight({
          x: 20, y: 224, w: 500, h: 590, r: 24,
          color: "#FF8F00", label: "Pilih / Custom Karakter", labelPos: "top", dim: 0.16, pulse,
        });
      }
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* BEAT 08 — Alarm Layar Penuh (FSI) — PURE LIGHT MODE + FAST CAMERA! (56.94 - 65.04) */
export function makeBeat08({ screens, glowTex }) {
  const g = new THREE.Group();
  const phone = buildPhone(screens.screenOff);
  phone.group.position.set(0, -0.15, 0);
  g.add(phone.group);

  const bell = buildBell3D(glowTex);
  bell.group.position.set(0.76, 1.46, 0.45);
  g.add(bell.group);

  const cursor = buildTapCursor();
  const btnPos = screenToLocal(270, 884);
  cursor.group.position.set(btnPos.x, btnPos.y - 0.15, 0.18);
  g.add(cursor.group);

  const shots = [
    // Standby -> bright waking alarm (bell 100% full inside frame!)
    { t0: 0, t1: 4.75, posA: [0.0, 0.35, 7.6], posB: [-0.10, 0.32, 7.3], lookA: [0, 0.28, 0], lookB: [0.06, 0.32, 0], fovA: 40, fovB: 39, ease: easeOutQuart },
    // FAST 0.50s snap down onto KERJAKAN SEKARANG -> HOLD!
    { t0: 4.75, t1: 5.25, posA: [-0.10, 0.32, 7.3], posB: [0.14, -0.92, 5.7], lookA: [0.06, 0.32, 0], lookB: [0, -0.98, 0], fovA: 39, fovB: 38, ease: easeOutQuart },
    { t0: 5.25, t1: 6.10, posA: [0.14, -0.92, 5.7], posB: [0.12, -0.92, 5.65], lookA: [0, -0.98, 0], lookB: [0, -0.98, 0], fovA: 38, fovB: 38 },
    // FAST 0.50s snap back UP to centered real timer (24:56 + title 100% visible!)
    { t0: 6.10, t1: 6.60, posA: [0.12, -0.92, 5.65], posB: [0.0, 0.14, 7.6], lookA: [0, -0.98, 0], lookB: [0, 0.12, 0], fovA: 38, fovB: 40, ease: easeOutQuart },
    { t0: 6.60, t1: 8.5, posA: [0.0, 0.14, 7.6], posB: [0.0, 0.16, 7.5], lookA: [0, 0.12, 0], lookB: [0, 0.12, 0], fovA: 40, fovB: 40 },
  ];

  return {
    id: "b8", start: 56.94, end: 65.04, group: g,
    getMood(lt) {
      const wake = smooth(seg(lt, 1.3, 1.9));
      return { exposure: lerp(0.76, 1.05, wake), auraOpacity: lerp(0.08, 0.32, wake) };
    },
    update(lt) {
      const awake = lt >= 1.45;
      const tapped = lt >= 6.10;
      const pulse = 0.5 + 0.5 * Math.sin(lt * 7.5);
      const recoil = tapRecoil(seg(lt, 5.50, 5.95));

      phone.group.scale.setScalar(0.98 * recoil);
      phone.group.position.set(0, -0.15, 0);
      phone.group.rotation.y = Math.sin(lt * 0.55) * 0.05;
      phone.group.rotation.z = awake && !tapped ? Math.sin(lt * 34) * 0.016 : 0;

      if (!awake) {
        phone.setScreen(screens.screenOff);
        phone.setSpotlight(null);
      } else if (!tapped) {
        phone.setScreen(screens.fsiAlarm);
        if (lt >= 4.75) {
          phone.setSpotlight({
            x: 40, y: 836, w: 460, h: 96, r: 28,
            color: "#FF8F00", label: "Ketuk Kerjakan Sekarang", labelPos: "top", dim: 0.24, pulse,
          });
        } else {
          phone.setSpotlight(null);
        }
      } else {
        phone.setScreen(screens.realTimerRun);
        phone.setSpotlight(null);
      }

      bell.group.visible = awake && !tapped;
      if (bell.group.visible) {
        const bp = easeOutBackSoft(seg(lt, 1.45, 2.05));
        bell.group.scale.setScalar(0.40 * bp);
        bell.group.rotation.z = Math.sin(lt * 22) * 0.22;
        const w = (lt * 2.5) % 1;
        bell.ringL.scale.setScalar(1 + w * 0.55);
        bell.ringR.scale.setScalar(1 + w * 0.55);
        bell.ringL.material.opacity = (1 - w) * 0.9;
        bell.ringR.material.opacity = (1 - w) * 0.9;
      }

      // Tap synced to sfx-tap-b8 at 62.54s (lt = 5.60s)
      cursor.group.visible = lt > 5.30 && lt < 6.08;
      cursor.pulse(seg(lt, 5.50, 6.02));
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}
