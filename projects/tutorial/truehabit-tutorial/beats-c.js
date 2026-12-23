import { THREE, lerp, seg, smooth, easeOutBackSoft, easeOutQuart, easeInCubic, tapRecoil, lerpRect, screenToLocal } from "./lib.js";
import { buildPhone, buildPadlock, buildConfetti, buildMedallion, buildShield, buildTapCursor } from "./props.js";
import { drawHabitmuLive, drawPomodoroFinishLive, drawTimerTickLive } from "./screens.js";
import { pickShot } from "./cam.js";

/* Helper to create a reusable live 60fps CanvasTexture (540x1140) */
function makeLiveTex() {
  const canvas = document.createElement("canvas");
  canvas.width = 540;
  canvas.height = 1140;
  const ctx = canvas.getContext("2d");
  const tex = new THREE.CanvasTexture(canvas);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return { canvas, ctx, tex };
}

/* BEAT 09 — Langkah 4: CONSISTENT 4-TASK LIVE INTERACTION! (65.04 - 73.99)
   1. Checkbox shakes red + toast ("Tugas diselesaikan lewat timer")
   2. Tap card #3 -> highlights amber
   3. Card #3 lifts smoothly UP from slot #3 to slot #1 ("● SEDANG FOKUS ›")! */
export function makeBeat09() {
  const live = makeLiveTex();
  const timerLive = makeLiveTex();
  drawHabitmuLive(live.ctx, {});
  drawTimerTickLive(timerLive.ctx, 0);

  const g = new THREE.Group();
  const phone = buildPhone(live.tex);
  phone.group.position.set(0, -0.15, 0);
  g.add(phone.group);

  const cursor = buildTapCursor();
  g.add(cursor.group);

  const chkPos = screenToLocal(71, 627);
  const cardPos = screenToLocal(270, 627);

  const shots = [
    // 0.00-2.45: "Keempat, tugas tidak bisa dicentang manual."
    { t0: 0, t1: 0.45, posA: [-0.22, -0.05, 6.8], posB: [-0.30, -0.22, 5.7], lookA: [-0.14, -0.10, 0], lookB: [-0.24, -0.24, 0], fovA: 40, fovB: 38, ease: easeOutQuart },
    { t0: 0.45, t1: 2.45, posA: [-0.30, -0.22, 5.7], posB: [-0.28, -0.22, 5.65], lookA: [-0.24, -0.24, 0], lookB: [-0.22, -0.24, 0], fovA: 38, fovB: 38 },
    // 2.45-3.55: "Ketuk kartunya..."
    { t0: 2.45, t1: 2.85, posA: [-0.28, -0.22, 5.65], posB: [0.06, -0.22, 6.2], lookA: [-0.22, -0.24, 0], lookB: [0, -0.22, 0], fovA: 38, fovB: 39, ease: easeOutQuart },
    { t0: 2.85, t1: 3.55, posA: [0.06, -0.22, 6.2], posB: [0.04, -0.20, 6.15], lookA: [0, -0.22, 0], lookB: [0, -0.20, 0], fovA: 39, fovB: 39 },
    // 3.55-4.95: "...untuk mulai timer." (LIVE ticking 25:00 -> 24:59 -> 24:58!)
    { t0: 3.55, t1: 3.90, posA: [0.04, -0.20, 6.15], posB: [0.0, 0.14, 7.2], lookA: [0, -0.20, 0], lookB: [0, 0.12, 0], fovA: 39, fovB: 40, ease: easeOutQuart },
    { t0: 3.90, t1: 4.95, posA: [0.0, 0.14, 7.2], posB: [0.0, 0.16, 7.15], lookA: [0, 0.12, 0], lookB: [0, 0.12, 0], fovA: 40, fovB: 40 },
    // 4.95-8.95: "Kartu aktif otomatis disorot dan naik ke paling atas."
    { t0: 4.95, t1: 5.55, posA: [0.0, 0.16, 7.15], posB: [-0.14, 0.56, 6.2], lookA: [0, 0.12, 0], lookB: [0, 0.52, 0], fovA: 40, fovB: 39, ease: easeOutQuart },
    { t0: 5.55, t1: 9.2, posA: [-0.14, 0.56, 6.2], posB: [-0.10, 0.56, 6.15], lookA: [0, 0.52, 0], lookB: [0, 0.52, 0], fovA: 39, fovB: 39 },
  ];

  const R_CHECK = { x: 48, y: 604, w: 46, h: 46, r: 12 };
  const R_CARD3 = { x: 24, y: 574, w: 492, h: 106, r: 22 };
  const R_TOP   = { x: 22, y: 346, w: 496, h: 144, r: 24 };

  return {
    id: "b9", start: 65.04, end: 73.99, group: g,
    update(lt) {
      const pulse = 0.5 + 0.5 * Math.sin(lt * 7.2);
      const liftT = easeOutQuart(seg(lt, 4.95, 5.85)); // synced to sfx-whoosh-b9 at 69.90s!
      const rejectP = seg(lt, 0.86, 1.45); // synced to sfx-tap-b9-rej at 65.90s!
      const rejectShakePx = rejectP > 0 && rejectP < 1 ? Math.sin(rejectP * Math.PI * 6) * 8 * (1 - rejectP) : 0;
      const rejectFlash = lt >= 0.86 && lt < 2.25 ? Math.max(0, 1 - (lt - 1.55) / 0.7) : 0;
      const cardTapGlow = lt >= 3.12 && lt < 3.55 ? Math.sin(seg(lt, 3.12, 3.55) * Math.PI) : 0;
      const secs = Math.max(55, 58 - Math.floor(Math.max(0, lt - 5.2)));

      const recoil = tapRecoil(seg(lt, 3.05, 3.45));
      phone.group.scale.setScalar(0.98 * recoil);
      phone.group.position.set(0, -0.15 + Math.sin(lt * 1.3) * 0.015, 0);
      phone.group.rotation.y = Math.sin(lt * 0.5) * 0.04;

      if (lt >= 3.55 && lt < 4.95) {
        drawTimerTickLive(timerLive.ctx, lt - 3.55);
        timerLive.tex.needsUpdate = true;
        phone.setScreen(timerLive.tex);
        phone.setSpotlight(null);
      } else {
        drawHabitmuLive(live.ctx, {
          rejectShakePx,
          showRejectToast: lt >= 0.90 && lt < 2.40,
          rejectFlash,
          cardTapGlow,
          liftT,
          timerText: `24:${secs}`,
          completeT: 0,
        });
        live.tex.needsUpdate = true;
        phone.setScreen(live.tex);

        if (lt < 2.45) {
          phone.setSpotlight({ ...R_CHECK, color: "#EF5350", label: "Bukan Centang Manual", labelPos: "bottom", dim: 0.24, pulse });
        } else if (lt < 3.55) {
          const box = lerpRect(R_CHECK, R_CARD3, easeOutQuart(seg(lt, 2.45, 2.80)));
          phone.setSpotlight({ ...box, color: "#FF8F00", label: "Ketuk Kartu → Mulai Timer", labelPos: "top", dim: 0.22, pulse });
        } else {
          const box = lerpRect(R_CARD3, R_TOP, liftT);
          phone.setSpotlight({ ...box, color: "#FF8F00", label: "Disorot & Naik ke Atas", labelPos: "top", dim: 0.22, pulse });
        }
      }

      if (lt >= 0.65 && lt < 1.35) {
        cursor.group.visible = true;
        cursor.group.position.set(chkPos.x, chkPos.y - 0.15, 0.18);
        cursor.pulse(seg(lt, 0.80, 1.30));
      } else if (lt >= 2.95 && lt < 3.50) {
        cursor.group.visible = true;
        cursor.group.position.set(cardPos.x, cardPos.y - 0.15, 0.18);
        cursor.pulse(seg(lt, 3.10, 3.48));
      } else {
        cursor.group.visible = false;
      }
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* BEAT 10 — Pomodoro FSI -> Live 00:03..00:00 SELESAI -> Live Auto-Checkmark + Full Unlock! (73.99 - 83.41) */
export function makeBeat10({ screens }) {
  const finishLive = makeLiveTex();
  const homeLive = makeLiveTex();
  drawPomodoroFinishLive(finishLive.ctx, 0, 3);
  drawHabitmuLive(homeLive.ctx, { liftT: 1, timerText: "00:00", completeT: 0 });

  const g = new THREE.Group();
  const phone = buildPhone(screens.fsiPomodoro);
  phone.group.position.set(0, -0.15, 0);
  g.add(phone.group);

  const cursor = buildTapCursor();
  const btnPos = screenToLocal(270, 814);
  cursor.group.position.set(btnPos.x, btnPos.y - 0.15, 0.18);
  g.add(cursor.group);

  const lock = buildPadlock(0xff9100);
  lock.group.position.set(0.90, 0.05, 0.42);
  g.add(lock.group);

  const confetti = buildConfetti(38);
  confetti.group.position.set(0.15, 0.25, 0.35);
  g.add(confetti.group);

  const shots = [
    // 0.00-2.45: "Di Pomodoro, alarm layar penuh muncul di tiap sesi..." (full circle box!)
    { t0: 0, t1: 0.45, posA: [-0.14, 0.35, 7.6], posB: [0.0, 0.28, 7.4], lookA: [0, 0.30, 0], lookB: [0, 0.24, 0], fovA: 40, fovB: 39, ease: easeOutQuart },
    { t0: 0.45, t1: 2.45, posA: [0.0, 0.28, 7.4], posB: [0.02, 0.26, 7.35], lookA: [0, 0.24, 0], lookB: [0, 0.22, 0], fovA: 39, fovB: 39 },
    // 2.45-4.20: "...dan menunggu kamu menekan mulai."
    { t0: 2.45, t1: 2.90, posA: [0.02, 0.26, 7.35], posB: [0.10, -0.78, 5.8], lookA: [0, 0.22, 0], lookB: [0, -0.82, 0], fovA: 39, fovB: 38, ease: easeOutQuart },
    { t0: 2.90, t1: 4.20, posA: [0.10, -0.78, 5.8], posB: [0.08, -0.78, 5.75], lookA: [0, -0.82, 0], lookB: [0, -0.82, 0], fovA: 38, fovB: 38 },
    // 4.20-6.65: Live countdown 00:03 -> 00:00 SELESAI!
    { t0: 4.20, t1: 4.65, posA: [0.08, -0.78, 5.75], posB: [0.0, 0.14, 7.4], lookA: [0, -0.82, 0], lookB: [0, 0.12, 0], fovA: 38, fovB: 40, ease: easeOutQuart },
    { t0: 4.65, t1: 6.65, posA: [0.0, 0.14, 7.4], posB: [0.0, 0.16, 7.35], lookA: [0, 0.12, 0], lookB: [0, 0.12, 0], fovA: 40, fovB: 40 },
    // 6.65-9.42: Live auto green checkmark on Habitmu + full centered green padlock!
    { t0: 6.65, t1: 7.20, posA: [0.0, 0.16, 7.35], posB: [-0.08, 0.14, 10.2], lookA: [0, 0.12, 0], lookB: [-0.10, 0.10, 0], fovA: 40, fovB: 40, ease: easeOutQuart },
    { t0: 7.20, t1: 9.8, posA: [-0.08, 0.14, 10.2], posB: [-0.08, 0.14, 10.2], lookA: [-0.10, 0.10, 0], lookB: [-0.10, 0.10, 0], fovA: 40, fovB: 40 },
  ];

  return {
    id: "b10", start: 73.99, end: 83.41, group: g,
    update(lt) {
      const pulse = 0.5 + 0.5 * Math.sin(lt * 7.2);
      const slide = smooth(seg(lt, 6.65, 7.25));
      const recoil = tapRecoil(seg(lt, 3.45, 3.88));

      phone.group.scale.setScalar(0.98 * recoil);
      phone.group.position.set(lerp(0, -0.58, slide), -0.15 + Math.sin(lt * 1.3) * 0.015, 0);
      phone.group.rotation.y = lerp(0.05, 0.16, slide);

      if (lt < 2.45) {
        phone.setScreen(screens.fsiPomodoro);
        // Full teal icon circle included inside spotlight (ZERO clipping!)
        phone.setSpotlight({
          x: 42, y: 136, w: 456, h: 564, r: 28,
          color: "#00897B", label: "Alarm Tiap Sesi Pomodoro", labelPos: "bottom", dim: 0.14, pulse,
        });
      } else if (lt < 4.20) {
        phone.setScreen(screens.fsiPomodoro);
        phone.setSpotlight({
          x: 40, y: 766, w: 460, h: 96, r: 28,
          color: "#00897B", label: "Tekan Mulai", labelPos: "top", dim: 0.24, pulse,
        });
      } else if (lt < 6.65) {
        const prog = seg(lt, 4.30, 5.20);
        const secs = Math.max(0, Math.ceil((1 - prog) * 3));
        drawPomodoroFinishLive(finishLive.ctx, prog, secs);
        finishLive.tex.needsUpdate = true;
        phone.setScreen(finishLive.tex);
        phone.setSpotlight(null);
      } else {
        const compT = smooth(seg(lt, 6.80, 7.55)); // synced to sfx-pop-b10-done at 80.80s!
        drawHabitmuLive(homeLive.ctx, { liftT: 1, timerText: "00:00", completeT: compT });
        homeLive.tex.needsUpdate = true;
        phone.setScreen(homeLive.tex);
        phone.setSpotlight(null);
      }

      // Tap synced to sfx-tap-b10 at 77.54s (lt = 3.55s)
      cursor.group.visible = lt > 3.25 && lt < 4.05;
      cursor.pulse(seg(lt, 3.45, 4.00));

      const pLock = easeOutBackSoft(seg(lt, 6.75, 7.25));
      const unlockT = smooth(seg(lt, 7.35, 8.15)); // synced to sfx-unlock-b10 at 81.35s!
      lock.group.visible = lt > 6.70;
      lock.group.scale.setScalar(0.60 * pLock);
      lock.setOpen(unlockT);
      lock.group.rotation.y = -0.22 + unlockT * 0.35 + Math.sin(lt * 1.6) * 0.08;
      lock.group.position.y = 0.05 + Math.sin(lt * 1.8) * 0.04;

      confetti.update(lt - 5.22);
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* BEAT 11 — Bonus Campaign: REAL Modal + Spinning Medallion + Kinetic PRO GRATIS! (83.41 - 89.96) */
export function makeBeat11({ screens, imgs }) {
  const g = new THREE.Group();
  const phone = buildPhone(screens.realCampaignGrid);
  phone.group.position.set(0, -0.15, 0);
  g.add(phone.group);

  const medal = buildMedallion(imgs.badge30, 0xffca28);
  // Placed cleanly above the animated HTML #b11 .pro-callout!
  medal.group.position.set(0.94, 0.42, 0.45);
  g.add(medal.group);

  const shots = [
    // 0.00-2.10: "Jaga konsistensimu di Campaign."
    { t0: 0, t1: 0.45, posA: [-0.20, 0.85, 7.2], posB: [-0.14, 0.88, 6.6], lookA: [0, 0.80, 0], lookB: [0, 0.82, 0], fovA: 40, fovB: 39, ease: easeOutQuart },
    { t0: 0.45, t1: 2.10, posA: [-0.14, 0.88, 6.6], posB: [-0.12, 0.88, 6.55], lookA: [0, 0.82, 0], lookB: [0, 0.82, 0], fovA: 39, fovB: 39 },
    // 2.10-3.60: Modal close-up
    { t0: 2.10, t1: 2.55, posA: [-0.12, 0.88, 6.55], posB: [-0.10, 0.08, 6.2], lookA: [0, 0.82, 0], lookB: [0, 0.08, 0], fovA: 39, fovB: 39, ease: easeOutQuart },
    { t0: 2.55, t1: 3.60, posA: [-0.10, 0.08, 6.2], posB: [-0.10, 0.08, 6.15], lookA: [0, 0.08, 0], lookB: [0, 0.08, 0], fovA: 39, fovB: 39 },
    // 3.60-6.55: Full pull-out showing REAL modal + medallion + kinetic PRO ACCESS 100% GRATIS!
    { t0: 3.60, t1: 4.35, posA: [-0.10, 0.08, 6.15], posB: [0.10, 0.14, 10.2], lookA: [0, 0.08, 0], lookB: [0.14, 0.10, 0], fovA: 39, fovB: 40, ease: easeOutQuart },
    { t0: 4.35, t1: 6.8, posA: [0.10, 0.14, 10.2], posB: [0.10, 0.14, 10.2], lookA: [0.14, 0.10, 0], lookB: [0.14, 0.10, 0], fovA: 40, fovB: 40 },
  ];

  return {
    id: "b11", start: 83.41, end: 89.96, group: g,
    update(lt) {
      const pulse = 0.5 + 0.5 * Math.sin(lt * 7.0);
      const slide = smooth(seg(lt, 3.60, 4.35));
      phone.group.scale.setScalar(0.98);
      phone.group.position.set(lerp(0, -0.62, slide), -0.15 + Math.sin(lt * 1.3) * 0.015, 0);
      phone.group.rotation.y = lerp(0.05, 0.22, slide);

      if (lt < 2.10) {
        phone.setScreen(screens.realCampaignGrid);
        phone.setSpotlight({
          x: 24, y: 168, w: 492, h: 108, r: 22,
          color: "#FF8F00", label: "Menu Campaign", labelPos: "bottom", dim: 0.22, pulse,
        });
      } else {
        phone.setScreen(screens.realCampaign30d);
        phone.setSpotlight({
          x: 52, y: 420, w: 436, h: 432, r: 24,
          color: "#FF8F00", label: "30 Hari = Pro Gratis!", labelPos: "top", dim: 0.22, pulse,
        });
      }

      const mIn = easeOutBackSoft(seg(lt, 3.65, 4.35));
      medal.group.visible = lt > 3.60;
      medal.group.scale.setScalar(0.56 * mIn);
      medal.group.rotation.y = Math.sin(lt * 1.8) * 0.26;
      medal.group.position.y = 0.42 + Math.sin(lt * 2.1) * 0.04;
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* BEAT 12 — Penutup: FAST "?" SNAP -> REAL Panduan TrueHabit Popup -> Seamless T✓1! (89.96 - 97.50) */
export function makeBeat12({ screens, imgs, glowTex }) {
  const g = new THREE.Group();
  const phone = buildPhone(screens.realHomeWarn);
  phone.group.position.set(0, -0.15, 0);
  g.add(phone.group);

  const cursor = buildTapCursor();
  const qPos = screenToLocal(66, 1060);
  cursor.group.position.set(qPos.x, qPos.y - 0.15, 0.18);
  g.add(cursor.group);

  const shield = buildShield(imgs.logo, glowTex);
  shield.group.position.set(0, 0.12, 0.4);
  g.add(shield.group);

  const shots = [
    // 0.00-1.95: "Masih bingung? Ketuk tombol tanda tanya..." (FAST 0.50s snap!)
    { t0: 0, t1: 0.50, posA: [-0.20, -0.95, 6.8], posB: [-0.36, -1.48, 5.6], lookA: [-0.18, -1.08, 0], lookB: [-0.32, -1.52, 0], fovA: 40, fovB: 38, ease: easeOutQuart },
    { t0: 0.50, t1: 1.95, posA: [-0.36, -1.48, 5.6], posB: [-0.36, -1.48, 5.55], lookA: [-0.32, -1.52, 0], lookB: [-0.32, -1.52, 0], fovA: 38, fovB: 38 },
    // 1.95-4.10: REAL Panduan TrueHabit popup highlighting Tour Aplikasi!
    { t0: 1.95, t1: 2.40, posA: [-0.36, -1.48, 5.55], posB: [0.0, 0.06, 7.0], lookA: [-0.32, -1.52, 0], lookB: [0, 0.04, 0], fovA: 38, fovB: 39, ease: easeOutQuart },
    { t0: 2.40, t1: 4.10, posA: [0.0, 0.06, 7.0], posB: [0.02, 0.08, 6.95], lookA: [0, 0.04, 0], lookB: [0, 0.04, 0], fovA: 39, fovB: 39 },
    // 4.10-7.54: Seamless frameless 3D T✓1 shield finale
    { t0: 4.10, t1: 4.60, posA: [0.02, 0.08, 6.95], posB: [0.0, 0.12, 6.4], lookA: [0, 0.04, 0], lookB: [0, 0.10, 0], fovA: 39, fovB: 39, ease: easeOutQuart },
    { t0: 4.60, t1: 8.0, posA: [0.0, 0.12, 6.4], posB: [0.0, 0.12, 6.35], lookA: [0, 0.10, 0], lookB: [0, 0.10, 0], fovA: 39, fovB: 39 },
  ];

  return {
    id: "b12", start: 89.96, end: 97.50, group: g,
    update(lt) {
      const pulse = 0.5 + 0.5 * Math.sin(lt * 7.2);
      const pPhoneOut = easeInCubic(seg(lt, 4.10, 4.50));
      phone.group.visible = lt < 4.50;
      phone.group.scale.setScalar(0.98 * lerp(1.0, 0.72, pPhoneOut));
      phone.group.position.set(0, lerp(-0.15, -3.4, pPhoneOut), 0);
      phone.group.rotation.y = Math.sin(lt * 0.6) * 0.05;

      if (lt < 1.95) {
        phone.setScreen(screens.realHomeWarn);
        phone.setSpotlight({
          x: 24, y: 1018, w: 84, h: 84, r: 42,
          color: "#00897B", label: "Ketuk ? untuk Tour", labelPos: "top", dim: 0.28, pulse,
        });
      } else if (lt < 4.10) {
        phone.setScreen(screens.realHelpDialog);
        phone.setSpotlight({
          x: 56, y: 496, w: 428, h: 148, r: 22,
          color: "#FF8F00", label: "", dim: 0.20, pulse,
        });
      } else {
        phone.setSpotlight(null);
      }

      // Tap synced to sfx-tap-b12 at 91.41s (lt = 1.45s)
      cursor.group.visible = lt > 1.15 && lt < 1.88;
      cursor.pulse(seg(lt, 1.35, 1.85));

      const pHero = easeOutBackSoft(seg(lt, 4.50, 5.20));
      shield.group.visible = lt >= 4.50;
      shield.group.scale.setScalar(lerp(0.30, 0.88, pHero));
      shield.group.rotation.y = Math.sin((lt - 4.5) * 1.1) * 0.14;
      shield.group.position.y = 0.78 + Math.sin(lt * 1.8) * 0.04;
      shield.glow.material.opacity = 0.56 * smooth(seg(lt, 4.5, 5.2));
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}
