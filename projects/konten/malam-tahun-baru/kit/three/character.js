// Karakter duduk bersandar: badan, leher, kepala dengan ekspresi (mata, alis, 4 bentuk mulut), rambut, dan kedua lengan.
import * as THREE from "three";
import { RoundedBoxGeometry } from "../../vendor/RoundedBoxGeometry.js";
import { clamp, lerp, smooth, std, V, alignLimb, part, ball, tube } from "./util.js";
import { createHand } from "./rigged-hand.js";
import { createArm } from "./arm.js";

/** tilt = kemiringan punggung dari tegak (rad); hips = posisi pinggul di dunia [x, y]. */
export function createCharacter(scene, { tilt = 0.42, hips = [0.07, 0.37] } = {}) {
  const charRoot = new THREE.Group();
  charRoot.position.set(-0.34, 0.50, 0.20);
  scene.add(charRoot);

  const shirtMat = std(0x4c5566, { roughness: 0.86 });
  const shirtDarkMat = std(0x3f4756, { roughness: 0.88 });
  const skinMat = std(0xf2c29d, { roughness: 0.54 });
  const skinWarmMat = std(0xecb590, { roughness: 0.56 });
  const skinDeepMat = std(0xe3ab87, { roughness: 0.58 });
  const lipMat = std(0xc27b6e, { roughness: 0.62 });
  const eyeWhiteMat = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.32, metalness: 0.0 });
  const eyeDarkMat = new THREE.MeshStandardMaterial({ color: 0x23202a, roughness: 0.25, metalness: 0.0 });
  const lashMat = new THREE.MeshStandardMaterial({ color: 0x2a2228, roughness: 0.5, metalness: 0.0 });
  const hairMat = std(0x262229, { roughness: 0.62 });
  const hairSoftMat = std(0x2f2a35, { roughness: 0.58 });
  // --- Skeleton (normal adult proportions, ONE hierarchical rig):
  //     bodyRig (hips on the mattress) -> torsoPivot (recline) -> torso lathe;
  //     torsoPivot -> neckBase -> neckPivot (kept upright in draw()) -> neck + collar + headJoint -> head.
  //     The whole upper body is scaled by RIG_SCALE; HEAD_SCALE keeps the head ~0.6 x torso length.
  const RIG_SCALE = 1.10;
  const TILT = tilt;          // duduk bersandar (~24 derajat dari tegak)
  const HEAD_SCALE = 0.68;    // slightly stylized head so the expression reads on a phone screen
  const NECK_TOP = 0.215;      // head joint height above the neck base (rig units) -> natural visible neck
  const NECK_LEAN = 0.10;     // upright neck leans slightly toward the phone (rad, world)
  const NECK_BEND = NECK_LEAN - 0.045; // head carried almost upright on the neck (world tilt ~ -0.045 rad)

  const bodyRig = new THREE.Group();
  bodyRig.position.set(hips[0] - charRoot.position.x, hips[1] - charRoot.position.y, 0.0);
  bodyRig.scale.setScalar(RIG_SCALE);
  charRoot.add(bodyRig);

  const torsoPivot = new THREE.Group();
  torsoPivot.rotation.z = TILT;
  bodyRig.add(torsoPivot);

  // One smooth tapered shirt torso (lathe) so waist, ribs, chest and shoulders read as a single body.
  const torsoProfile = [
    [0.090, -0.070],
    [0.150, 0.010],
    [0.196, 0.130],
    [0.228, 0.290],
    [0.256, 0.430],
    [0.266, 0.520],
    [0.246, 0.600],
    [0.202, 0.655],
    [0.146, 0.690],
    [0.080, 0.705],
  ].map(([r, y]) => new THREE.Vector3(r, y, 0));
  const torsoPts = new THREE.CatmullRomCurve3(torsoProfile, false, "catmullrom", 0.5)
    .getPoints(56)
    .map((p) => new THREE.Vector2(Math.max(0.002, p.x), p.y));
  const torso = new THREE.Mesh(new THREE.LatheGeometry(torsoPts, 48), shirtMat);
  torso.scale.set(0.86, 1.22, 1.34); // chest depth ~0.46, shoulder width ~0.71, torso length ~0.86 (x1.10 rig)
  torso.castShadow = true;
  torso.receiveShadow = true;
  torsoPivot.add(torso);

  // Neck base sits inside the shirt opening; neckPivot counter-rotates the torso recline in draw() so the
  // neck column stands naturally upright between the chest and the base of the skull.
  const neckBase = new THREE.Group();
  neckBase.position.set(0.018, 0.795, 0);
  torsoPivot.add(neckBase);

  const neckPivot = new THREE.Group();
  neckBase.add(neckPivot);

  // ONE smooth tapered neck: flares into the shirt at the base, slims toward the skull, and BOTH ends are
  // tucked deep inside the torso / head so no rim, gap or kink can ever show while the head moves.
  const neckProfile = [
    [0.030, -0.140],
    [0.080, -0.122],
    [0.104, -0.070],
    [0.110, -0.015],
    [0.112, 0.035],
    [0.111, 0.090],
    [0.108, 0.150],
    [0.105, 0.210],
    [0.102, 0.270],
    [0.084, 0.320],
    [0.030, 0.340],
  ].map(([r, y]) => new THREE.Vector3(r, y, 0));
  const neckPts = new THREE.CatmullRomCurve3(neckProfile, false, "catmullrom", 0.5)
    .getPoints(48)
    .map((p) => new THREE.Vector2(Math.max(0.002, p.x), p.y));
  const neck = new THREE.Mesh(new THREE.LatheGeometry(neckPts, 48), skinMat);
  neck.castShadow = true;
  neck.receiveShadow = true;
  neckPivot.add(neck);

  // Kerah: corong kain yang menyatu dengan leher (ikut bergerak bersamanya) lalu melebar masuk ke baju,
  // sehingga tidak ada kulit yang menyembul dan tidak terlihat seperti cincin lepas.
  const collarPts = [[0.165, -0.12], [0.15, -0.065], [0.134, -0.024], [0.121, 0.012], [0.117, 0.03], [0.108, 0.026]]
    .map(([r, y]) => new THREE.Vector2(r, y));
  const collar = new THREE.Mesh(new THREE.LatheGeometry(collarPts, 48), shirtDarkMat);
  collar.castShadow = true;
  neckPivot.add(collar);

  // Head joint: the head can only rotate around the top of the neck, it can never drift off the body.
  const headJoint = new THREE.Group();
  headJoint.position.set(0, NECK_TOP, 0);
  neckPivot.add(headJoint);

  const headGroup = new THREE.Group();
  headGroup.position.set(0, 0.334 * HEAD_SCALE, 0);
  headGroup.scale.setScalar(HEAD_SCALE);
  headJoint.add(headGroup);

  // --- Head: ONE seamless sculpted surface (cranium + brow + cheeks + jaw + chin), so no jaw seam can show.
  const sstep = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
  function sculptDir(ux, uy, uz, out = new THREE.Vector3()) {
    // u: direction on the unit sphere; returns head-local position (radii 0.378 x 0.417 x 0.367).
    let x = ux * 0.39, y = uy * 0.39, z = uz * 0.39;
    const low = sstep(0.10, -0.92, uy);            // 0 at mid-face -> 1 at the chin / under-jaw
    const front = sstep(-0.25, 0.70, ux);          // 0 at the back of the skull -> 1 on the face side
    const jaw = low * front;
    x += jaw * 0.074;                              // chin / jawline carried forward
    y -= jaw * 0.024 * (0.55 + 0.45 * front);      // soft chin drop
    z *= 1 - 0.085 * low * (0.40 + 0.60 * front);  // lower face slims toward the chin
    const cheek = sstep(0.14, -0.16, uy) * sstep(-0.64, -0.20, uy) * sstep(-0.25, 0.35, ux) * Math.max(0, uz);
    x += cheek * 0.009; z += cheek * 0.014;        // gentle cheek fullness
    const fore = sstep(0.18, 0.78, uy) * sstep(0.25, 0.92, ux);
    x -= fore * 0.011;                             // slightly flatter forehead -> nicer profile
    const lowBack = sstep(0.02, -0.80, uy) * sstep(0.02, -0.85, ux);
    x += lowBack * 0.034; y += lowBack * 0.016;    // tuck the lower-back under the hair / neck
    return out.set(x * 0.97, y * 1.07, z * 0.94);
  }
  function makeHeadGeometry() {
    const g = new THREE.SphereGeometry(1, 72, 56);
    const pos = g.attributes.position;
    const v = new THREE.Vector3();
    for (let i = 0; i < pos.count; i++) {
      v.fromBufferAttribute(pos, i);
      sculptDir(v.x, v.y, v.z, v);
      pos.setXYZ(i, v.x, v.y, v.z);
    }
    g.computeVertexNormals();
    return g;
  }
  function faceSurf(nx, ny, nz, lift = 0) {
    const n = new THREE.Vector3(nx, ny, nz).normalize();
    const p = sculptDir(n.x, n.y, n.z, new THREE.Vector3());
    const t1 = new THREE.Vector3().crossVectors(n, Math.abs(n.y) < 0.9 ? new THREE.Vector3(0, 1, 0) : new THREE.Vector3(1, 0, 0)).normalize();
    const t2 = new THREE.Vector3().crossVectors(n, t1).normalize();
    const e = 0.03;
    const a = sculptDir(n.x + t1.x * e, n.y + t1.y * e, n.z + t1.z * e, new THREE.Vector3());
    const b = sculptDir(n.x - t1.x * e, n.y - t1.y * e, n.z - t1.z * e, new THREE.Vector3());
    const c = sculptDir(n.x + t2.x * e, n.y + t2.y * e, n.z + t2.z * e, new THREE.Vector3());
    const d = sculptDir(n.x - t2.x * e, n.y - t2.y * e, n.z - t2.z * e, new THREE.Vector3());
    const nrm = new THREE.Vector3().crossVectors(a.sub(b), c.sub(d)).normalize();
    if (nrm.dot(n) < 0) nrm.negate();
    p.addScaledVector(nrm, lift);
    return { n: nrm, p };
  }
  const head = new THREE.Mesh(makeHeadGeometry(), skinMat);
  head.castShadow = true;
  head.receiveShadow = true;
  headGroup.add(head);

  const _upVec = new THREE.Vector3(0, 1, 0);
  function orientDecal(obj, n, roll = 0) {
    const right = new THREE.Vector3().crossVectors(_upVec, n).normalize();
    const up = new THREE.Vector3().crossVectors(n, right).normalize();
    obj.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(right, up, n));
    if (roll) obj.rotateZ(roll);
  }

  // Near ear (camera side) sitting on bare skin in front of the hairline, plus inner fold and tragus.
  const ear = new THREE.Mesh(new THREE.SphereGeometry(0.100, 24, 18), skinMat);
  ear.scale.set(0.52, 1.0, 0.40);
  ear.position.set(-0.058, -0.018, 0.352);
  ear.rotation.z = -0.10;
  ear.castShadow = true;
  headGroup.add(ear);
  const earInner = new THREE.Mesh(new THREE.SphereGeometry(0.055, 18, 14), skinDeepMat);
  earInner.scale.set(0.46, 0.80, 0.34);
  earInner.position.set(-0.054, -0.020, 0.388);
  headGroup.add(earInner);
  const tragus = new THREE.Mesh(new THREE.SphereGeometry(0.022, 12, 10), skinMat);
  tragus.position.set(-0.014, -0.030, 0.380);
  headGroup.add(tragus);
  const earL = ear.clone();
  earL.position.z = -0.352;
  headGroup.add(earL);
  const earInnerL = earInner.clone();
  earInnerL.position.z = -0.388;
  headGroup.add(earInnerL);

  // Profile nose pointing right toward the phone.
  const nose = new THREE.Mesh(new THREE.SphereGeometry(0.066, 22, 16), skinWarmMat);
  nose.scale.set(1.10, 0.90, 0.80);
  nose.position.set(0.358, -0.068, 0.080);
  nose.castShadow = true;
  headGroup.add(nose);

  // Near eye looking at the phone: soft almond white, dark iris, glint, upper lash line and a slim brow.
  const eyePt = faceSurf(0.72, 0.11, 0.66, 0.0);
  const eyeGroup = new THREE.Group();
  eyeGroup.position.copy(eyePt.p);
  orientDecal(eyeGroup, eyePt.n);
  headGroup.add(eyeGroup);

  const eyeWhite = new THREE.Mesh(new THREE.SphereGeometry(0.058, 24, 18), eyeWhiteMat);
  eyeWhite.scale.set(0.86, 0.70, 0.30);
  eyeGroup.add(eyeWhite);
  const iris = new THREE.Mesh(new THREE.SphereGeometry(0.033, 18, 14), eyeDarkMat);
  iris.scale.set(0.84, 0.96, 0.48);
  iris.position.set(0.013, -0.001, 0.012);
  eyeGroup.add(iris);
  const glint = new THREE.Mesh(new THREE.SphereGeometry(0.009, 10, 8), new THREE.MeshBasicMaterial({ color: 0xffffff }));
  glint.position.set(0.021, 0.010, 0.026);
  eyeGroup.add(glint);
  const lash = new THREE.Mesh(new THREE.TorusGeometry(0.052, 0.0072, 6, 22, Math.PI * 0.92), lashMat);
  lash.position.set(-0.002, 0.003, 0.004);
  lash.rotation.z = Math.PI * 0.04;
  lash.scale.set(1.0, 0.82, 1);
  eyeGroup.add(lash);

  const browPt = faceSurf(0.70, 0.30, 0.62, 0.004);
  const brow = new THREE.Mesh(new RoundedBoxGeometry(0.100, 0.024, 0.020, 3, 0.010), hairMat);
  brow.position.copy(browPt.p);
  orientDecal(brow, browPt.n, 0.07);
  headGroup.add(brow);

  // Mouth has four shapes so the face can follow the narration: smile, flat (absorbed), "o" (surprise), frown.
  const mouthPt = faceSurf(0.76, -0.34, 0.55, 0.004);
  const mouthGroup = new THREE.Group();
  mouthGroup.position.copy(mouthPt.p);
  orientDecal(mouthGroup, mouthPt.n);
  const mouthSmile = new THREE.Mesh(new THREE.TorusGeometry(0.044, 0.0085, 8, 22, Math.PI), lipMat);
  mouthSmile.rotation.z = Math.PI;
  mouthSmile.position.set(0, 0.014, 0);
  const mouthFlat = new THREE.Mesh(new THREE.CapsuleGeometry(0.0085, 0.056, 4, 8), lipMat);
  mouthFlat.rotation.z = Math.PI / 2;
  const mouthO = new THREE.Group();
  const mouthORim = new THREE.Mesh(new THREE.TorusGeometry(0.026, 0.010, 10, 22), lipMat);
  const mouthOHole = new THREE.Mesh(new THREE.CircleGeometry(0.024, 20), new THREE.MeshBasicMaterial({ color: 0x5a2f2c }));
  mouthOHole.position.z = 0.002;
  mouthO.add(mouthORim, mouthOHole);
  mouthO.scale.set(1.0, 1.30, 1);
  const mouthFrown = new THREE.Mesh(new THREE.TorusGeometry(0.042, 0.0085, 8, 22, Math.PI), lipMat);
  mouthFrown.position.set(0, -0.024, 0);
  mouthGroup.add(mouthSmile, mouthFlat, mouthO, mouthFrown);
  headGroup.add(mouthGroup);
  mouthFlat.visible = mouthO.visible = mouthFrown.visible = false; // bawaan: tersenyum
  const mouths = { smile: mouthSmile, flat: mouthFlat, o: mouthO, frown: mouthFrown };
  const browBase = { p: brow.position.clone(), q: brow.quaternion.clone() };

  // --- Hair: fitted shell grown from the scalp with a smooth custom hairline (sweeps over the crown,
  //     arcs just above the ear and tucks behind it at the nape) instead of a tilted helmet cap.
  const HAIRLINE_R = [
    [0, 1.0], [46, 1.0], [52, 0.990], [58, 0.935], [65, 0.82], [73, 0.66], [82, 0.50], [90, 0.395],
    [97, 0.335], [103, 0.315], [112, 0.325], [125, 0.355], [140, 0.385], [155, 0.412], [170, 0.438],
    [185, 0.462], [200, 0.492], [215, 0.545], [228, 0.625], [240, 0.745], [250, 0.855], [258, 0.935],
    [265, 0.985], [272, 1.0], [290, 1.0], [360, 1.0],
  ];
  function hairlineAt(alphaDeg) {
    const a = ((alphaDeg % 360) + 360) % 360;
    let i = 0;
    while (i < HAIRLINE_R.length - 2 && HAIRLINE_R[i + 1][0] < a) i++;
    const [a0, r0] = HAIRLINE_R[i];
    const [a1, r1] = HAIRLINE_R[i + 1];
    const t = clamp((a - a0) / (a1 - a0), 0, 1);
    return r0 + (r1 - r0) * (t * t * (3 - 2 * t));
  }
  function makeHairGeometry() {
    const NA = 132, NV = 34;
    const pos = [];
    const idx = [];
    const v = new THREE.Vector3();
    for (let ia = 0; ia <= NA; ia++) {
      const alpha = (ia / NA) * Math.PI * 2;
      const rh = hairlineAt((ia / NA) * 360);
      const phiH = Math.asin(clamp(rh, 0.001, 0.999));
      const phiF = Math.PI - phiH;
      for (let iv = 0; iv <= NV; iv++) {
        const uv = iv / NV;
        const phi = phiH + (phiF - phiH) * uv;
        const sx = Math.sin(phi) * Math.cos(alpha);
        const sy = Math.sin(phi) * Math.sin(alpha);
        const sz = Math.cos(phi);
        sculptDir(sx, sy, sz, v);
        const edge = Math.min(uv, 1 - uv);
        const grow = sstep(0.0, 0.14, edge);              // rim tucks inside the scalp, then swells
        const crown = sstep(0.15, 0.95, sy) * 0.055;      // extra volume over the crown
        const back = sstep(-0.10, -0.95, sx) * 0.075;     // fuller swept-back mass at the occiput
        const side = Math.abs(sz) * 0.012;
        const infl = -0.045 + (0.072 + crown + back + side) * grow;
        v.multiplyScalar(1 + infl);
        pos.push(v.x, v.y, v.z);
      }
    }
    for (let ia = 0; ia < NA; ia++) {
      for (let iv = 0; iv < NV; iv++) {
        const a = ia * (NV + 1) + iv;
        const b = (ia + 1) * (NV + 1) + iv;
        idx.push(a, a + 1, b + 1, a, b + 1, b);
      }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
    g.setIndex(idx);
    g.computeVertexNormals();
    return g;
  }
  const hair = new THREE.Mesh(makeHairGeometry(), hairMat);
  hair.castShadow = true;
  headGroup.add(hair);

  // Swept fringe: one smooth tapered side-swept lock lying over the front hairline toward the temple.
  function makeLockGeometry(dirs, radii, segs = 28, radial = 14, thick = 0.55) {
    const pts = dirs.map(([x, y, z]) => sculptDir(x, y, z, new THREE.Vector3()).multiplyScalar(1.085));
    const curve = new THREE.CatmullRomCurve3(pts, false, "catmullrom", 0.5);
    const pos = [], idx = [];
    const P = new THREE.Vector3(), T = new THREE.Vector3(), R = new THREE.Vector3(), S = new THREE.Vector3(), R2 = new THREE.Vector3();
    for (let i = 0; i <= segs; i++) {
      const u = i / segs;
      curve.getPointAt(u, P);
      curve.getTangentAt(u, T).normalize();
      R.copy(P).normalize();
      S.crossVectors(R, T).normalize();
      R2.crossVectors(T, S).normalize();
      const fu = u * (radii.length - 1);
      const k = Math.min(radii.length - 2, Math.floor(fu));
      const r = lerp(radii[k], radii[k + 1], smooth(fu - k));
      for (let j = 0; j <= radial; j++) {
        const a = (j / radial) * Math.PI * 2;
        const ca = Math.cos(a) * r, sa = Math.sin(a) * r * thick;
        pos.push(P.x + S.x * ca + R2.x * sa, P.y + S.y * ca + R2.y * sa, P.z + S.z * ca + R2.z * sa);
      }
    }
    for (let i = 0; i < segs; i++) {
      for (let j = 0; j < radial; j++) {
        const a = i * (radial + 1) + j, b = (i + 1) * (radial + 1) + j;
        idx.push(a, a + 1, b, b, a + 1, b + 1);
      }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
    g.setIndex(idx);
    g.computeVertexNormals();
    return g;
  }
  const fringe = new THREE.Mesh(
    makeLockGeometry(
      [
        [0.02, 0.90, 0.30],
        [0.20, 0.87, 0.34],
        [0.44, 0.76, 0.36],
        [0.66, 0.60, 0.36],
        [0.83, 0.42, 0.34],
        [0.90, 0.24, 0.31],
      ],
      [0.014, 0.046, 0.064, 0.060, 0.040, 0.010]
    ),
    hairSoftMat
  );
  fringe.castShadow = true;
  headGroup.add(fringe);

  // Low bun resting toward the pillow, finished with a small orange tie (brand accent).
  const bun = new THREE.Mesh(new THREE.SphereGeometry(0.185, 28, 22), hairMat);
  bun.scale.set(1.08, 0.95, 0.94);
  bun.position.set(-0.475, 0.085, -0.060);
  bun.castShadow = true;
  headGroup.add(bun);

  const bunTie = new THREE.Mesh(
    new THREE.TorusGeometry(0.108, 0.030, 10, 26),
    std(0xffa726, { roughness: 0.45, metalness: 0.05 })
  );
  bunTie.position.set(-0.392, 0.070, -0.058);
  bunTie.rotation.y = Math.PI / 2;
  bunTie.rotation.x = 0.20;
  headGroup.add(bunTie);

  return {
    torsoPivot, neckPivot, headJoint, headGroup, eyeGroup, iris, brow, browBase, mouths,
    skinMat, shirtMat, TILT, NECK_LEAN, NECK_BEND,
  };
}

/** Lengan kanan memegang benda (mis. HP), lengan kiri beristirahat lalu bisa naik ke dahi. */
export function createArms(scene, { torsoPivot, headGroup, skinMat, shirtMat }) {
  const armMat = skinMat;
  const _up = V(0, 1, 0);
  // Right arm: shoulder from the torso rig, elbow resting on the blanket, wrist at the phone.
  const RIGHT_SHOULDER_LOCAL = V(0.012, 0.622, 0.272);
  const elbowBase = V(0.51, 0.67, 0.50);
  const shoulderWorld = V(0, 0, 0), elbowPos = elbowBase.clone();
  const _armA = V(0, 0, 0), _armDir = V(0, 0, 0);
  const sleeveCapR = ball(scene, 0.118, shirtMat);
  const sleeveR = part(scene, new THREE.CylinderGeometry(0.112, 0.118, 1, 24), shirtMat);
  let armR = null; // dibuat saat tangan pemegang HP diketahui

  // Left (far) arm: rests in the lap, comes up to the forehead when she realises the tasks piled up.
  const LEFT_SHOULDER_LOCAL = V(0.012, 0.622, -0.272);
  const shoulderL = V(0, 0, 0), elbowL = V(0, 0, 0), wristL = V(0, 0, 0), _foreheadW = V(0, 0, 0);
  const sleeveCapL = ball(scene, 0.118, shirtMat);
  const sleeveL = part(scene, new THREE.CylinderGeometry(0.112, 0.118, 1, 24), shirtMat);
  const leftHand = createHand(armMat, { mirror: true });
  const handL = leftHand.group;
  scene.add(handL);

  // Pose memegang dahi, dihitung sekali dalam ruang kepala. Kepala + rambut + poni dianggap elipsoid SHELL;
  // telapak menempel di luarnya dan tiap jari melengkung mengikuti permukaannya.
  const SHELL = V(0.465, 0.5, 0.45);
  const HEAD_SCALE = headGroup.getWorldScale(V(1, 1, 1)).x; // meter tangan -> ruang kepala
  const unit = leftHand.group.scale.y / HEAD_SCALE;
  const PHI = 0.48; // titik tempel telapak, dari depan wajah ke arah ubun-ubun (rad)
  const touch = V(SHELL.x * Math.cos(PHI), SHELL.y * Math.sin(PHI), 0.03);
  const outward = V(Math.cos(PHI) / SHELL.x, Math.sin(PHI) / SHELL.y, 0).normalize();
  const upward = V(-outward.y, outward.x, 0); // arah jari: menyusur dahi ke atas
  const holdWrist = touch.clone().addScaledVector(outward, 0.013 * unit).addScaledVector(upward, -0.075 * unit);
  const holdBasis = new THREE.Matrix4().makeBasis(upward.clone().cross(outward.clone().negate()), upward, outward.clone().negate());
  const holdQuat = new THREE.Quaternion().setFromRotationMatrix(holdBasis);
  const toHead = new THREE.Matrix4().compose(holdWrist, holdQuat, V(-unit, unit, unit));
  const fromHead = toHead.clone().invert();
  const level = (p, pad) => V(p.x / (SHELL.x + pad), p.y / (SHELL.y + pad), p.z / (SHELL.z + pad)).length();
  const SKIN = 0.0085 * unit; // setengah tebal jari
  const inside = (p) => {
    const k = level(p.applyMatrix4(toHead), SKIN);
    return k >= 1 ? 0 : ((1 - k) * SHELL.x) / unit;
  };
  const FINGERS = ["index", "middle", "ring", "pinky", "thumb"];
  const relaxed = FINGERS.map((name, i) => (name === "thumb" ? [0, 0, 0, 0.15, 0.2] : [0.2 + i * 0.05, 0, 0.3 + i * 0.05, 0.2]));
  const holding = FINGERS.map((name, i) => {
    // sasaran: ujung jari lurus diproyeksikan ke permukaan kepala
    const tip = leftHand.tipAt(name, name === "thumb" ? [0, 0, 0, 0.1, 0.1] : [0.25, 0, 0.3, 0.15]).applyMatrix4(toHead);
    tip.multiplyScalar(1 / level(tip, SKIN));
    const rest = name === "thumb" ? [0, 0, 0, 0.1, 0.15] : [0.2, 0, 0.35, 0.2];
    return leftHand.reach(name, tip.applyMatrix4(fromHead), rest, { block: inside, stiff: 0.12 });
  });
  const armL = createArm(scene, armMat, leftHand, [0.066, 0.082, 0.08, 0.092]);

  function sleeve(cap, tubeMesh, shoulder, elbow) {
    _armDir.subVectors(elbow, shoulder).normalize();
    cap.position.copy(shoulder);
    tubeMesh.position.copy(shoulder).addScaledVector(_armDir, 0.115);
    tubeMesh.scale.set(1, 0.29, 1);
    tubeMesh.quaternion.setFromUnitVectors(_up, _armDir);
    return _armA.copy(shoulder).addScaledVector(_armDir, 0.17);
  }

  // tangan kiri di pangkuan: jari ke depan, telapak ke bawah
  const REST_QUAT = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(V(0, 0, 1), V(1, 0, 0), V(0, 1, 0)));
  const FOREARM = 0.5, MAX_WRIST = 0.2; // panjang lengan bawah (dunia) dan tekukan pergelangan terbesar (rad)
  /** Geser siku supaya lengan bawah segaris dengan tangan, paling jauh menyimpang MAX_WRIST. */
  function alignElbow(hand, elbow, limit = MAX_WRIST) {
    const wrist = V(0, 0, 0).applyMatrix4(hand.group.matrixWorld);
    const along = V(0, -1, 0).transformDirection(hand.group.matrixWorld);
    const want = elbow.clone().sub(wrist).normalize();
    const angle = along.angleTo(want);
    if (angle > limit) {
      const axis = along.clone().cross(want).normalize();
      want.copy(along).applyAxisAngle(axis, limit);
    }
    elbow.copy(wrist).addScaledVector(want, FOREARM);
  }

  function sync(raise, phone) {
    scene.updateMatrixWorld(true); // body rig + phone rig current for this frame
    alignElbow(phone.hand, elbowPos);
    elbowPos.y = Math.max(elbowPos.y, 0.67); // siku bertumpu di atas selimut, tidak tenggelam
    shoulderWorld.copy(RIGHT_SHOULDER_LOCAL).applyMatrix4(torsoPivot.matrixWorld);
    const startR = sleeve(sleeveCapR, sleeveR, shoulderWorld, elbowPos).clone();
    armR ??= createArm(scene, armMat, phone.hand, [0.066, 0.084, 0.082, 0.095]);
    armR.update(elbowPos, startR);

    shoulderL.copy(LEFT_SHOULDER_LOCAL).applyMatrix4(torsoPivot.matrixWorld);
    _foreheadW.copy(holdWrist).applyMatrix4(headGroup.matrixWorld);
    wristL.set(0.30, 0.47, -0.10).lerp(_foreheadW, raise);
    wristL.x += Math.sin(raise * Math.PI) * 0.05;
    wristL.z -= Math.sin(raise * Math.PI) * 0.12; // naik di sisi jauh, tidak menabrak HP maupun wajah
    handL.position.copy(wristL);
    const rise = headGroup.getWorldQuaternion(new THREE.Quaternion()).multiply(holdQuat);
    handL.quaternion.copy(REST_QUAT).slerp(rise, smooth(raise));
    handL.updateMatrixWorld(true);
    FINGERS.forEach((name, i) => leftHand.bend(name, relaxed[i].map((v, k) => lerp(v, holding[i][k], raise))));
    elbowL.set(-0.02, 0.74, -0.22).lerp(V(wristL.x - 0.16, wristL.y - 0.5, -0.12), raise);
    if (raise > 0) alignElbow(leftHand, elbowL, lerp(1.0, 0.3, raise));
    const startL = sleeve(sleeveCapL, sleeveL, shoulderL, elbowL).clone();
    armL.update(elbowL, startL);
  }

  return { elbowBase, elbowPos, sync };
}
