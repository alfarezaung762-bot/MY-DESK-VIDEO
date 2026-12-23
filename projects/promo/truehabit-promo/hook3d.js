// Cerita detik 0-8 video promo: koreografi, ekspresi, dan kamera.
// Alat (kamar, karakter, HP) ada di kit/ — jangan ditulis ulang di sini.
import * as THREE from "three";
import { clamp, lerp, seg, smooth, easeOutQuart, easeOutBack, kf, V } from "./kit/three/util.js";
import { createStage } from "./kit/three/stage.js";
import { createBedroom, addBlanket } from "./kit/three/room.js";
import { createCharacter, createArms } from "./kit/three/character.js";
import { createHandPhone } from "./kit/three/phone.js";
import { createAlertBadge } from "./kit/three/props.js";

// [start, duration] of every upward flick. 3.0 / 3.4 / 3.8 / 4.2 line up with the tick SFX in index.html.
const SWIPES = [[0.70, 0.42], [1.55, 0.40], [2.30, 0.34], [3.00, 0.25], [3.40, 0.25], [3.80, 0.25], [4.20, 0.25]];

export function createHook3D(canvas) {
  const { renderer, scene, camera } = createStage(canvas);
  const room = createBedroom(scene);
  const me = createCharacter(scene);
  addBlanket(scene);
  const phone = createHandPhone(scene, { skinMat: me.skinMat, swipes: SWIPES });
  const arms = createArms(scene, me);
  const badge = createAlertBadge(scene);

  const tmp = V(0, 0, 0);
  const vPosA = new THREE.Vector3();
  const vPosB = new THREE.Vector3();
  const vLookA = new THREE.Vector3();
  const vLookB = new THREE.Vector3();

  function draw(tRaw) {
    const t = clamp(tRaw, 0, 8.35);
    const timeP = smooth(seg(t, 0.35, 4.95));

    // 1-2. Siang -> senja dan jam dinding maju 2 jam (15:00 -> 17:00)
    room.setTime(timeP, renderer);

    // Narration beats (voiceover.mp3):
    //   0.00-2.38 "Niatnya cuma lihat HP sebentar"  -> relaxed, smiling, slow flicks
    //   2.82-4.77 "eh tau-tau dua jam hilang"       -> absorbed, fast flicks, then looks up at the clock
    //   5.20-7.47 "tugasmu malah makin menumpuk?"   -> sits up, phone drops, hand to forehead, worried
    const jolt = easeOutBack(seg(t, 5.12, 5.55));
    const look = kf(t, [[4.30, 0], [4.70, 1], [5.20, 1], [5.70, 0]]);   // glance at the wall clock
    const down = kf(t, [[5.45, 0], [6.05, 1]]);                          // looking down at the tasks
    const absorbed = kf(t, [[2.60, 0], [3.20, 1], [4.20, 1], [4.55, 0]]);
    const raise = kf(t, [[5.55, 0], [6.15, 1]]);

    // 3. Thumb, touch dot and feed move from the same flick.
    const sw = phone.update(t, { clockMinutes: timeP * 120 });

    // 4. Body: breathes, sinks into the pillow while scrolling, then jolts upright.
    const breathe = Math.sin(t * 2.1) * 0.012 * (1 - seg(t, 5.0, 5.3));
    const torsoAngle = me.TILT + timeP * 0.035 - jolt * 0.20 + breathe * 0.35;
    me.torsoPivot.rotation.z = torsoAngle;
    me.neckPivot.rotation.z = -torsoAngle - me.NECK_LEAN;

    // 5. Head follows the eyes: phone -> clock -> tasks, plus a tiny nod on every flick.
    const nod = sw.contact * sw.travel * 0.030;
    const shake = Math.sin(seg(t, 6.45, 7.65) * Math.PI * 4) * 0.11 * (t > 6.45 && t < 7.65 ? 1 : 0);
    me.headJoint.rotation.z = -0.055 - absorbed * 0.075 + nod + look * 0.34 - down * 0.17 + breathe * 0.4;
    me.headJoint.rotation.y = -0.05 + look * 0.17 - down * 0.14 + shake;

    // 6. Phone: held up at eye level, dips into her lap once she sits up.
    const drop = kf(t, [[5.15, 0], [5.75, 1]]);
    const pull = absorbed * 0.05;
    phone.phoneRig.position.set(0.56 - pull + drop * 0.07, 1.39 - drop * 0.17 + breathe * 0.6 + sw.travel * sw.contact * 0.006, 0.28);
    phone.phoneRig.rotation.set(-0.14 - drop * 0.22, -0.42, -0.07 - drop * 0.07);
    arms.elbowPos.set(arms.elbowBase.x + drop * 0.04, arms.elbowBase.y + breathe * 0.7 - drop * 0.02, arms.elbowBase.z);
    arms.sync(raise, phone);

    // 7. Face
    const mouth = t < 2.70 ? "smile" : t < 4.45 ? "flat" : t < 5.75 ? "o" : "frown";
    for (const k in me.mouths) me.mouths[k].visible = k === mouth;
    const wide = kf(t, [[2.60, 1], [3.10, 0.80], [4.30, 0.80], [4.55, 1.17], [5.70, 1.17], [6.10, 1.02]]);
    const blink = [1.18, 2.62, 6.55, 7.40].reduce((m, b) => Math.min(m, clamp(Math.abs(t - b) / 0.07, 0.08, 1)), 1);
    me.eyeGroup.scale.set(1.12, 1.12 * wide * blink, 1.12);
    me.iris.position.set(0.013, -0.006 + look * 0.020 - down * 0.008, 0.012);
    const browUp = kf(t, [[4.30, 0], [4.55, 1], [5.70, 1], [6.10, 0.55]]);
    me.brow.position.copy(me.browBase.p);
    me.brow.position.y += browUp * 0.028;
    me.brow.quaternion.copy(me.browBase.q);
    me.brow.rotateZ(down * 0.36 - absorbed * 0.06);   // inner end lifts = worried

    // 8. Shock "!" badge floats above the head and follows it.
    if (t >= 5.15 && t < 8.15) {
      const sp = easeOutBack(seg(t, 5.15, 5.45));
      badge.visible = true;
      badge.material.opacity = clamp(1 - seg(t, 7.6, 8.15), 0, 1);
      badge.scale.setScalar(0.46 * sp);
      tmp.set(-0.24, 0.84, 0.10).applyMatrix4(me.headGroup.matrixWorld);
      badge.position.set(tmp.x, tmp.y + Math.sin(t * 10) * 0.022, tmp.z);
    } else {
      badge.visible = false;
    }

    // 7. Wide, balanced over-the-shoulder bedroom framing (full bun + pillows + phone + window + clock!)
    if (t < 2.6) {
      const u = easeOutQuart(seg(t, 0, 2.6));
      vPosA.set(-0.55, 2.40, 6.75);
      vPosB.set(-0.42, 2.36, 6.40);
      vLookA.set(-0.04, 1.72, -0.45);
      vLookB.set(0.00, 1.70, -0.45);
      camera.position.lerpVectors(vPosA, vPosB, u);
      camera.lookAt(vLookA.lerp(vLookB, u));
    } else if (t < 5.15) {
      const u = smooth(seg(t, 2.6, 4.95));
      vPosA.set(-0.42, 2.36, 6.40);
      vPosB.set(-0.22, 2.44, 6.70);
      vLookA.set(0.00, 1.70, -0.45);
      vLookB.set(-0.02, 1.80, -0.58);
      camera.position.lerpVectors(vPosA, vPosB, u);
      camera.lookAt(vLookA.lerp(vLookB, u));
    } else {
      const u = easeOutQuart(seg(t, 5.15, 5.85));
      vPosA.set(-0.22, 2.44, 6.70);
      vPosB.set(-0.18, 2.46, 7.05);
      vLookA.set(-0.02, 1.80, -0.58);
      vLookB.set(0.02, 1.48, -0.25);
      camera.position.lerpVectors(vPosA, vPosB, u);
      camera.lookAt(vLookA.lerp(vLookB, u));
    }

    renderer.render(scene, camera);
  }

  draw(0);
  return { draw };
}
