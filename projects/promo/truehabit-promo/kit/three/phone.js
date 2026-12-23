// HP yang dipegang satu tangan: telapak + 4 jari di belakang, hanya jempol menyentuh layar.
// Jempol, titik sentuh, dan isi feed membaca tabel geseran (swipes) yang sama sehingga selalu sinkron.
import * as THREE from "three";
import { RoundedBoxGeometry } from "../../vendor/RoundedBoxGeometry.js";
import { seg, smooth, std, V } from "./util.js";
import { makeFeedCanvas } from "./textures.js";
import { createHand } from "./rigged-hand.js";

/**
 * swipes: daftar [mulai_detik, lama_detik] untuk tiap geseran ke atas.
 */
export function createHandPhone(scene, { skinMat, swipes, scale = 0.38, handScale = 2.9 }) {
  const SWIPES = swipes;
  // The phone is held like a real phone: palm and four fingers BEHIND it (fingertips wrap the far edge),
  // only the thumb touches the screen. Thumb, touch dot and feed all read the same SWIPES table.
  const PHONE_SCALE = scale;
  const SCREEN_Z = 0.052 * PHONE_SCALE;
  const feed = makeFeedCanvas();
  const phoneRig = new THREE.Group();
  scene.add(phoneRig);
  const phoneGroup = new THREE.Group();
  phoneGroup.scale.setScalar(PHONE_SCALE);
  phoneRig.add(phoneGroup);

  const phoneBody = new THREE.Mesh(
    new RoundedBoxGeometry(0.84, 1.56, 0.095, 4, 0.105),
    std(0x23242c, { roughness: 0.26, metalness: 0.68 })
  );
  phoneBody.castShadow = true;
  phoneGroup.add(phoneBody);

  const phoneScreen = new THREE.Mesh(
    new THREE.PlaneGeometry(0.76, 1.46),
    new THREE.MeshBasicMaterial({ map: feed.tex, toneMapped: false })
  );
  phoneScreen.position.z = 0.052;
  phoneGroup.add(phoneScreen);

  const swipeDot = new THREE.Mesh(
    new THREE.CircleGeometry(0.075 * PHONE_SCALE, 24),
    new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.75, depthWrite: false, toneMapped: false })
  );
  phoneRig.add(swipeDot);

  // Tangan kanan di belakang HP: pergelangan di bawah, telapak menempel di punggung HP, jari membungkus tepi kiri.
  const W = 0.42 * PHONE_SCALE, H = 0.78 * PHONE_SCALE, BACK_Z = -0.0475 * PHONE_SCALE;
  const hand = createHand(skinMat, { scale: handScale });
  const wristLocal = V(W * 0.9, -H * 1.1, BACK_Z - 0.024 * handScale);
  hand.group.position.copy(wristLocal);
  hand.group.rotation.set(0.02, 0, 0.2);
  phoneRig.add(hand.group);
  hand.group.updateMatrix();
  const toHand = hand.group.matrix.clone().invert();
  const turn = hand.group.quaternion.clone().invert();
  const inHand = (x, y, z) => V(x, y, z).applyMatrix4(toHand);
  const R = 0.0075 * handScale; // setengah tebal ujung jari
  // tinggi tiap ujung jari di tepi kiri HP (-1 bawah, 1 atas)
  hand.bend("index", [-0.05, 0.05, 0.22, 0.12]); // telunjuk menyangga punggung HP
  // jari tidak boleh menembus badan HP
  const block = (p) => {
    const q = p.applyMatrix4(hand.group.matrix);
    const inX = Math.min(W + R * 0.7 - Math.abs(q.x), H - Math.abs(q.y));
    return inX <= 0 ? 0 : Math.max(0, Math.min(inX, q.z - BACK_Z + R * 0.8)) / handScale;
  };
  const curls = [];
  for (const x of [-0.3, 0, 0.3]) for (const z of [-0.2, 0.2]) for (const m of [0.3, 0.9]) curls.push([x, z, m, 0.4]);
  [["middle", 0.28], ["ring", 0.05], ["pinky", -0.18]].forEach(([finger, y]) => {
    hand.reach(finger, inHand(-W - R * 0.75, y * H, BACK_Z + R * 1.1), [-0.05, 0.1, 0.6, 0.45], { block, starts: curls });
  });

  const TIP_Z = SCREEN_Z + R * 0.9;
  const LIFT = 0.02;
  const tipLow = V(W * 0.3, -H * 0.2, TIP_Z), tipHigh = V(W * 0.32, -H * 0.02, TIP_Z);
  const thumbUp = V(0.35, 0.1, 1).normalize().applyQuaternion(turn); // kuku menghadap penonton
  const starts = [];
  for (const x of [-0.4, 0, 0.5]) for (const y of [-1, -0.4, 0.4]) for (const z of [-0.2, 0.3, 0.7]) starts.push([x, y, z, 0.2, 0.2]);
  const THUMB_REST = hand.reach("thumb", tipLow.clone().lerp(tipHigh, 0.5).applyMatrix4(toHand), [0, 0, 0, 0.2, 0.25], { backDir: thumbUp, starts });
  const _tip = new THREE.Vector3();
  function swipeState(t) {
    let scroll = 0, contact = 0, travel = 0, lift = LIFT;
    for (let i = 0; i < SWIPES.length; i++) {
      const [s, d] = SWIPES[i];
      scroll += smooth(seg(t, s, s + d));
      const press = 0.09;                     // finger touches down just before it starts moving
      if (t >= s - press && t < s + d) {
        lift = LIFT * (1 - seg(t, s - press, s));
        travel = smooth(seg(t, s, s + d));
        contact = 1 - lift / LIFT;
      } else if (t >= s + d) {
        const next = SWIPES[i + 1] ? SWIPES[i + 1][0] - press : s + d + 0.30;
        const back = smooth(seg(t, s + d, Math.min(next, s + d + 0.30)));
        if (!SWIPES[i + 1] || t < SWIPES[i + 1][0] - press) {
          travel = 1 - back;
          lift = LIFT * Math.min(1, seg(t, s + d, s + d + 0.08));
          contact = 0;
        }
      }
    }
    return { scroll, contact, travel, lift };
  }

  // Soft warm glow from screen kissing cheek & pillows
  const phoneLight = new THREE.PointLight(0xfff1dc, 1.05, 3.6, 1.5);
  phoneLight.position.set(-0.32, 0.10, 0.58);
  phoneRig.add(phoneLight);

  /** Gerakkan jempol, titik sentuh, dan feed untuk waktu t; kembalikan status geseran. */
  function update(t, { clockMinutes = 0 } = {}) {
    const sw = swipeState(t);
    feed.update(sw.scroll, clockMinutes);
    _tip.lerpVectors(tipLow, tipHigh, sw.travel);
    _tip.z += sw.lift;
    hand.reach("thumb", _tip.clone().applyMatrix4(toHand), THUMB_REST, { backDir: thumbUp });
    swipeDot.position.set(_tip.x, _tip.y, SCREEN_Z + 0.003);
    swipeDot.material.opacity = sw.contact * 0.7;
    swipeDot.visible = sw.contact > 0.02;
    return sw;
  }

  return { phoneRig, wristLocal, hand, update };
}
