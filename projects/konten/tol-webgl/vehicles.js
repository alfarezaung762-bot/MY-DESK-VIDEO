import { THREE, rbox, std, addSprite, rng, clamp, lerp } from "./lib.js";

/* Shared materials + sprite glows, initialised once from the app core */
export const S = {};
export function initShared(glowTex) {
  S.glowTex = glowTex;
  S.dark = std(0x151a26, { roughness: 0.6, metalness: 0.25 });
  S.dark2 = std(0x232a3d, { roughness: 0.7, metalness: 0.15 });
  S.glass = std(0x0c1526, { roughness: 0.06, metalness: 0.62, envMapIntensity: 1.35 });
  S.glassClear = std(0x86b8ec, { roughness: 0.06, metalness: 0.15, transparent: true, opacity: 0.3, envMapIntensity: 1.2, depthWrite: false });
  S.chrome = std(0xdfe6f2, { roughness: 0.22, metalness: 0.9, envMapIntensity: 1.1 });
  S.tyre = std(0x15171e, { roughness: 0.94, metalness: 0.0 });
  S.headOn = std(0xfff4da, { emissive: 0xffdf9e, emissiveIntensity: 3.4, roughness: 0.3 });
  S.tailOn = std(0xff5a44, { emissive: 0xff2a16, emissiveIntensity: 2.8, roughness: 0.3 });
  S.headOff = std(0x9aa0af, { roughness: 0.35, metalness: 0.3 });
  S.tailOff = std(0x5c1e1c, { roughness: 0.4 });
  S.marker = std(0xffc35a, { emissive: 0xff9a1e, emissiveIntensity: 2.2, roughness: 0.35 });
  S.white = std(0xf3f0e6, { roughness: 0.45, metalness: 0.05 });
  S.red = std(0xe34336, { roughness: 0.45, metalness: 0.08 });
  S.amber = std(0xffb02e, { roughness: 0.4, emissive: 0x5a2a00, emissiveIntensity: 0.6 });
  S.glowHead = new THREE.SpriteMaterial({ map: glowTex, color: 0xffe3ac, transparent: true, opacity: 0.95, blending: THREE.AdditiveBlending, depthWrite: false });
  S.glowTail = new THREE.SpriteMaterial({ map: glowTex, color: 0xff3a20, transparent: true, opacity: 0.86, blending: THREE.AdditiveBlending, depthWrite: false });
  S.glowRed = new THREE.SpriteMaterial({ map: glowTex, color: 0xff2a2a, transparent: true, opacity: 0.95, blending: THREE.AdditiveBlending, depthWrite: false });
  S.glowBlue = new THREE.SpriteMaterial({ map: glowTex, color: 0x3d7bff, transparent: true, opacity: 0.95, blending: THREE.AdditiveBlending, depthWrite: false });
  S.wheelR = 0.38;
  S.geo = {
    tyre: new THREE.CylinderGeometry(0.38, 0.38, 0.28, 18),
    hub: new THREE.CylinderGeometry(0.205, 0.205, 0.3, 12),
    tyreTruck: new THREE.CylinderGeometry(0.48, 0.48, 0.34, 18),
    hubTruck: new THREE.CylinderGeometry(0.26, 0.26, 0.36, 12),
  };
}

export function glowMat(color, opacity = 0.9, tex = S.glowTex) {
  return new THREE.SpriteMaterial({ map: tex, color, transparent: true, opacity, blending: THREE.AdditiveBlending, depthWrite: false });
}

export function addWheels(g, list, geo = S.geo.tyre, hubGeo = S.geo.hub, hubMat = S.chrome) {
  const wheels = [];
  for (const [x, y, z] of list) {
    const pivot = new THREE.Group();
    pivot.position.set(x, y, z);
    const tyre = new THREE.Mesh(geo, S.tyre);
    tyre.rotation.z = Math.PI / 2; tyre.castShadow = true;
    pivot.add(tyre);
    const hub = new THREE.Mesh(hubGeo, hubMat);
    hub.rotation.z = Math.PI / 2;
    pivot.add(hub);
    g.add(pivot);
    wheels.push(pivot);
  }
  return wheels;
}

/* ============================================================
   Car — rounded body, glass house, working lights & hazard
   ============================================================ */
export function buildCar(o = {}) {
  const { color = 0xefe7d6, roofColor = color, parked = false, lightsOn = !parked, hazard = false } = o;
  const g = new THREE.Group();
  const paint = std(color, { roughness: 0.33, metalness: 0.3, envMapIntensity: 1.05 });
  const roofPaint = std(roofColor, { roughness: 0.33, metalness: 0.3, envMapIntensity: 1.05 });
  const add = (mesh, x, y, z, cast = true) => { mesh.position.set(x, y, z); mesh.castShadow = cast; g.add(mesh); return mesh; };
  add(new THREE.Mesh(rbox(1.86, 0.62, 4.15, 0.24, 3), paint), 0, 0.72, 0);
  add(new THREE.Mesh(rbox(1.6, 0.58, 2.15, 0.25, 3), S.glass), 0, 1.27, 0.16);
  add(new THREE.Mesh(rbox(1.44, 0.11, 1.58, 0.055, 2), roofPaint), 0, 1.585, 0.2);
  add(new THREE.Mesh(rbox(1.88, 0.3, 0.36, 0.13, 2), S.dark), 0, 0.5, -2.0, false);
  add(new THREE.Mesh(rbox(1.88, 0.3, 0.36, 0.13, 2), S.dark), 0, 0.5, 2.0, false);
  add(new THREE.Mesh(rbox(0.16, 0.11, 0.28, 0.05, 2), paint), -1.0, 1.14, -0.52, false);
  add(new THREE.Mesh(rbox(0.16, 0.11, 0.28, 0.05, 2), paint), 1.0, 1.14, -0.52, false);
  add(new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.13, 0.03), S.chrome), 0, 0.6, -2.095, false);

  const headMat = lightsOn ? S.headOn : S.headOff;
  const brakeMat = std(0xff4a34, { emissive: 0xff2a16, emissiveIntensity: lightsOn ? 2.8 : 0.15, roughness: 0.3 });
  const hazMat = std(0xffb040, { emissive: 0xff8a12, emissiveIntensity: 0.1, roughness: 0.3 });
  const hazSprites = [];
  const hazards = [];
  const tailSprites = [];
  for (const sx of [-1, 1]) {
    add(new THREE.Mesh(rbox(0.42, 0.15, 0.1, 0.06, 2), headMat), sx * 0.58, 0.84, -2.06, false);
    add(new THREE.Mesh(rbox(0.46, 0.14, 0.1, 0.06, 2), brakeMat), sx * 0.6, 0.9, 2.06, false);
    // hidden hazard lamps at front + rear corners
    add(new THREE.Mesh(rbox(0.22, 0.14, 0.1, 0.05, 2), hazMat), sx * 0.68, 1.02, -2.04, false);
    add(new THREE.Mesh(rbox(0.22, 0.14, 0.1, 0.05, 2), hazMat), sx * 0.68, 1.02, 2.04, false);
    const hm = glowMat(0xffa026, 0.9);
    addSprite(g, hm, sx * 0.68, 1.02, -2.22, 1.5);
    addSprite(g, hm, sx * 0.68, 1.02, 2.22, 1.5);
    hazSprites.push(hm);
    if (lightsOn) {
      addSprite(g, S.glowHead, sx * 0.58, 0.84, -2.24, 1.55);
      addSprite(g, S.glowTail, sx * 0.6, 0.9, 2.24, 1.2);
    } else {
      const tm = glowMat(0xff3a20, 0.75);
      addSprite(g, tm, sx * 0.6, 0.9, 2.24, 1.15);
      tailSprites.push({ mat: tm, base: 0.75 });
    }
  }
  const wheels = addWheels(g, [[-0.9, 0.4, -1.33], [0.9, 0.4, -1.33], [-0.9, 0.4, 1.33], [0.9, 0.4, 1.33]]);

  const api = {
    group: g, wheels, wheelR: 0.38, hazardMat: hazMat, hazSprites, brakeMat, paint, roofPaint,
    setHazard(v) {
      hazMat.emissiveIntensity = 0.08 + 4.2 * v;
      for (const m of hazSprites) { m.opacity = 0.02 + 0.9 * v; m.visible = v > 0.015; }
    },
    setBrake(v) {
      brakeMat.emissiveIntensity = (lightsOn ? 2.8 : 0.15) + 4.2 * v;
      for (const t of tailSprites) t.mat.opacity = t.base + 0.25 * v;
    },
  };
  api.setHazard(hazard ? 1 : 0);
  return api;
}

/* ============================================================
   Box truck
   ============================================================ */
export function buildTruck(o = {}) {
  const { color = 0x1fa28c, cargoColor = 0xefe8d6, lightsOn = true } = o;
  const g = new THREE.Group();
  const paint = std(color, { roughness: 0.36, metalness: 0.25, envMapIntensity: 0.95 });
  const cargoM = std(cargoColor, { roughness: 0.48, metalness: 0.12, envMapIntensity: 0.85 });
  const add = (mesh, x, y, z, cast = true) => { mesh.position.set(x, y, z); mesh.castShadow = cast; g.add(mesh); return mesh; };
  add(new THREE.Mesh(rbox(2.1, 0.36, 6.6, 0.1, 2), S.dark), 0, 0.62, -0.1, false);
  add(new THREE.Mesh(rbox(2.25, 2.05, 2.25, 0.3, 3), paint), 0, 1.55, -2.35);
  add(new THREE.Mesh(rbox(1.85, 0.78, 0.14, 0.1, 2), S.glass), 0, 1.98, -3.44, false);
  add(new THREE.Mesh(rbox(2.0, 0.45, 0.22, 0.1, 2), S.dark), 0, 0.72, -3.42, false);
  add(new THREE.Mesh(rbox(2.4, 2.6, 5.1, 0.2, 3), cargoM), 0, 1.95, 1.25);
  add(new THREE.Mesh(rbox(2.44, 0.62, 4.2, 0.1, 2), paint), 0, 1.32, 1.25, false);
  add(new THREE.Mesh(rbox(2.0, 2.0, 0.1, 0.08, 2), cargoM), 0, 1.95, 3.84, false);
  const headMat = lightsOn ? S.headOn : S.headOff;
  for (const sx of [-1, 1]) {
    add(new THREE.Mesh(rbox(0.44, 0.2, 0.1, 0.06, 2), headMat), sx * 0.74, 0.92, -3.48, false);
    add(new THREE.Mesh(rbox(0.34, 0.16, 0.1, 0.06, 2), S.tailOn), sx * 0.85, 0.82, 3.86, false);
    if (lightsOn) {
      addSprite(g, S.glowHead, sx * 0.74, 0.92, -3.66, 2.0);
      addSprite(g, S.glowTail, sx * 0.85, 0.82, 4.0, 1.35);
    }
  }
  for (const mx of [-0.55, 0, 0.55]) add(new THREE.Mesh(rbox(0.2, 0.1, 0.14, 0.04, 2), S.marker), mx, 2.62, -3.0, false);
  const wheels = addWheels(g, [[-1.06, 0.48, -2.3], [1.06, 0.48, -2.3], [-1.06, 0.48, 0.55], [1.06, 0.48, 0.55], [-1.06, 0.48, 2.55], [1.06, 0.48, 2.55]], S.geo.tyreTruck, S.geo.hubTruck);
  return { group: g, wheels, wheelR: 0.48, paint };
}

/* ============================================================
   Bus
   ============================================================ */
export function buildBus(o = {}) {
  const { color = 0xe9c64a, stripe = 0x1e7c6e, lightsOn = true } = o;
  const g = new THREE.Group();
  const paint = std(color, { roughness: 0.34, metalness: 0.25, envMapIntensity: 1.0 });
  const stripeM = std(stripe, { roughness: 0.4, metalness: 0.2 });
  const add = (mesh, x, y, z, cast = true) => { mesh.position.set(x, y, z); mesh.castShadow = cast; g.add(mesh); return mesh; };
  add(new THREE.Mesh(rbox(2.55, 2.55, 9.6, 0.42, 3), paint), 0, 1.95, 0);
  add(new THREE.Mesh(rbox(2.58, 0.62, 9.1, 0.2, 2), stripeM), 0, 1.08, 0, false);
  add(new THREE.Mesh(rbox(2.6, 0.86, 7.2, 0.2, 2), S.glass), 0, 2.42, 0.45, false);
  add(new THREE.Mesh(rbox(2.16, 0.96, 0.16, 0.16, 2), S.glass), 0, 2.32, -4.76, false);
  add(new THREE.Mesh(rbox(1.9, 0.28, 3.0, 0.12, 2), S.white), 0, 3.33, 0.4, false);
  add(new THREE.Mesh(rbox(2.5, 0.4, 0.3, 0.14, 2), S.dark), 0, 0.68, -4.62, false);
  add(new THREE.Mesh(rbox(2.5, 0.4, 0.3, 0.14, 2), S.dark), 0, 0.68, 4.62, false);
  const headMat = lightsOn ? S.headOn : S.headOff;
  for (const sx of [-1, 1]) {
    add(new THREE.Mesh(rbox(0.46, 0.22, 0.1, 0.07, 2), headMat), sx * 0.82, 0.95, -4.8, false);
    add(new THREE.Mesh(rbox(0.4, 0.2, 0.1, 0.06, 2), S.tailOn), sx * 0.92, 1.0, 4.8, false);
    if (lightsOn) {
      addSprite(g, S.glowHead, sx * 0.82, 0.95, -4.98, 1.9);
      addSprite(g, S.glowTail, sx * 0.92, 1.0, 4.98, 1.4);
    }
  }
  const wheels = addWheels(g, [[-1.18, 0.46, -3.15], [1.18, 0.46, -3.15], [-1.18, 0.46, 3.05], [1.18, 0.46, 3.05]], S.geo.tyreTruck, S.geo.hubTruck);
  return { group: g, wheels, wheelR: 0.46 };
}

/* ============================================================
   Police patrol car — flashing roof lightbar
   ============================================================ */
export function buildPoliceCar() {
  const api = buildCar({ color: 0xf1f2ee, roofColor: 0x2054c8, lightsOn: true });
  const g = api.group;
  const add = (mesh, x, y, z) => { mesh.position.set(x, y, z); mesh.castShadow = true; g.add(mesh); return mesh; };
  const blueStripe = std(0x2054c8, { roughness: 0.4, metalness: 0.25 });
  add(new THREE.Mesh(rbox(1.89, 0.2, 2.7, 0.08, 2), blueStripe), 0, 0.78, 0.1);
  add(new THREE.Mesh(rbox(0.1, 0.38, 0.1, 0.04, 2), S.dark), -0.48, 1.67, 0.2);
  add(new THREE.Mesh(rbox(0.1, 0.38, 0.1, 0.04, 2), S.dark), 0.48, 1.67, 0.2);
  add(new THREE.Mesh(rbox(1.34, 0.12, 0.3, 0.06, 2), S.dark), 0, 1.86, 0.2);
  const redMat = std(0xff3b30, { emissive: 0xff2015, emissiveIntensity: 2.5, roughness: 0.3 });
  const blueMat = std(0x3c7bff, { emissive: 0x1a56ff, emissiveIntensity: 2.5, roughness: 0.3 });
  add(new THREE.Mesh(rbox(0.48, 0.17, 0.24, 0.06, 2), redMat), -0.33, 1.87, 0.2);
  add(new THREE.Mesh(rbox(0.48, 0.17, 0.24, 0.06, 2), blueMat), 0.33, 1.87, 0.2);
  const redM = glowMat(0xff2a2a, 0.9);
  const blueM = glowMat(0x3d7bff, 0.9);
  addSprite(g, redM, -0.33, 1.92, 0.2, 2.8);
  addSprite(g, blueM, 0.33, 1.92, 0.2, 2.8);
  const redLight = new THREE.PointLight(0xff3020, 0, 11, 2); redLight.position.set(-0.33, 2.0, 0.2); g.add(redLight);
  const blueLight = new THREE.PointLight(0x3b78ff, 0, 11, 2); blueLight.position.set(0.33, 2.0, 0.2); g.add(blueLight);
  api.setBeacon = (phase) => {
    // phase is a time value in seconds; alternates red/blue bar flashes
    const a = 0.5 + 0.5 * Math.tanh(14 * Math.sin(phase * Math.PI * 2 * 2.4));
    const b = 1 - a;
    redMat.emissiveIntensity = 0.3 + 5 * a; blueMat.emissiveIntensity = 0.3 + 5 * b;
    redM.opacity = 0.08 + 0.9 * a; blueM.opacity = 0.08 + 0.9 * b;
    redLight.intensity = 9 * a; blueLight.intensity = 9 * b;
  };
  api.setBeacon(0);
  return api;
}

/* ============================================================
   Distracted-driver car — open glass canopy so phone is visible
   ============================================================ */
export function buildDistractedCar() {
  const g = new THREE.Group();
  const paint = std(0xd84d3f, { roughness: 0.33, metalness: 0.3, envMapIntensity: 1.05 });
  const add = (mesh, x, y, z, cast = true) => { mesh.position.set(x, y, z); mesh.castShadow = cast; g.add(mesh); return mesh; };
  add(new THREE.Mesh(rbox(1.9, 0.62, 4.2, 0.24, 3), paint), 0, 0.72, 0);
  add(new THREE.Mesh(rbox(1.88, 0.3, 0.36, 0.13, 2), S.dark), 0, 0.5, -2.0, false);
  add(new THREE.Mesh(rbox(1.88, 0.3, 0.36, 0.13, 2), S.dark), 0, 0.5, 2.0, false);
  // thin roof frame + pillars + transparent glass
  add(new THREE.Mesh(rbox(1.56, 0.1, 1.9, 0.05, 2), paint), 0, 1.62, 0.18);
  for (const sx of [-1, 1]) {
    for (const sz of [-0.82, 0.95]) add(new THREE.Mesh(rbox(0.1, 0.46, 0.12, 0.04, 2), paint), sx * 0.74, 1.36, sz, false);
  }
  const glassM = S.glassClear.clone(); glassM.opacity = 0.24;
  add(new THREE.Mesh(rbox(1.54, 0.5, 1.86, 0.18, 2), glassM), 0, 1.33, 0.16, false).castShadow = false;
  // interior seats + driver
  add(new THREE.Mesh(rbox(0.58, 0.5, 0.22, 0.12, 2), S.dark2), -0.38, 1.06, 0.52, false);
  add(new THREE.Mesh(rbox(0.58, 0.5, 0.22, 0.12, 2), S.dark2), 0.38, 1.06, 0.52, false);
  // driver: torso, head, cap, arms
  const shirt = std(0x2f7de0, { roughness: 0.6 });
  const skin = std(0xf2bd8d, { roughness: 0.65 });
  add(new THREE.Mesh(rbox(0.46, 0.52, 0.32, 0.16, 3), shirt), -0.38, 1.15, 0.33, false);
  add(new THREE.Mesh(rbox(0.38, 0.38, 0.36, 0.17, 3), skin), -0.38, 1.55, 0.3, false);
  add(new THREE.Mesh(rbox(0.42, 0.14, 0.4, 0.07, 2), std(0x25314f, { roughness: 0.6 }), { cast: false }), -0.38, 1.76, 0.3, false);
  add(new THREE.Mesh(rbox(0.3, 0.08, 0.2, 0.04, 2), std(0x25314f, { roughness: 0.6 })), -0.38, 1.71, 0.08, false);
  // arms reaching to phone (held near chest, slightly right)
  const armM = shirt;
  const armR = add(new THREE.Mesh(rbox(0.17, 0.46, 0.18, 0.08, 2), armM), -0.12, 1.24, 0.16, false);
  armR.rotation.set(0.95, 0, -0.62);
  const armL = add(new THREE.Mesh(rbox(0.17, 0.44, 0.18, 0.08, 2), armM), -0.53, 1.34, 0.08, false);
  armL.rotation.set(0.8, 0, 0.7);
  // phone + bright screen
  const phone = new THREE.Group();
  const phoneBody = new THREE.Mesh(rbox(0.2, 0.36, 0.035, 0.02, 2), S.dark);
  phone.add(phoneBody);
  const screenM = new THREE.MeshBasicMaterial({ color: 0xbdf4ff });
  const screen = new THREE.Mesh(new THREE.PlaneGeometry(0.16, 0.3), screenM);
  screen.position.set(0, 0, 0.024);
  phone.add(screen);
  phone.position.set(-0.18, 1.22, -0.02);
  phone.rotation.set(-0.55, 0.4, 0.1);
  g.add(phone);
  const glowM = glowMat(0x7ee8ff, 0.95);
  addSprite(g, glowM, -0.18, 1.28, 0.04, 1.25);
  const pLight = new THREE.PointLight(0x7ee8ff, 3.2, 4.5, 2);
  pLight.position.set(-0.18, 1.35, 0.25); g.add(pLight);
  // lights
  for (const sx of [-1, 1]) {
    add(new THREE.Mesh(rbox(0.42, 0.15, 0.1, 0.06, 2), S.headOn), sx * 0.58, 0.84, -2.04, false);
    add(new THREE.Mesh(rbox(0.46, 0.14, 0.1, 0.06, 2), S.tailOn), sx * 0.6, 0.9, 2.06, false);
    addSprite(g, S.glowHead, sx * 0.58, 0.84, -2.22, 1.55);
    addSprite(g, S.glowTail, sx * 0.6, 0.9, 2.22, 1.2);
  }
  const wheels = addWheels(g, [[-0.9, 0.4, -1.33], [0.9, 0.4, -1.33], [-0.9, 0.4, 1.33], [0.9, 0.4, 1.33]]);
  return { group: g, wheels, wheelR: 0.38, phone, glowM, pLight, screenM };
}
