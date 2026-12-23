import { THREE, rbox, std, addMesh, addSprite, canvasTex, roundRect, makeDiscSign, makeRectSign, signMat, rng, clamp } from "./lib.js";
import { S, glowMat } from "./vehicles.js";

/* ============================================================
   Road cones
   ============================================================ */
const coneMat = std(0xf4672a, { roughness: 0.52, metalness: 0.05, envMapIntensity: 0.7 });
const coneBaseMat = std(0xb8451b, { roughness: 0.75, metalness: 0.05 });
const coneBandMat = std(0xf6f0e4, { roughness: 0.32, metalness: 0.05, emissive: 0x3a3830, emissiveIntensity: 0.6, envMapIntensity: 0.8 });
const coneBodyGeo = new THREE.ConeGeometry(0.21, 0.8, 18, 1, false);
const coneBandGeo = new THREE.CylinderGeometry(0.074, 0.118, 0.16, 18, 1, true);
const coneBaseGeo = rbox(0.56, 0.09, 0.56, 0.04, 2);
export function buildCone(x = 0, z = 0, scale = 1) {
  const g = new THREE.Group();
  const base = new THREE.Mesh(coneBaseGeo, coneBaseMat); base.position.y = 0.045; base.castShadow = true; base.receiveShadow = true; g.add(base);
  const body = new THREE.Mesh(coneBodyGeo, coneMat); body.position.y = 0.49; body.castShadow = true; g.add(body);
  const band = new THREE.Mesh(coneBandGeo, coneBandMat); band.position.y = 0.555; g.add(band);
  g.position.set(x, 0, z); g.scale.setScalar(scale);
  return g;
}

/* ============================================================
   Warning triangle (origin at its centroid; caller lifts it)
   ============================================================ */
export function buildTriangle() {
  const g = new THREE.Group();
  const red = std(0xf23c2e, { roughness: 0.42, metalness: 0.12, emissive: 0x4a0d07, emissiveIntensity: 0.75 });
  const innerMat = std(0xffc061, { roughness: 0.3, emissive: 0xff8a2a, emissiveIntensity: 1.25, side: THREE.DoubleSide });
  const side = 1.08, R = side / Math.sqrt(3);
  const v = [new THREE.Vector2(0, R), new THREE.Vector2(-side / 2, -R / 2), new THREE.Vector2(side / 2, -R / 2)];
  const barGeo = new THREE.CylinderGeometry(0.075, 0.075, side + 0.02, 10);
  for (let i = 0; i < 3; i++) {
    const a = v[i], b = v[(i + 1) % 3];
    const bar = new THREE.Mesh(barGeo, red);
    bar.position.set((a.x + b.x) / 2, (a.y + b.y) / 2, 0);
    bar.rotation.z = Math.atan2(b.y - a.y, b.x - a.x) - Math.PI / 2;
    bar.castShadow = true; g.add(bar);
  }
  const shape = new THREE.Shape();
  const k = 0.58;
  shape.moveTo(v[0].x * k, v[0].y * k); shape.lineTo(v[1].x * k, v[1].y * k); shape.lineTo(v[2].x * k, v[2].y * k); shape.closePath();
  const plate = new THREE.Mesh(new THREE.ShapeGeometry(shape), innerMat); plate.position.z = 0.012; g.add(plate);
  const legMat = std(0x30364a, { roughness: 0.6, metalness: 0.45 });
  for (const sx of [-1, 1]) {
    const leg = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.62, 8), legMat);
    leg.position.set(sx * 0.34, -R / 2 - 0.24, 0.02); leg.rotation.z = sx * 0.3; leg.castShadow = true; g.add(leg);
  }
  g.userData.innerMat = innerMat; g.userData.redMat = red;
  return g;
}

/* ============================================================
   Signs
   ============================================================ */
export function buildSign(o = {}) {
  const { tex, shape = "disc", w = 1.3, h = 1.3, poleH = 2.7, poleMat = std(0x7a8498, { roughness: 0.5, metalness: 0.55 }), back = std(0x566078, { roughness: 0.5, metalness: 0.6 }) } = o;
  const g = new THREE.Group();
  const post = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.075, poleH, 10), poleMat);
  post.position.y = poleH / 2; post.castShadow = true; g.add(post);
  const faceGeo = shape === "disc" ? new THREE.CircleGeometry(w / 2, 40) : new THREE.PlaneGeometry(w, h);
  const face = new THREE.Mesh(faceGeo, signMat(tex, o.emissive ?? 0.3));
  face.position.set(0, poleH + (shape === "disc" ? w * 0.42 : h * 0.42), 0.035); g.add(face);
  const backGeo = shape === "disc" ? new THREE.CircleGeometry(w / 2, 40) : new THREE.PlaneGeometry(w, h);
  const backMesh = new THREE.Mesh(backGeo, back);
  backMesh.rotation.y = Math.PI; backMesh.position.copy(face.position); backMesh.position.z = 0.025; g.add(backMesh);
  return g;
}

export function addSpeedSign(parent, x, z, kind = "speed80", scale = 1, ry = 0) {
  const tex = makeDiscSign(kind);
  const s = buildSign({ tex, shape: "disc", w: 1.5 * scale, poleH: 3.15 * scale });
  s.position.set(x, 0, z); s.rotation.y = ry; parent.add(s);
  return s;
}

/* ============================================================
   Barriers
   ============================================================ */
export function buildStripedBarrier(len = 3.0) {
  const g = new THREE.Group();
  const blocks = Math.round(len / 0.5);
  const red = std(0xe64a3a, { roughness: 0.5 }), white = std(0xf6f1e4, { roughness: 0.5 });
  for (let i = 0; i < blocks; i++) {
    const m = addMesh(g, rbox(0.48, 0.78, 0.42, 0.12, 2), i % 2 ? white : red, -len / 2 + 0.25 + i * 0.5, 0.42, 0);
    m.receiveShadow = true;
  }
  // small amber beacon on top center
  const bm = std(0xffb02e, { emissive: 0xff8a12, emissiveIntensity: 2.6, roughness: 0.3 });
  addMesh(g, rbox(0.22, 0.2, 0.22, 0.07, 2), bm, 0, 0.95, 0, { cast: false });
  addSprite(g, glowMat(0xffa026, 0.85), 0, 0.98, 0, 1.4);
  g.userData.beacon = bm;
  return g;
}

export function buildJerseyBarrier(len = 3.0, color = 0xb9c1d0) {
  const g = new THREE.Group();
  const m = std(color, { roughness: 0.85, metalness: 0.03 });
  addMesh(g, rbox(len, 0.34, 0.62, 0.1, 2), m, 0, 0.17, 0, { recv: true });
  addMesh(g, rbox(len, 0.55, 0.34, 0.1, 2), m, 0, 0.55, 0, { recv: true });
  return g;
}

/* ============================================================
   Stylized characters (rounded, toy-like CGI people)
   ============================================================ */
const _eyeGeo = new THREE.SphereGeometry(0.05, 10, 8);
const _handGeo = new THREE.SphereGeometry(0.11, 12, 10);
const _eyeMat = std(0x1b1b25, { roughness: 0.4 });
const _stripeMat = std(0xeaf4ff, { roughness: 0.32, metalness: 0.25, emissive: 0xbfe0ff, emissiveIntensity: 0.85 });

export function buildPerson(o = {}) {
  const { shirt = 0xf25b4b, pants = 0x283452, skin = 0xf4c294, hair = 0x3a251c, vest = false, cap = null, capColor = 0x22335c, shoes = 0x1c1f2b, sit = false, scale = 1, longSleeve = false } = o;
  const g = new THREE.Group();
  const upper = new THREE.Group(); g.add(upper);
  const shirtM = std(shirt, { roughness: 0.62 });
  const pantsM = std(pants, { roughness: 0.68 });
  const skinM = std(skin, { roughness: 0.62 });
  const shoeM = std(shoes, { roughness: 0.55 });

  // legs (pivot at hips)
  const legs = [];
  for (const sx of [-1, 1]) {
    const pivot = new THREE.Group(); pivot.position.set(sx * 0.155, 0.88, 0); upper.add(pivot);
    addMesh(pivot, rbox(0.22, 0.74, 0.25, 0.1, 2), pantsM, 0, -0.36, 0);
    addMesh(pivot, rbox(0.24, 0.14, 0.36, 0.06, 2), shoeM, 0, -0.74, -0.055);
    legs.push(pivot);
  }
  // torso
  addMesh(upper, rbox(0.62, 0.64, 0.4, 0.18, 3), shirtM, 0, 1.16, 0);
  let vestMat = null;
  const stripes = [];
  if (vest) {
    vestMat = std(0xd6ff3c, { roughness: 0.55, emissive: 0x3d4d00, emissiveIntensity: 0.35 });
    addMesh(upper, rbox(0.66, 0.58, 0.44, 0.19, 2), vestMat, 0, 1.16, 0);
    for (const y of [1.05, 1.25]) stripes.push(addMesh(upper, rbox(0.675, 0.075, 0.454, 0.03, 2), _stripeMat, 0, y, 0, { cast: false }));
    for (const sx of [-1, 1]) stripes.push(addMesh(upper, rbox(0.075, 0.55, 0.454, 0.03, 2), _stripeMat, sx * 0.165, 1.16, 0, { cast: false }));
  }
  // arms
  const armM = longSleeve || vest ? shirtM : skinM;
  const arms = [];
  for (const sx of [-1, 1]) {
    const pivot = new THREE.Group(); pivot.position.set(sx * 0.405, 1.38, 0); upper.add(pivot);
    if (vest) addMesh(pivot, rbox(0.2, 0.34, 0.22, 0.09, 2), vestMat, 0, -0.13, 0);
    addMesh(pivot, rbox(0.18, 0.56, 0.2, 0.09, 2), armM, 0, -0.3, 0);
    addMesh(pivot, _handGeo, skinM, 0, -0.62, 0, { cast: false });
    pivot.rotation.z = sx * 0.1;
    arms.push(pivot);
  }
  // head
  const head = new THREE.Group(); head.position.set(0, 1.72, 0); upper.add(head);
  addMesh(head, rbox(0.46, 0.46, 0.44, 0.2, 3), skinM, 0, 0.02, 0);
  for (const sx of [-1, 1]) addMesh(head, _eyeGeo, _eyeMat, sx * 0.1, 0.05, -0.218, { cast: false });
  // tiny nose + rosy cheeks for warmth
  addMesh(head, rbox(0.065, 0.055, 0.07, 0.03, 2), std(0xe8a377, { roughness: 0.6 }), 0, -0.04, -0.235, { cast: false });
  if (cap) {
    const capM = std(capColor, { roughness: 0.55 });
    addMesh(head, new THREE.CylinderGeometry(0.235, 0.255, 0.17, 16), capM, 0, 0.27, 0);
    addMesh(head, rbox(0.4, 0.055, 0.26, 0.05, 2), capM, 0, 0.195, -0.27);
    addMesh(head, rbox(0.13, 0.11, 0.04, 0.03, 2), std(cap === "officer" ? 0xe6b23a : 0xffffff, { roughness: 0.4, metalness: 0.2 }), 0, 0.285, -0.245, { cast: false });
  } else {
    const hairM = std(hair, { roughness: 0.85 });
    addMesh(head, rbox(0.5, 0.2, 0.48, 0.1, 2), hairM, 0, 0.23, 0.015);
    addMesh(head, rbox(0.5, 0.3, 0.16, 0.08, 2), hairM, 0, 0.06, 0.19);
    if (o.longHair) addMesh(head, rbox(0.2, 0.42, 0.34, 0.1, 2), hairM, 0, -0.14, 0.2);
  }
  if (sit) {
    upper.position.y = -0.44;
    legs[0].rotation.x = 1.32; legs[1].rotation.x = 1.32;
    legs[0].rotation.z = 0.08; legs[1].rotation.z = -0.08;
  }
  g.scale.setScalar(scale);
  return { group: g, upper, armL: arms[0], armR: arms[1], legL: legs[0], legR: legs[1], head, vestMat, stripes, height: 1.98 * scale };
}

/* attach a glowing phone to a hand pivot (armR/armL) */
export function addPhone(armPivot, mirror = 1) {
  const ph = new THREE.Group();
  addMesh(ph, rbox(0.19, 0.34, 0.035, 0.02, 2), S.dark, 0, 0, 0, { cast: false });
  const screenM = new THREE.MeshBasicMaterial({ color: 0xa9f2ff });
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(0.15, 0.28), screenM);
  scr.position.z = 0.022; ph.add(scr);
  ph.position.set(mirror * 0.02, -0.66, -0.06);
  armPivot.add(ph);
  const gm = glowMat(0x7ee8ff, 0.95);
  addSprite(ph, gm, 0, 0, 0.05, 1.05);
  const waveMat = new THREE.MeshBasicMaterial({ color: 0x7ee8ff, transparent: true, opacity: 0.5, side: THREE.DoubleSide, depthWrite: false });
  const waves = [];
  for (let i = 0; i < 2; i++) {
    const w = new THREE.Mesh(new THREE.TorusGeometry(0.24 + i * 0.13, 0.018, 6, 28), waveMat.clone());
    w.rotation.x = -0.7; w.position.set(0, 0.05, 0.06); ph.add(w); waves.push(w);
  }
  return { group: ph, screenM, glowM: gm, waves };
}

/* picnic rug with simple pattern */
export function buildPicnicRug(w = 2.15, d = 1.45) {
  const tex = canvasTex(512, 340, (x, W, H) => {
    x.fillStyle = "#f5ead6"; x.fillRect(0, 0, W, H);
    const n = 8, m = 5, cw = W / n, ch = H / m;
    for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) {
      if ((i + j) % 2 === 0) {
        x.fillStyle = "#e85a4a"; x.fillRect(i * cw, j * ch, cw, ch);
        x.fillStyle = "rgba(255,255,255,0.25)"; x.fillRect(i * cw + cw * 0.42, j * ch + ch * 0.42, cw * 0.16, ch * 0.16);
      }
    }
    x.strokeStyle = "rgba(90,40,20,0.25)"; x.lineWidth = 10; x.strokeRect(5, 5, W - 10, H - 10);
  });
  const g = new THREE.Group();
  const mat = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.86, metalness: 0, side: THREE.DoubleSide }));
  mat.rotation.x = -Math.PI / 2; mat.receiveShadow = true; mat.position.y = 0.025;
  g.add(mat);
  return g;
}

/* wicker picnic basket with lid + goodies */
export function buildBasket() {
  const g = new THREE.Group();
  const wicker = std(0xb97b3e, { roughness: 0.82, metalness: 0.02 });
  const wickerD = std(0x8d5a2b, { roughness: 0.86 });
  addMesh(g, rbox(0.76, 0.42, 0.5, 0.1, 2), wicker, 0, 0.21, 0);
  addMesh(g, rbox(0.82, 0.1, 0.56, 0.05, 2), wickerD, 0, 0.46, 0);
  const handle = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.035, 8, 20, Math.PI), wickerD);
  handle.position.set(0, 0.5, 0); handle.castShadow = true; g.add(handle);
  const stripe = std(0xf4ead2, { roughness: 0.7 });
  addMesh(g, rbox(0.78, 0.08, 0.52, 0.03, 2), stripe, 0, 0.24, 0, { cast: false });
  addMesh(g, rbox(0.2, 0.1, 0.22, 0.04, 2), std(0xe9573f, { roughness: 0.5 }), 0.02, 0.53, -0.02, { cast: false });
  return g;
}
