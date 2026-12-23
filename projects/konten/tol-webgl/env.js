import { THREE, rbox, std, addMesh, addSprite, rnd, rr, makeAsphaltTexture, makeWindowsTexture, makeGantryTex, makeBillboardTexture, makeDiscSign, signMat } from "./lib.js";
import { S } from "./vehicles.js";

/* ============================================================
   Shared toll-road world (one base for every beat)
   Local coordinates match the pilot: lanes at x = -3.425 / 0.05 / 3.55,
   emergency shoulder around x = 7.15, traffic travels toward -z.
   ============================================================ */
export function buildHighwayBase() {
  const group = new THREE.Group();
  const parts = {};
  const m4 = new THREE.Matrix4();

  /* ground + asphalt */
  const grass = new THREE.Mesh(new THREE.PlaneGeometry(560, 560), std(0x233f37, { roughness: 1 }));
  grass.rotation.x = -Math.PI / 2; grass.position.set(0, -0.09, -70); grass.receiveShadow = true; group.add(grass);

  const asphaltTex = makeAsphaltTexture(); asphaltTex.repeat.set(4, 64);
  const road = new THREE.Mesh(new THREE.PlaneGeometry(15.5, 236), std(0xffffff, { map: asphaltTex, roughness: 0.8, metalness: 0.08, envMapIntensity: 0.5 }));
  road.rotation.x = -Math.PI / 2; road.position.set(1.35, 0, -72); road.receiveShadow = true; group.add(road);

  const curbMat = std(0x8790a8, { roughness: 0.9, metalness: 0.02 });
  parts.curbL = new THREE.Group(); group.add(parts.curbL);
  parts.curbR = new THREE.Group(); group.add(parts.curbR);
  addMesh(parts.curbL, new THREE.BoxGeometry(0.28, 0.12, 236), curbMat, -6.53, 0.04, -72, { recv: true });
  addMesh(parts.curbR, new THREE.BoxGeometry(0.28, 0.12, 236), curbMat, 9.23, 0.04, -72, { recv: true });

  /* lane markings */
  const lineMat = std(0xf1ecdd, { roughness: 0.72, emissive: 0x24221c, emissiveIntensity: 1.0 });
  const amberLineMat = std(0xffc24a, { roughness: 0.65, emissive: 0x3a2604, emissiveIntensity: 1.0 });
  const dashGeo = new THREE.PlaneGeometry(0.16, 2.7); dashGeo.rotateX(-Math.PI / 2);
  const dashPos = [];
  for (const dx of [-1.7, 1.8]) for (let z = 40; z > -184; z -= 7.0) dashPos.push([dx, 0.016, z]);
  const dashes = new THREE.InstancedMesh(dashGeo, lineMat, dashPos.length);
  dashPos.forEach((p, i) => { m4.makeTranslation(p[0], p[1], p[2]); dashes.setMatrixAt(i, m4); });
  dashes.instanceMatrix.needsUpdate = true; dashes.frustumCulled = false; group.add(dashes);

  for (const [x, w, mat] of [[-5.15, 0.17, lineMat], [5.3, 0.21, amberLineMat], [8.95, 0.13, lineMat]]) {
    const g = new THREE.PlaneGeometry(w, 236); g.rotateX(-Math.PI / 2);
    addMesh(group, g, mat, x, 0.015, -72, { cast: false });
  }
  // shoulder hatching near the hero zone (subtle diagonal stripes at the edge)
  for (let z = 34; z > -40; z -= 5.2) {
    const p = new THREE.PlaneGeometry(0.12, 1.5); p.rotateX(-Math.PI / 2); p.rotateY(0.42);
    addMesh(group, p, amberLineMat, 5.85, 0.017, z, { cast: false });
  }

  /* guardrails (split per side so a beat can open a rest-area driveway) */
  const railMat = std(0xb8c3d8, { roughness: 0.34, metalness: 0.72, envMapIntensity: 0.9 });
  const railPostMat = std(0x6b7892, { roughness: 0.55, metalness: 0.55 });
  for (const [key, rx] of [["guardrailL", -6.98], ["guardrailR", 9.64]]) {
    const gr = new THREE.Group(); group.add(gr); parts[key] = gr;
    addMesh(gr, new THREE.BoxGeometry(0.09, 0.34, 236), railMat, rx, 0.64, -72);
    addMesh(gr, new THREE.BoxGeometry(0.07, 0.12, 236), railMat, rx, 0.34, -72);
    const postPos = [];
    for (let z = 42; z > -190; z -= 5.2) postPos.push([rx + (rx > 0 ? 0.07 : -0.07), 0.35, z]);
    const postInst = new THREE.InstancedMesh(new THREE.BoxGeometry(0.12, 0.74, 0.15), railPostMat, postPos.length);
    postPos.forEach((p, i) => { m4.makeTranslation(p[0], p[1], p[2]); postInst.setMatrixAt(i, m4); });
    postInst.instanceMatrix.needsUpdate = true; postInst.frustumCulled = false; gr.add(postInst);
  }

  /* lamp posts */
  const lampsL = new THREE.Group(), lampsR = new THREE.Group(); group.add(lampsL, lampsR);
  const poleMat = std(0x3b455b, { roughness: 0.5, metalness: 0.5 });
  const headMat = std(0xfff2d2, { emissive: 0xffdf9f, emissiveIntensity: 4.4, roughness: 0.3 });
  const glowMatL = new THREE.SpriteMaterial({ map: S.glowTex, color: 0xffd193, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending, depthWrite: false });
  const poolMat = new THREE.MeshBasicMaterial({ map: S.glowTex, color: 0xffc680, transparent: true, opacity: 0.18, blending: THREE.AdditiveBlending, depthWrite: false, fog: false });
  const poolGeo = new THREE.PlaneGeometry(1, 1);
  function lamp(x, z, side, parent) {
    addMesh(parent, new THREE.CylinderGeometry(0.1, 0.17, 8.6, 10), poleMat, x, 4.3, z, { cast: false });
    addMesh(parent, new THREE.BoxGeometry(2.5, 0.1, 0.14), poleMat, x - side * 1.15, 8.55, z, { cast: false });
    const hx = x - side * 2.3;
    addMesh(parent, rbox(1.0, 0.16, 0.36, 0.07, 2), headMat, hx, 8.46, z, { cast: false });
    const sp = new THREE.Sprite(glowMatL); sp.position.set(hx, 8.36, z); sp.scale.set(4.6, 4.6, 1); parent.add(sp);
    const pool = new THREE.Mesh(poolGeo, poolMat); pool.rotation.x = -Math.PI / 2; pool.position.set(hx, 0.04, z); pool.scale.set(11.5, 11.5, 1); pool.renderOrder = 1; parent.add(pool);
  }
  for (const z of [16, -12, -40, -68, -96, -124, -152]) lamp(10.78, z, 1, lampsR);
  for (const z of [2, -28, -78, -106, -134]) lamp(-8.2, z, -1, lampsL);
  parts.lampsRight = lampsR; parts.lampsLeft = lampsL;

  /* overpass */
  const overpass = new THREE.Group(); group.add(overpass); parts.overpass = overpass;
  const conc = std(0x5f6a84, { roughness: 0.92, metalness: 0.02 });
  const concLight = std(0x7c88a4, { roughness: 0.9, metalness: 0.02 });
  addMesh(overpass, new THREE.BoxGeometry(150, 1.0, 6.6), conc, 0, 8.5, -52, { cast: false });
  addMesh(overpass, new THREE.BoxGeometry(150, 0.3, 5.2), concLight, 0, 7.88, -52, { cast: false });
  for (const pz of [-48.9, -55.1]) addMesh(overpass, new THREE.BoxGeometry(150, 0.72, 0.32), concLight, 0, 9.36, pz, { cast: false });
  for (const px of [-32, -11, 11, 32]) addMesh(overpass, new THREE.CylinderGeometry(1.0, 1.12, 8.0, 16), conc, px, 4.0, -52, { cast: false });

  /* gantry */
  const gantry = new THREE.Group(); group.add(gantry); parts.gantry = gantry;
  const gPole = std(0x4a5369, { roughness: 0.5, metalness: 0.6 });
  for (const px of [-7.45, 10.35]) addMesh(gantry, new THREE.CylinderGeometry(0.17, 0.2, 7.6, 12), gPole, px, 3.8, -27, { cast: false });
  addMesh(gantry, new THREE.BoxGeometry(18.2, 0.32, 0.32), gPole, 1.45, 7.55, -27, { cast: false });
  addMesh(gantry, new THREE.BoxGeometry(18.2, 0.16, 0.16), gPole, 1.45, 6.2, -27, { cast: false });
  const gTex = makeGantryTex("BAHU JALAN", "KHUSUS DARURAT");
  addMesh(gantry, new THREE.PlaneGeometry(8.6, 2.68), signMat(gTex, 0.28), 2.1, 7.25, -26.8, { cast: false });
  addMesh(gantry, new THREE.BoxGeometry(8.72, 2.8, 0.12), gPole, 2.1, 7.25, -26.88, { cast: false });

  /* no-parking sign on shoulder (faces oncoming traffic, +z) */
  const noPark = new THREE.Group(); group.add(noPark); parts.noPark = noPark;
  const npPole = std(0x7a8498, { roughness: 0.5, metalness: 0.55 });
  addMesh(noPark, new THREE.CylinderGeometry(0.055, 0.07, 2.7, 10), npPole, 8.86, 1.35, -1.4, { cast: false });
  const npTex = makeDiscSign("noPark");
  addMesh(noPark, new THREE.CircleGeometry(0.62, 36), signMat(makeNoParkTex(), 0.32), 8.86, 3.08, -1.36, { cast: false });
  addMesh(noPark, new THREE.CircleGeometry(0.62, 36), std(0x566078, { roughness: 0.5, metalness: 0.6 }), 8.86, 3.08, -1.38, { cast: false, ry: Math.PI });

  /* trees */
  const treesL = new THREE.Group(), treesR = new THREE.Group(); group.add(treesL, treesR);
  parts.treesLeft = treesL; parts.treesRight = treesR;
  const trunkGeo = new THREE.CylinderGeometry(0.13, 0.2, 1.25, 6);
  const blobGeo = new THREE.IcosahedronGeometry(1, 0);
  const trunkMat = std(0x4a3a34, { roughness: 0.95 });
  const leafMats = [0x1f5748, 0x276550, 0x2e7058].map((c) => std(c, { roughness: 0.95, flatShading: true }));
  function tree(x, z, scale, cast, parent) {
    const g = new THREE.Group();
    addMesh(g, trunkGeo, trunkMat, 0, 0.62, 0, { cast });
    const blobs = [[0, 1.8, 0, 1.25], [0.5, 1.35, 0.18, 0.86], [-0.42, 1.42, -0.22, 0.8]];
    blobs.forEach((b, i) => {
      const leaf = addMesh(g, blobGeo, leafMats[(i + Math.floor(rnd() * 3)) % 3], b[0], b[1], b[2], { cast });
      leaf.scale.setScalar(b[3]); leaf.rotation.set(rnd() * 3, rnd() * 3, rnd() * 3);
    });
    g.position.set(x, 0, z); g.scale.setScalar(scale); parent.add(g);
  }
  for (let z = 30; z > -150; z -= 11.5) tree(rr(-15.5, -10.0), z + rr(-2.5, 2.5), rr(0.85, 1.45), Math.abs(z + 2) < 14, treesL);
  for (let z = 26; z > -150; z -= 12.5) tree(rr(13.0, 19.5), z + rr(-2.5, 2.5), rr(0.8, 1.35), Math.abs(z + 2) < 14, treesR);
  for (let i = 0; i < 16; i++) tree(rr(-55, 60), rr(-175, -120), rr(1.2, 1.9), false, treesL);
  // explicit cluster framing the shoulder on the right (outside guardrail)
  tree(14.4, 1.6, 1.5, false, treesR); tree(15.9, -13.4, 1.6, false, treesR); tree(20.2, 4.2, 1.72, false, treesR);
  tree(21.8, -15.0, 1.62, false, treesR); tree(13.6, -22.5, 1.3, false, treesR);

  /* city + ridges + right-side scenery */
  const city = new THREE.Group(); group.add(city); parts.city = city;
  const winTex = makeWindowsTexture([2, 2]);
  const bMat = std(0x9fb0df, { map: winTex, emissiveMap: winTex, emissive: 0xffffff, emissiveIntensity: 0.6, roughness: 0.92 });
  const darkMat = std(0x232f57, { roughness: 0.95 });
  for (let i = 0; i < 16; i++) {
    const w = rr(6, 12), h = rr(8, 26), d = rr(6, 11);
    addMesh(city, new THREE.BoxGeometry(w, h, d), i % 3 === 0 ? darkMat : bMat, -52 + i * 7.2 + rr(-2, 2), h / 2, rr(-178, -160), { cast: false });
  }
  const ridgeMat = std(0x1b2547, { roughness: 1 });
  for (const [rx, rz, rw, rh] of [[-70, -205, 120, 22], [35, -212, 150, 28], [120, -200, 100, 18]]) {
    const ridge = addMesh(city, new THREE.ConeGeometry(rw, rh, 4, 1), ridgeMat, rx, rh / 2 - 2, rz, { cast: false });
    ridge.rotation.y = Math.PI / 4;
  }

  const right = new THREE.Group(); group.add(right); parts.right = right;
  // billboard
  const bb = new THREE.Group();
  const bbTex = makeBillboardTexture("BAHU JALAN", "KHUSUS DARURAT");
  addMesh(bb, new THREE.PlaneGeometry(6.4, 3.2), signMat(bbTex, 0.3), 0, 4.6, 0.14, { cast: false });
  addMesh(bb, new THREE.BoxGeometry(6.76, 3.56, 0.24), std(0x2c354c, { roughness: 0.6, metalness: 0.45 }), 0, 4.6, 0, { cast: false });
  for (const sx of [-2, 2]) addMesh(bb, new THREE.CylinderGeometry(0.18, 0.24, 4.6, 10), std(0x2c354c, { roughness: 0.6, metalness: 0.45 }), sx, 2.3, -0.16, { cast: false });
  bb.position.set(52, 0, -9); bb.rotation.y = -Math.PI / 2 - 0.06; right.add(bb); parts.billboard = bb;
  // low buildings + hills on the right/east horizon
  const winTex2 = makeWindowsTexture([2, 1]);
  const bldMat = std(0x8294c2, { map: winTex2, emissiveMap: winTex2, emissive: 0xffffff, emissiveIntensity: 0.34, roughness: 0.92 });
  for (const [bx, bz, bw, bh, bd] of [[66, 10, 10, 9, 8], [71, -11, 9, 11, 7], [68, -30, 8, 7, 7]]) addMesh(right, new THREE.BoxGeometry(bw, bh, bd), bldMat, bx, bh / 2, bz, { cast: false });
  const hillMat = std(0x33456e, { roughness: 1, flatShading: true });
  for (const [hx, hz, hr, hh] of [[118, 0, 60, 15], [126, -70, 64, 18], [104, 70, 46, 11]]) {
    const hill = addMesh(right, new THREE.ConeGeometry(hr, hh, 4, 1), hillMat, hx, hh / 2 - 2.2, hz, { cast: false });
    hill.rotation.y = Math.PI / 4;
  }
  parts.rightBuildings = right;

  return { group, parts };
}

function makeNoParkTex() {
  return makeDiscSign("noPark");
}

/* Sign helper: gantry with custom text placed per beat */
export function buildGantry(x, z, title, sub, o = {}) {
  const { width = 19.6, height = 7.6, signW = 9.4, signH = 2.9, signY = 7.3 } = o;
  const g = new THREE.Group();
  const poleMat = std(0x4a5369, { roughness: 0.5, metalness: 0.6 });
  for (const px of [-width / 2, width / 2]) addMesh(g, new THREE.CylinderGeometry(0.17, 0.2, height, 12), poleMat, px, height / 2, 0, { cast: false });
  addMesh(g, new THREE.BoxGeometry(width + 0.4, 0.32, 0.32), poleMat, 0, height - 0.05, 0, { cast: false });
  addMesh(g, new THREE.BoxGeometry(width + 0.4, 0.16, 0.16), poleMat, 0, height - 1.35, 0, { cast: false });
  const tex = makeGantryTex(title, sub, o);
  addMesh(g, new THREE.PlaneGeometry(signW, signH), signMat(tex, 0.3), 0, signY, 0.14, { cast: false });
  addMesh(g, new THREE.BoxGeometry(signW + 0.12, signH + 0.12, 0.12), poleMat, 0, signY, 0.06, { cast: false });
  g.position.set(x, 0, z);
  return g;
}

/* A big billboard object */
export function buildBillboard(tex, w = 6.4, h = 3.2, poleH = 4.6) {
  const g = new THREE.Group();
  const frame = std(0x2c354c, { roughness: 0.6, metalness: 0.45 });
  addMesh(g, new THREE.PlaneGeometry(w, h), signMat(tex, 0.3), 0, poleH, 0.14, { cast: false });
  addMesh(g, new THREE.BoxGeometry(w + 0.36, h + 0.36, 0.24), frame, 0, poleH, 0, { cast: false });
  for (const sx of [-w * 0.31, w * 0.31]) addMesh(g, new THREE.CylinderGeometry(0.18, 0.24, poleH, 10), frame, sx, poleH / 2, -0.16, { cast: false });
  return g;
}
