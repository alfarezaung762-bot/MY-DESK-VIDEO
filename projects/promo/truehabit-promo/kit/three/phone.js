// HP yang dipegang satu tangan: telapak + 4 jari di belakang, hanya jempol menyentuh layar.
// Jempol, titik sentuh, dan isi feed membaca tabel geseran (swipes) yang sama sehingga selalu sinkron.
import * as THREE from "three";
import { RoundedBoxGeometry } from "../../vendor/RoundedBoxGeometry.js";
import { seg, smooth, std, V } from "./util.js";
import { makeFeedCanvas } from "./textures.js";
import { createSdfMesh } from "./sdf.js";
import { gripWrist, gripShapes, thumbJoint } from "./hands.js";

/**
 * swipes: daftar [mulai_detik, lama_detik] untuk tiap geseran ke atas.
 */
export function createHandPhone(scene, { skinMat, swipes, scale = 0.48 }) {
  const SWIPES = swipes;
  // The phone is held like a real phone: palm and four fingers BEHIND it (fingertips wrap the far edge),
  // only the thumb touches the screen. Thumb, touch dot and feed all read the same SWIPES table.
  const PHONE_SCALE = scale;
  const K = scale / 0.72; // tangan mengikuti ukuran HP
  const RK = Math.min(1, K * 1.1); // tebal jari tidak ikut mengecil penuh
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
    new THREE.CircleGeometry(0.052 * K, 24),
    new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.75, depthWrite: false, toneMapped: false })
  );
  phoneRig.add(swipeDot);

  const wristLocal = gripWrist(K);
  const hand = createSdfMesh(skinMat, {
    min: [-0.39, -0.78, -0.22].map((v) => v * K - 0.02),
    max: [0.5, -0.12, 0.2].map((v) => v * K + 0.02),
    cell: 0.0095 * RK,
  });
  phoneRig.add(hand.mesh);
  const nail = new THREE.Mesh(new THREE.SphereGeometry(0.023 * RK, 20, 14), std(0xf6d3c0, { roughness: 0.28 }));
  nail.scale.set(0.92, 1.4, 0.36);
  phoneRig.add(nail);

  const TIP_Z = SCREEN_Z + 0.0345 * RK;
  const LIFT = 0.028 * K;
  const tipLow = V(0.105 * K, -0.33 * K, TIP_Z), tipHigh = V(0.1 * K, -0.205 * K, TIP_Z);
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
    swipeDot.position.set(_tip.x, _tip.y, SCREEN_Z + 0.003);
    swipeDot.material.opacity = sw.contact * 0.7;
    swipeDot.visible = sw.contact > 0.02;
    return sw;
  }

  let shaped = "";
  /** Bentuk ulang tangan. Panggil setelah posisi HP dan siku untuk frame ini ditetapkan. */
  function shapeHand(elbowWorld) {
    phoneRig.updateMatrixWorld(true);
    const armDir = phoneRig.worldToLocal(elbowWorld.clone()).sub(wristLocal).normalize();
    const key = [_tip.x, _tip.y, _tip.z, armDir.x, armDir.y, armDir.z].map((v) => v.toFixed(3)).join();
    if (key === shaped) return;
    shaped = key;
    hand.build(gripShapes(_tip, armDir, K, RK));
    const along = _tip.clone().sub(thumbJoint(_tip, K)).normalize();
    const out = V(0.25, 0.3, 1);
    out.addScaledVector(along, -out.dot(along)).normalize();
    nail.position.copy(_tip).addScaledVector(along, -0.006 * RK).addScaledVector(out, 0.031 * RK);
    nail.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(along.clone().cross(out), along, out));
  }

  return { phoneRig, wristLocal, update, shapeHand };
}
