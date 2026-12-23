import { THREE, rbox, std, addMesh, addSprite, clamp, lerp, seg, smooth, mod, easeInOutSine, easeInOutCubic, easeInOutQuad, RAD, makeRectSign } from "./lib.js";
import { S, buildCar, buildTruck, buildBus } from "./vehicles.js";
import { buildCone, buildTriangle, buildStripedBarrier, buildSign, buildPerson, addPhone, buildPicnicRug, buildBasket } from "./props.js";
import { buildGantry, buildBillboard } from "./env.js";
import { lerpShot, orbitShot, pickShot, aim } from "./cam.js";

/* traffic loops: z = startZ - mod(phase + speed*t, len) */
function makeLoop(list, startZ = 40, len = 200) {
  return (lt) => {
    for (const v of list) {
      const d = v.phase + v.speed * lt;
      v.b.group.position.z = startZ - mod(d, len);
      if (v.laneX !== undefined) v.b.group.position.x = v.laneX;
      for (const w of v.b.wheels) w.rotation.x = -d / v.b.wheelR;
    }
  };
}

/* ============================================================
   BEAT 01 — Jalan tol dibuat untuk mempercepat perjalanan
   ============================================================ */
export function makeBeat01() {
  const g = new THREE.Group();
  const gantry = buildGantry(1.35, -17.5, "JALAN TOL", "BEBAS HAMBATAN");
  g.add(gantry);
  // a second welcoming billboard far right for aerial depth
  const bb = buildBillboard(makeRectSign(["JALAN TOL", "BEBAS HAMBATAN"], { w: 1024, h: 512, bg: "#123f9c", accent: "#ffd257" }), 7.2, 3.6, 5.2);
  bb.position.set(25, 0, -23); bb.rotation.y = -Math.PI / 2 - 0.25; g.add(bb);

  const L = -3.425, M = 0.05, R = 3.55;
  const cars = [
    { b: buildTruck({ color: 0x1fa28c, cargoColor: 0xefe8d6 }), laneX: L, speed: 15.5, phase: 10 },
    { b: buildCar({ color: 0xffc247, roofColor: 0x2b3040 }), laneX: M, speed: 24, phase: 205 },
    { b: buildCar({ color: 0xece2cf, roofColor: 0xe25345 }), laneX: R, speed: 22.5, phase: 198 },
    { b: buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), laneX: L, speed: 20, phase: 24 },
    { b: buildCar({ color: 0x2f9e73, roofColor: 0xece2cf }), laneX: R, speed: 23, phase: 60 },
    { b: buildCar({ color: 0xf4f0e6, roofColor: 0x2e3a58 }), laneX: M, speed: 21, phase: 150 },
    { b: buildBus({ color: 0xe9c64a, stripe: 0x1e7c6e }), laneX: R, speed: 16.5, phase: 78 },
    { b: buildCar({ color: 0xe8523f, roofColor: 0x2a2f42 }), laneX: L, speed: 19.5, phase: 168 },
  ];
  for (const v of cars) { v.b.group.position.x = v.laneX; g.add(v.b.group); }
  const run = makeLoop(cars, 48, 240);
  const shots = [
    { t0: 0, t1: 2.15, posA: [21.5, 20.5, 31], posB: [12.2, 10.4, 21.5], lookA: [-3.5, -0.5, -34], lookB: [0.6, 1.5, -23], fovA: 48, fovB: 43 },
    { t0: 2.15, t1: 4.2, posA: [1.82, 1.62, 16.5], posB: [1.82, 1.18, 4.2], lookA: [0.75, 0.78, -5], lookB: [1.05, 0.82, -11], fovA: 57, fovB: 52 },
  ];
  return {
    id: "b1", start: 0, end: 4.1, group: g,
    hideBase: ["gantry", "billboard", "noPark"],
    update(lt) { run(lt); },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* ============================================================
   BEAT 02 — Pelanggaran kecil bisa berakibat fatal
   ============================================================ */
export function makeBeat02() {
  const g = new THREE.Group();
  const amber = buildCar({ color: 0xf2b93b, roofColor: 0x2b3040 });
  const red = buildCar({ color: 0xe8523f, roofColor: 0x2a2f42 });
  g.add(amber.group, red.group);

  // roadside warning triangle + cones for danger framing
  const tri = buildTriangle(); tri.position.set(6.5, 0.82, -2.2); tri.scale.setScalar(1.32); g.add(tri);
  g.add(buildCone(5.95, -0.7), buildCone(5.9, 4.4));

  // pulsing danger rings on the asphalt
  const ringMat = new THREE.MeshBasicMaterial({ color: 0xff5a3c, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false });
  const rings = [];
  for (let i = 0; i < 2; i++) {
    const r = new THREE.Mesh(new THREE.RingGeometry(0.62, 0.78, 48), ringMat.clone());
    r.rotation.x = -Math.PI / 2; r.position.y = 0.035; r.renderOrder = 2; g.add(r); rings.push(r);
  }
  const dangerLight = new THREE.PointLight(0xff5a3c, 0, 12, 2); dangerLight.position.set(0.8, 2.2, -12); g.add(dangerLight);

  const bgCars = [
    { b: buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), laneX: 3.55, speed: 21, phase: 30 },
    { b: buildTruck({ color: 0x3557a8, cargoColor: 0xe9e4d5 }), laneX: 0.05, speed: 15, phase: 150 },
    { b: buildCar({ color: 0x2f9e73, roofColor: 0xece2cf }), laneX: 3.55, speed: 19, phase: 122 },
    { b: buildTruck({ color: 0xb5542e, cargoColor: 0xf0ead9 }), laneX: -3.425, speed: 14.5, phase: 200 },
  ];
  for (const v of bgCars) { v.b.group.position.x = v.laneX; g.add(v.b.group); }
  const runBg = makeLoop(bgCars, 48, 240);

  const zAmber = (t) => {
    const t0 = 1.75, t1 = 3.6;
    if (t <= t0) return 2 - 6.6 * t;
    const z0 = 2 - 6.6 * t0;
    if (t <= t1) { const d = t - t0; return z0 - 6.6 * d + 0.5 * 3.03 * d * d; }
    const d = t1 - t0; const z1 = z0 - 6.6 * d + 0.5 * 3.03 * d * d;
    return z1 - 1.0 * (t - t1);
  };
  const xAmber = (t) => 0.05 + 1.0 * smooth(seg(t, 2.15, 2.9)) - 0.85 * smooth(seg(t, 3.4, 4.7));
  const zRed = (t) => 7 - 8 * t - 9 * Math.pow(Math.max(0, t - 1.8), 2);
  const xRed = (t) => 3.55 - 3.2 * smooth(seg(t, 2.42, 3.12));
  const yaw = (fn, t, span = 0.06) => Math.atan2(-(fn(t + span) - fn(t - span)), -(zRed(t + span) - zRed(t - span)));

  function place(t) {
    const za = zAmber(t), xa = xAmber(t), zr = zRed(t), xr = xRed(t);
    amber.group.position.set(xa, 0, za);
    amber.group.rotation.y = Math.atan2(-(xAmber(t + 0.05) - xAmber(t - 0.05)), -(zAmber(t + 0.05) - zAmber(t - 0.05)));
    red.group.position.set(xr, 0, zr);
    red.group.rotation.y = Math.atan2(-(xRed(t + 0.05) - xRed(t - 0.05)), -(zRed(t + 0.05) - zRed(t - 0.05)));
    // wheels spin
    const da = Math.abs(za - 2) / 0.38, dr = Math.abs(zr - 7) / 0.38;
    for (const w of amber.wheels) w.rotation.x = -da;
    for (const w of red.wheels) w.rotation.x = -dr;
    return { za, xa, zr, xr };
  }

  const s1 = {
    dynamic(cam, t) {
      const e = easeInOutSine(clamp(t / 2.2));
      const za = zAmber(t), zr = zRed(t);
      const front = Math.min(za, zr);
      const midX = (xAmber(t) + xRed(t)) * 0.5;
      aim(cam, lerp(1.25, midX, 0.55), lerp(1.42, 1.05, e), front - lerp(10.8, 9.6, e),
        lerp(0.65, midX, 0.6), 0.86, lerp(za, zr, 0.4) + 2.6, lerp(53, 50, e));
    },
  };
  const s2 = {
    dynamic(cam, t) {
      const u = clamp((t - 2.2) / 2.675);
      const e = easeInOutSine(u);
      const za = zAmber(t), zr = zRed(t);
      const w = smooth(seg(t, 2.75, 3.55));
      const tx = lerp((xAmber(t) + xRed(t)) * 0.5, xAmber(t) + 0.25, w);
      const tz = lerp((za + zr) * 0.5, za + 0.2, w);
      const offX = lerp(2.2, 4.6, e), offY = lerp(12.6, 15.2, e), offZ = lerp(6.4, 3.0, e);
      aim(cam, tx + offX, offY, tz + offZ, tx, 0.15, tz - 0.3, lerp(50, 48, e));
    },
  };
  const shots = [{ t0: 0, t1: 2.2, dynamic: s1.dynamic }, { t0: 2.2, t1: 4.875, dynamic: s2.dynamic }];

  return {
    id: "b2", start: 4.1, end: 8.975, group: g,
    hideBase: [],
    update(lt) {
      runBg(lt);
      const p = place(lt);
      // brake lights flare from the moment the amber car brakes
      const br = smooth(seg(lt, 1.7, 1.95)) * (1 - smooth(seg(lt, 4.5, 4.85)));
      amber.setBrake(br);
      red.setBrake(0.15);
      // hazard triangle alive
      tri.userData.innerMat.emissiveIntensity = 1.1 + 0.55 * Math.sin(lt * 9.5);
      tri.rotation.z = 0.035 * Math.sin(lt * 7.5);
      // expanding danger rings around the amber car's rear
      const baseZ = p.za + 3.15, baseX = p.xa;
      rings.forEach((r, i) => {
        const c = mod(lt * 0.95 + i * 0.5, 1);
        r.position.set(baseX, 0.035, baseZ);
        const sc = 1.0 + 4.6 * c;
        r.scale.set(sc, sc * 1.35, 1);
        r.material.opacity = (1 - c) * 0.7 * smooth(seg(lt, 1.25, 1.9)) * (1 - smooth(seg(lt, 4.55, 4.85)));
      });
      const ringA = rings[0].material.opacity;
      dangerLight.position.set(baseX, 0.8, baseZ);
      dangerLight.intensity = 16 * ringA;
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* ============================================================
   BEAT 03 — Jangan berhenti/parkir di bahu jalan (pilot + piknik!)
   ============================================================ */
export function makeBeat03() {
  const g = new THREE.Group();

  /* parked hero car + warning props (pilot heritage) */
  const parked = buildCar({ color: 0xefe7d6, roofColor: 0xe25345, parked: true });
  parked.group.position.set(7.15, 0, -6.0);
  parked.group.traverse((o) => { if (o.isMesh) o.receiveShadow = false; });
  parked.setHazard(0);
  g.add(parked.group);
  const hazardLight = new THREE.PointLight(0xff9a2e, 0, 9, 2.0);
  hazardLight.position.set(7.15, 1.25, -3.0); g.add(hazardLight);

  g.add(buildCone(5.95, -1.7, 1), buildCone(5.88, 0.2, 1), buildCone(5.82, 2.1, 1), buildCone(5.78, 4.0, 1));
  const tri = buildTriangle(); tri.position.set(6.55, 0.82, -2.55); g.add(tri);

  /* --- NEW: picnic + photo shoot on the shoulder, ahead of the parked car --- */
  const picnic = new THREE.Group();
  const rug = buildPicnicRug(2.15, 1.85); rug.position.set(8.35, 0.012, -9.45); picnic.add(rug);

  // poser (teal top, mustard trousers) posing for the photo, waving at the camera
  const poser = buildPerson({ shirt: 0x18b7a4, pants: 0xe6a52e, skin: 0xf2bd8d, longHair: true, hair: 0x3a241d, scale: 0.94 });
  poser.group.position.set(7.62, 0.02, -8.95); poser.group.rotation.y = -0.89;
  poser.armL.rotation.z = -2.35; poser.armL.rotation.x = 0.15;
  poser.armR.rotation.z = 0.14; poser.armR.rotation.x = 0.08;
  picnic.add(poser.group);

  // photographer (coral top, sun hat) holding a little camera up to the face
  const photog = buildPerson({ shirt: 0xf25b4b, pants: 0x2f4a72, skin: 0xf6c59a, cap: "sun", capColor: 0xf3d68a, scale: 0.94 });
  photog.group.position.set(9.0, 0.02, -9.98); photog.group.rotation.y = 2.25;
  photog.armR.rotation.x = 2.0; photog.armR.rotation.z = -0.38;
  photog.armL.rotation.x = 1.82; photog.armL.rotation.z = 0.42;
  const cameraProp = new THREE.Group();
  addMesh(cameraProp, rbox(0.28, 0.2, 0.16, 0.05, 2), std(0x222836, { roughness: 0.5, metalness: 0.3 }), 0, 0, 0);
  addMesh(cameraProp, new THREE.CylinderGeometry(0.075, 0.09, 0.14, 14), std(0x0f1420, { roughness: 0.35, metalness: 0.5 }), 0, 0, -0.14, { rx: Math.PI / 2 });
  addMesh(cameraProp, rbox(0.11, 0.08, 0.03, 0.02, 2), std(0xbfe8ff, { emissive: 0x6fd8ff, emissiveIntensity: 1.8, roughness: 0.3 }), 0, 0.04, 0.09, { cast: false });
  cameraProp.position.set(0.02, 1.61, -0.4);
  photog.upper.add(cameraProp);
  const flashMat = new THREE.SpriteMaterial({ map: S.glowTex, color: 0xfff6d8, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false });
  const flash = new THREE.Sprite(flashMat); flash.position.set(0, 0.04, -0.3); flash.scale.set(1.5, 1.5, 1); cameraProp.add(flash);
  picnic.add(photog.group);

  // child sitting on the rug between them, waving at the camera
  const kid = buildPerson({ shirt: 0xffcf48, pants: 0x2d5f9e, skin: 0xf6c59a, scale: 0.66, sit: true });
  kid.group.position.set(8.68, 0.02, -9.02); kid.group.rotation.y = 2.72;
  kid.armR.rotation.z = 2.2; kid.armR.rotation.x = 0.3;
  kid.armL.rotation.z = -0.25;
  picnic.add(kid.group);

  // basket, cooler, snacks, cold drinks
  const basket = buildBasket(); basket.position.set(9.06, 0.03, -8.86); basket.rotation.y = 0.5; picnic.add(basket);
  const cooler = new THREE.Group();
  addMesh(cooler, rbox(0.58, 0.36, 0.4, 0.09, 2), std(0x3d7de0, { roughness: 0.45 }), 0, 0.2, 0);
  addMesh(cooler, rbox(0.62, 0.1, 0.44, 0.05, 2), std(0xf4efe4, { roughness: 0.5 }), 0, 0.41, 0);
  addMesh(cooler, rbox(0.24, 0.06, 0.08, 0.03, 2), std(0xd9e2f2, { roughness: 0.4 }), 0, 0.49, 0);
  cooler.position.set(7.55, 0.03, -10.02); cooler.rotation.y = 0.22; picnic.add(cooler);
  const plateM = std(0xf6f0e4, { roughness: 0.5 });
  addMesh(picnic, new THREE.CylinderGeometry(0.3, 0.26, 0.04, 22), plateM, 8.1, 0.07, -10.0, { cast: false });
  for (const [fx, fz, col] of [[8.0, -9.94, 0xff8a3d], [8.14, -10.06, 0xe94b3b], [8.24, -9.92, 0x8fce4f], [8.08, -9.9, 0xffd257]]) {
    addMesh(picnic, new THREE.SphereGeometry(0.09, 12, 10), std(col, { roughness: 0.45 }), fx, 0.17, fz, { cast: false });
  }
  const cupM = std(0xf7f2e6, { roughness: 0.4 });
  for (const [cx, cz, col] of [[8.58, -10.12, 0xff9a3c], [8.74, -10.04, 0x6fd3e8], [8.9, -10.14, 0xf25b4b]]) {
    addMesh(picnic, new THREE.CylinderGeometry(0.075, 0.065, 0.25, 12), std(col, { roughness: 0.4, emissive: col, emissiveIntensity: 0.12 }), cx, 0.16, cz, { cast: false });
    addMesh(picnic, new THREE.CylinderGeometry(0.08, 0.08, 0.03, 12), cupM, cx, 0.3, cz, { cast: false });
  }
  // balloon bobbing above the rug near the guardrail
  const balloon = new THREE.Mesh(new THREE.SphereGeometry(0.3, 20, 16), std(0xff5a4a, { roughness: 0.25, metalness: 0.1, emissive: 0x511008, emissiveIntensity: 0.4 }));
  balloon.position.set(9.16, 2.78, -8.78); balloon.castShadow = true; picnic.add(balloon);
  const stringLine = new THREE.Line(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, 1, 0)]), new THREE.LineBasicMaterial({ color: 0xf4ead8, transparent: true, opacity: 0.65 }));
  picnic.add(stringLine);
  g.add(picnic);

  /* traffic (same deterministic pilots as the approved pilot) */
  const vehicles = [
    { b: buildTruck({ color: 0x1fa28c, cargoColor: 0xefe8d6 }), laneX: 0.05, speed: 14, phase: 53 },
    { b: buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), laneX: 3.55, speed: 22, phase: 145 },
    { b: buildCar({ color: 0xece2cf, roofColor: 0x1fa28c }), laneX: 3.55, speed: 19, phase: 157.95 },
    { b: buildCar({ color: 0xe8523f, roofColor: 0x2a2f42 }), laneX: 0.05, speed: 22, phase: 179.2 },
    { b: buildCar({ color: 0x2f9e73, roofColor: 0xece2cf }), laneX: -3.425, speed: 18, phase: 20 },
  ];
  for (const v of vehicles) { v.b.group.position.x = v.laneX; g.add(v.b.group); }
  const run = makeLoop(vehicles, 40, 200);

  // orbit retuned so the picnic + photo shoot stay in frame through the whole move
  const orbitA = { target: new THREE.Vector3(7.95, 0.95, -7.1), ang: 173, rad: 8.3, h: 1.42, fov: 49 };
  const orbitB = { target: new THREE.Vector3(7.75, 1.9, -7.1), ang: 328, rad: 11.6, h: 5.4, fov: 43.5 };
  const shots = [
    { t0: 0, t1: 1.9, posA: [15.5, 17.2, 27.5], posB: [9.5, 8.3, 18.2], lookA: [0.4, 0.0, -22.0], lookB: [4.8, 0.7, -8.4], fovA: 47, fovB: 44 },
    { t0: 1.9, t1: 3.9, posA: [-5.78, 0.62, 15.8], posB: [-4.88, 0.56, 8.4], lookA: [4.3, 1.15, -7.0], lookB: [5.9, 0.85, -6.1], fovA: 53, fovB: 50 },
    { t0: 3.9, t1: 5.5, posA: [7.6, 25.2, 1.6], posB: [4.9, 23.2, -2.2], lookA: [4.9, 0.0, -4.7], lookB: [5.6, 0.0, -5.2], fovA: 50, fovB: 48 },
    { t0: 5.5, t1: 7.95, orbit: true, targetA: orbitA.target.toArray(), targetB: orbitB.target.toArray(), angA: orbitA.ang, angB: orbitB.ang, radA: orbitA.rad, radB: orbitB.rad, hA: orbitA.h, hB: orbitB.h, fovA: orbitA.fov, fovB: orbitB.fov, bulge: 2.1 },
  ];

  return {
    id: "b3", start: 8.975, end: 16.9, group: g,
    hideBase: [],
    update(lt) {
      run(lt);
      const hb = 0.5 + 0.5 * Math.tanh(12 * Math.sin(2 * Math.PI * 1.35 * lt));
      parked.setHazard(hb);
      hazardLight.intensity = 6 * hb;
      // living picnic: waving child, posing adult, photo flashes, bobbing balloon
      kid.armR.rotation.z = 2.15 + 0.3 * Math.sin(lt * 5.2);
      kid.head.rotation.z = 0.07 * Math.sin(lt * 3.1);
      poser.armL.rotation.z = -2.35 + 0.16 * Math.sin(lt * 3.6);
      poser.group.position.y = 0.02 + 0.028 * Math.abs(Math.sin(lt * 3.1));
      photog.upper.rotation.x = 0.03 * Math.sin(lt * 2.2);
      const fl = Math.pow(Math.max(0, Math.sin(2 * Math.PI * 0.8 * (lt - 5.2))), 10);
      flashMat.opacity = 0.95 * fl; flash.scale.setScalar(1.0 + 1.3 * fl);
      balloon.position.y = 2.78 + 0.09 * Math.sin(lt * 2.1);
      balloon.rotation.z = 0.14 * Math.sin(lt * 1.6);
      stringLine.position.set(9.14, 0.55, -8.8);
      stringLine.scale.y = 1.95; stringLine.rotation.z = -0.04 + 0.045 * Math.sin(lt * 1.6);
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* ============================================================
   BEAT 04 — Bahu jalan hanya untuk keadaan darurat
   ============================================================ */
export function makeBeat04() {
  const g = new THREE.Group();
  const car = buildCar({ color: 0xd9533f, roofColor: 0x2a2f42, parked: true });
  car.group.position.set(7.12, 0, -5.0); g.add(car.group);
  const hazLight = new THREE.PointLight(0xff9a2e, 0, 10, 2); hazLight.position.set(7.12, 1.35, -1.9); g.add(hazLight);

  const tri = buildTriangle(); tri.position.set(6.42, 0.83, -1.45); tri.scale.setScalar(1.18); g.add(tri);
  for (const [cx, cz] of [[5.95, 0.55], [5.88, 2.2], [5.82, 3.9], [5.98, -0.6]]) g.add(buildCone(cx, cz, 1));
  // emergency kit on the roof — a small readable detail
  const kit = new THREE.Group();
  addMesh(kit, rbox(0.62, 0.34, 0.42, 0.09, 2), std(0xf6f1e6, { roughness: 0.5 }), 0, 0, 0);
  const redM = std(0xe23d33, { roughness: 0.45, emissive: 0x5a0d08, emissiveIntensity: 0.5 });
  addMesh(kit, new THREE.BoxGeometry(0.26, 0.085, 0.02), redM, 0, 0, 0.218, { cast: false });
  addMesh(kit, new THREE.BoxGeometry(0.085, 0.26, 0.02), redM, 0, 0, 0.218, { cast: false });
  addMesh(kit, new THREE.BoxGeometry(0.26, 0.085, 0.02), redM, 0, 0, -0.218, { cast: false });
  addMesh(kit, new THREE.BoxGeometry(0.085, 0.26, 0.02), redM, 0, 0, -0.218, { cast: false });
  addMesh(kit, rbox(0.2, 0.07, 0.08, 0.03, 2), S.dark, 0, 0.19, 0);
  kit.position.set(7.12, 1.86, -5.75); g.add(kit);

  const vehicles = [
    { b: buildTruck({ color: 0x1fa28c, cargoColor: 0xefe8d6 }), laneX: 0.05, speed: 14, phase: 53 },
    { b: buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), laneX: 3.55, speed: 22, phase: 145 },
    { b: buildCar({ color: 0xece2cf, roofColor: 0x1fa28c }), laneX: 3.55, speed: 19, phase: 157.95 },
    { b: buildCar({ color: 0xffc247, roofColor: 0x2a2f42 }), laneX: 0.05, speed: 22, phase: 179.2 },
    { b: buildCar({ color: 0x2f9e73, roofColor: 0xece2cf }), laneX: -3.425, speed: 18, phase: 20 },
    { b: buildCar({ color: 0xf0e9dc, roofColor: 0x2e3a58 }), laneX: -3.425, speed: 21, phase: 95 },
  ];
  for (const v of vehicles) { v.b.group.position.x = v.laneX; g.add(v.b.group); }
  const run = makeLoop(vehicles, 40, 200);

  const shots = [
    { t0: 0, t1: 1.95, posA: [9.6, 2.4, 8.0], posB: [11.0, 2.9, 5.0], lookA: [6.7, 1.0, -4.5], lookB: [6.8, 0.95, -4.2], fovA: 46, fovB: 48 },
    { t0: 1.95, t1: 3.7, posA: [11.0, 2.9, 5.0], posB: [2.5, 9.0, 9.5], lookA: [6.8, 0.95, -4.2], lookB: [6.2, 0.2, -1.0], fovA: 48, fovB: 44 },
  ];
  return {
    id: "b4", start: 16.9, end: 20.55, group: g,
    hideBase: [],
    update(lt) {
      run(lt);
      const hb = 0.5 + 0.5 * Math.tanh(12 * Math.sin(2 * Math.PI * 1.4 * lt));
      car.setHazard(hb); hazLight.intensity = 7 * hb;
      tri.userData.innerMat.emissiveIntensity = 0.95 + 0.45 * Math.sin(lt * 8.5);
      tri.rotation.z = 0.04 * Math.sin(lt * 6.8);
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}
