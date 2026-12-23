import { THREE, rbox, std, addMesh, addSprite, clamp, lerp, seg, smooth, smoother, mod, easeInOutSine, easeOutCubic, easeOutBack, easeInOutCubic, RAD, canvasTex, makeRectSign, makeDiscSign, signMat } from "./lib.js";
import { S, buildCar, buildTruck, buildBus, buildPoliceCar, glowMat } from "./vehicles.js";
import { buildCone, buildPerson, addSpeedSign, buildSign, buildStripedBarrier } from "./props.js";
import { buildGantry, buildBillboard } from "./env.js";
import { aim, pickShot } from "./cam.js";

function makeLoop(list, startZ = 42, len = 210) {
  return (lt) => {
    for (const v of list) {
      const d = v.phase + v.speed * lt;
      v.b.group.position.z = startZ - mod(d, len);
      if (v.laneX !== undefined) v.b.group.position.x = v.laneX;
      for (const w of v.b.wheels) w.rotation.x = -d / v.b.wheelR;
    }
  };
}

function tube(parent, a, b, r, mat) {
  const va = new THREE.Vector3(...a), vb = new THREE.Vector3(...b);
  const len = va.distanceTo(vb);
  const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, len, 8), mat);
  m.position.copy(va).add(vb).multiplyScalar(0.5);
  m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), vb.clone().sub(va).normalize());
  m.castShadow = true; parent.add(m);
  return m;
}

/* ============================================================
   BEAT 11 — Patuhi rambu dan arahan petugas (4.375 s)
   ============================================================ */
export function makeBeat11() {
  const g = new THREE.Group();

  /* big speed-limit sign on the shoulder */
  const sign = addSpeedSign(g, 8.35, -6.6, "speed80", 1.3);
  const plateTex = makeRectSign(["BATAS KECEPATAN"], { w: 640, h: 150, bg: "#f4f1e6", fg: "#16233a", border: "#16233a" });
  addMesh(g, new THREE.PlaneGeometry(1.9, 0.45), signMat(plateTex, 0.35), 8.35, 3.72, -6.44, { cast: false });
  addMesh(g, rbox(1.98, 0.53, 0.06, 0.04, 2), std(0x566078, { roughness: 0.5, metalness: 0.6 }), 8.35, 3.72, -6.48, { cast: false });
  // little amber beacon on top of the pole
  addMesh(g, new THREE.SphereGeometry(0.11, 12, 10), std(0xffb02e, { emissive: 0xff8a12, emissiveIntensity: 3.0, roughness: 0.3 }), 8.35, 5.95, -6.6, { cast: false });
  addSprite(g, glowMat(0xffa026, 0.8), 8.35, 5.95, -6.55, 1.5);

  /* officer directing traffic on the shoulder edge */
  const officer = buildPerson({ shirt: 0x3a6ad4, pants: 0x1d2b4a, skin: 0xf2bd8d, cap: "officer", capColor: 0x2b56b4, vest: true, longSleeve: true, scale: 1.02 });
  officer.group.position.set(6.45, 0.02, -5.55); officer.group.rotation.y = Math.PI;
  // glowing traffic baton in the left hand
  addMesh(officer.armL, new THREE.CylinderGeometry(0.045, 0.05, 0.46, 10), std(0xff5a3a, { emissive: 0xff2a10, emissiveIntensity: 3.2, roughness: 0.3 }), 0, -0.88, 0);
  const batonGlow = glowMat(0xff5a3a, 0.9);
  addSprite(officer.armL, batonGlow, 0, -1.1, 0, 1.3);
  g.add(officer.group);

  /* cones + patrol car parked behind */
  g.add(buildCone(5.72, -3.4, 1.05), buildCone(5.78, -8.1, 1.05), buildCone(8.72, -9.0, 1.05));
  const patrol = buildPoliceCar();
  patrol.group.position.set(5.6, 0, -16.0); patrol.group.rotation.y = Math.PI;
  g.add(patrol.group);

  /* white car that slows down as it reaches the officer */
  const slow = buildCar({ color: 0xf0ece2, roofColor: 0x2c4f9a });
  g.add(slow.group);

  /* background traffic on the two left lanes */
  const bg = [
    { b: buildTruck({ color: 0x2c5eb8, cargoColor: 0xefe8d6 }), laneX: -3.425, speed: 13.5, phase: 64 },
    { b: buildCar({ color: 0xf0e9dc, roofColor: 0x2e3a58 }), laneX: -3.425, speed: 13.5, phase: 164 },
    { b: buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), laneX: 0.05, speed: 18.5, phase: 20 },
    { b: buildCar({ color: 0xffc247, roofColor: 0x2f9e73 }), laneX: 0.05, speed: 18.5, phase: 122 },
  ];
  for (const v of bg) { v.b.group.position.x = v.laneX; g.add(v.b.group); }
  const runBg = makeLoop(bg, 44, 214);

  const shots = [
    { t0: 0, t1: 2.1, orbit: true, targetA: [8.35, 4.35, -6.65], targetB: [8.35, 4.4, -6.65], angA: 25, angB: -15, radA: 5.6, radB: 4.9, hA: 2.35, hB: 3.15, fovA: 48, fovB: 43, bulge: 0.2 },
    { t0: 2.1, t1: 4.375, orbit: true, targetA: [6.3, 1.3, -5.35], targetB: [6.35, 1.34, -5.35], angA: 25, angB: -5, radA: 5.7, radB: 5.0, hA: 1.9, hB: 1.5, fovA: 46, fovB: 42, bulge: 0.25 },
  ];

  return {
    id: "b11", start: 63.312, end: 67.687, group: g,
    hideBase: ["noPark", "gantry"],
    update(lt) {
      runBg(lt);
      // officer gestures
      officer.armR.rotation.x = 0.4;
      officer.armR.rotation.z = 1.4 + 0.62 * Math.sin(lt * 5.2);
      officer.armL.rotation.x = 0.75 + 0.12 * Math.sin(lt * 2.4);
      officer.armL.rotation.z = -0.3;
      officer.group.rotation.y = Math.PI + 0.14 * Math.sin(lt * 1.9);
      officer.group.position.y = 0.02 + 0.02 * Math.abs(Math.sin(lt * 5.2));
      officer.head.rotation.y = 0.25 * Math.sin(lt * 1.6 + 0.5);
      batonGlow.opacity = 0.75 + 0.2 * Math.sin(lt * 9);

      // white car brakes and stops just before the officer
      const u = easeOutCubic(seg(lt, 0.0, 4.15));
      const zc = lerp(26, -1.9, u);
      slow.group.position.set(3.55, 0, zc);
      slow.group.rotation.z = 0.018 * Math.sin(Math.PI * Math.min(1, seg(lt, 1.4, 3.6)));
      for (const w of slow.wheels) w.rotation.x = -(26 - zc) / slow.wheelR;
      slow.setBrake(0.25 + 0.75 * smooth(seg(lt, 0.8, 2.2)));
      patrol.setBeacon(lt);
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* ============================================================
   BEAT 12 — Pejalan kaki, sepeda & kendaraan terlarang tidak boleh masuk
   Gate barrier scene: pedestrian, cyclist and truck try to enter, then
   the barrier drops when the fourth rule lands (local ~4.1 s).
   ============================================================ */
export function makeBeat12() {
  const g = new THREE.Group();

  /* ---------- toll gate structure across the road at z = -13.3 ---------- */
  const gate = new THREE.Group(); g.add(gate);
  const gatePole = std(0x3b4763, { roughness: 0.5, metalness: 0.55 });
  const gateBody = std(0x24345c, { roughness: 0.6, metalness: 0.25 });
  const amberM = std(0xffc24a, { roughness: 0.5, emissive: 0x6b4200, emissiveIntensity: 0.8, metalness: 0.2 });
  for (const px of [-6.9, 10.15]) addMesh(gate, new THREE.CylinderGeometry(0.28, 0.34, 6.2, 14), gatePole, px, 3.1, -13.5);
  addMesh(gate, rbox(19.8, 0.86, 3.7, 0.22, 2), gateBody, 1.6, 6.35, -13.4);
  addMesh(gate, rbox(19.9, 0.2, 3.8, 0.08, 2), amberM, 1.6, 5.86, -13.4, { cast: false });
  const roofLight = std(0xfff0cc, { emissive: 0xffd88a, emissiveIntensity: 2.8, roughness: 0.3 });
  for (let lx = -5.2; lx <= 8.6; lx += 3.45) addMesh(gate, rbox(1.5, 0.09, 0.5, 0.04, 2), roofLight, lx, 5.9, -12.3, { cast: false });
  // "GERBANG TOL" fascia sign facing approaching traffic
  const gateTex = canvasTex(1024, 216, (x, w, h) => {
    x.fillStyle = "#0f8a70"; x.beginPath(); x.roundRect(6, 6, w - 12, h - 12, 44); x.fill();
    x.lineWidth = 9; x.strokeStyle = "#f6f2e4"; x.beginPath(); x.roundRect(22, 22, w - 44, h - 44, 34); x.stroke();
    x.fillStyle = "#ffffff"; x.textAlign = "center"; x.textBaseline = "middle";
    x.font = "700 122px Fredoka"; x.fillText("GERBANG TOL", w / 2, h / 2 + 8);
  });
  addMesh(gate, new THREE.PlaneGeometry(6.0, 1.26), signMat(gateTex, 0.5), 2.8, 6.5, -11.5, { cast: false });
  // three prohibition discs along the fascia (pedestrian, bike, truck)
  const discY = 5.05;
  [["pedestrian", 1.2], ["bike", 2.8], ["truck", 4.4]].forEach(([kind, dx]) => {
    addMesh(gate, new THREE.BoxGeometry(1.16, 1.16, 0.12), std(0x1e2942, { roughness: 0.55, metalness: 0.3 }), dx, discY, -11.82, { cast: false });
    addMesh(gate, new THREE.PlaneGeometry(1.06, 1.06), signMat(makeDiscSign(kind), 0.4), dx, discY, -11.74, { cast: false });
  });
  addMesh(gate, rbox(4.9, 0.16, 0.16, 0.06, 2), gatePole, 2.8, 5.68, -11.85, { cast: false });
  // toll booth
  addMesh(gate, rbox(1.55, 2.6, 1.8, 0.16, 3), std(0xf1ecdf, { roughness: 0.55 }), 6.8, 1.3, -12.8);
  addMesh(gate, rbox(1.72, 0.5, 1.96, 0.12, 2), std(0x178e79, { roughness: 0.5 }), 6.8, 2.78, -12.8);
  addMesh(gate, new THREE.PlaneGeometry(1.05, 0.9), std(0xffe2a0, { emissive: 0xffb84d, emissiveIntensity: 1.9, roughness: 0.3 }), 6.8, 1.75, -11.88, { cast: false });
  addMesh(gate, rbox(1.2, 0.09, 0.09, 0.04, 2), std(0x24345c, { roughness: 0.5 }), 6.8, 1.24, -11.86, { cast: false });

  /* barrier arm (pivot on the shoulder side, swings across lane 3) */
  const armPivot = new THREE.Group(); armPivot.position.set(9.32, 1.18, -11.5); g.add(armPivot);
  const armRed = std(0xe64a3a, { roughness: 0.45, metalness: 0.1 }), armWhite = std(0xf6f1e4, { roughness: 0.45, metalness: 0.1 });
  for (let i = 0; i < 6; i++) addMesh(armPivot, rbox(1.2, 0.17, 0.17, 0.06, 2), i % 2 ? armWhite : armRed, -0.62 - i * 1.2, 0, 0);
  addMesh(armPivot, new THREE.SphereGeometry(0.13, 12, 10), std(0xff3b30, { emissive: 0xff2015, emissiveIntensity: 2.6, roughness: 0.3 }), -7.35, 0, 0, { cast: false });
  const armGlow = glowMat(0xff3b30, 0.92);
  addSprite(armPivot, armGlow, -7.35, 0, 0.05, 1.5);
  addMesh(g, rbox(0.46, 1.22, 0.5, 0.1, 2), std(0xf2b93b, { roughness: 0.5, metalness: 0.1 }), 9.32, 0.61, -11.5);
  addMesh(g, rbox(0.5, 0.16, 0.54, 0.05, 2), std(0x232c42, { roughness: 0.5, metalness: 0.2 }), 9.32, 1.24, -11.5, { cast: false });

  /* prohibition sign cluster on a pole on the shoulder */
  const signPole = new THREE.Group(); signPole.position.set(8.05, 0, -8.6); g.add(signPole);
  addMesh(signPole, new THREE.CylinderGeometry(0.07, 0.09, 4.75, 10), std(0x7a8498, { roughness: 0.5, metalness: 0.55 }), 0, 2.38, 0);
  [["pedestrian", 4.2], ["bike", 3.3], ["truck", 2.4]].forEach(([kind, y]) => {
    addMesh(signPole, new THREE.CircleGeometry(0.5, 32), std(0x566078, { roughness: 0.5, metalness: 0.6 }), 0, y, 0.05, { cast: false, ry: Math.PI });
    addMesh(signPole, new THREE.CircleGeometry(0.46, 32), signMat(makeDiscSign(kind), 0.36), 0, y, 0.125, { cast: false });
  });
  const dilarangTex = makeRectSign(["DILARANG MASUK"], { w: 896, h: 190, bg: "#c9342b", fg: "#ffffff", border: "#fff4e6" });
  addMesh(signPole, new THREE.PlaneGeometry(1.36, 0.34), signMat(dilarangTex, 0.42), 0, 1.58, 0.14, { cast: false });
  addMesh(signPole, rbox(1.46, 0.42, 0.06, 0.04, 2), std(0x566078, { roughness: 0.5, metalness: 0.6 }), 0, 1.58, 0.085, { cast: false });

  /* ---------- pedestrian (woman with backpack) ---------- */
  const ped = buildPerson({ shirt: 0xf25b4b, pants: 0x2b3c62, skin: 0xf2bd8d, longHair: true, hair: 0x2c1d17, scale: 0.96 });
  addMesh(ped.upper, rbox(0.5, 0.56, 0.24, 0.11, 2), std(0x1f9b86, { roughness: 0.62 }), 0, 1.16, 0.32);
  addMesh(ped.upper, rbox(0.36, 0.2, 0.1, 0.05, 2), std(0xffcf48, { roughness: 0.6 }), 0, 1.06, 0.45, { cast: false });
  g.add(ped.group);

  /* ---------- cyclist + bicycle ---------- */
  const bike = new THREE.Group(); g.add(bike);
  const bikeFrame = std(0x18a58c, { roughness: 0.4, metalness: 0.35 });
  const bikeDark = std(0x1b2233, { roughness: 0.6, metalness: 0.3 });
  const wheelGeo = new THREE.TorusGeometry(0.4, 0.05, 8, 26);
  const wheelMat = std(0x1a1e2a, { roughness: 0.85 });
  const wheels = [];
  for (const wz of [-0.56, 0.56]) {
    const pivot = new THREE.Group(); pivot.position.set(0, 0.42, wz); bike.add(pivot);
    const w = new THREE.Mesh(wheelGeo, wheelMat); w.rotation.y = Math.PI / 2; w.castShadow = true; pivot.add(w);
    const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.12, 8), S.chrome); hub.rotation.z = Math.PI / 2; pivot.add(hub);
    for (let k = 0; k < 4; k++) {
      const sp = new THREE.Mesh(new THREE.BoxGeometry(0.02, 0.74, 0.02), S.chrome); sp.rotation.x = (k * Math.PI) / 4; pivot.add(sp);
    }
    wheels.push(pivot);
  }
  tube(bike, [0, 0.42, 0.56], [0, 0.38, 0.08], 0.035, bikeFrame);
  tube(bike, [0, 0.42, 0.56], [0, 0.88, 0.26], 0.032, bikeFrame);
  tube(bike, [0, 0.38, 0.08], [0, 0.88, 0.26], 0.038, bikeFrame);
  tube(bike, [0, 0.38, 0.08], [0, 0.95, -0.36], 0.038, bikeFrame);
  tube(bike, [0, 0.88, 0.26], [0, 0.95, -0.36], 0.036, bikeFrame);
  tube(bike, [0, 0.42, -0.56], [0, 1.02, -0.4], 0.032, bikeDark);
  tube(bike, [-0.27, 1.02, -0.4], [0.27, 1.02, -0.4], 0.03, bikeDark);
  addMesh(bike, rbox(0.18, 0.07, 0.3, 0.035, 2), std(0x22273a, { roughness: 0.7 }), 0, 0.93, 0.28);
  // front basket with a little bag
  addMesh(bike, rbox(0.36, 0.24, 0.28, 0.06, 2), std(0xc98a3c, { roughness: 0.75 }), 0, 0.86, -0.66);
  addMesh(bike, rbox(0.24, 0.18, 0.2, 0.06, 2), std(0xf6f0e4, { roughness: 0.6 }), 0, 0.94, -0.66, { cast: false });

  const rider = buildPerson({ shirt: 0x18a58c, pants: 0x2c3a5c, skin: 0xf2bd8d, cap: "safety", capColor: 0xf25b4b, scale: 0.9, sit: true });
  rider.upper.rotation.x = -0.42;
  bike.add(rider.group);
  rider.group.position.set(0, 0.46, 0.2);

  /* ---------- restricted truck approaching lane 3 ---------- */
  const truck = buildTruck({ color: 0x2f6be0, cargoColor: 0xf1ead8 });
  truck.group.scale.setScalar(1.12);
  g.add(truck.group);
  // hazard stripes on the tailgate + warning plate
  const hazardStripeM = std(0xffc24a, { roughness: 0.5, emissive: 0x5a3a00, emissiveIntensity: 0.6 });
  for (let i = -1; i <= 1; i++) addMesh(truck.group, rbox(0.5, 0.1, 0.06, 0.03, 2), hazardStripeM, i * 0.56, 0.92, 3.92, { cast: false });
  addMesh(truck.group, rbox(1.1, 0.34, 0.05, 0.04, 2), std(0xf6f1e4, { roughness: 0.55, emissive: 0x44403a, emissiveIntensity: 0.5 }), 0, 1.3, 3.92, { cast: false });

  /* background traffic (lanes 1 & 2 only) */
  const bg = [
    { b: buildCar({ color: 0xf0e9dc, roofColor: 0x2e3a58 }), laneX: -3.425, speed: 14, phase: 52 },
    { b: buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), laneX: -3.425, speed: 14, phase: 152 },
    { b: buildCar({ color: 0xffc247, roofColor: 0x2f9e73 }), laneX: 0.05, speed: 19, phase: 12 },
    { b: buildCar({ color: 0xe8523f, roofColor: 0x2a2f42 }), laneX: 0.05, speed: 19, phase: 118 },
  ];
  for (const v of bg) { v.b.group.position.x = v.laneX; g.add(v.b.group); }
  const runBg = makeLoop(bg, 46, 218);

  /* ---------- pedestrians / cyclist timing ---------- */
  const pedZ = (t) => {
    if (t < 4.15) return -2.1 - 1.18 * t;
    if (t < 4.8) return -2.1 - 1.18 * 4.15;
    if (t < 6.7) return -7.0 + 1.28 * (t - 4.8);
    return -4.57;
  };
  const cycZ = (t) => {
    if (t < 4.15) return -0.4 - 1.32 * t;
    if (t < 4.95) return -0.4 - 1.32 * 4.15;
    if (t < 6.85) return -5.88 + 1.32 * (t - 4.95);
    return -3.37;
  };
  const yawOf = (t, turnAt, endAt) => {
    const e = easeInOutSine(seg(t, turnAt, endAt));
    return Math.PI * e;
  };

  const shots = [
    { t0: 0, t1: 1.55, posA: [0.6, 6.2, 15.0], posB: [2.0, 5.2, 10.5], lookA: [3.2, 2.9, -9.5], lookB: [3.9, 2.4, -8.8], fovA: 50, fovB: 46 },
    {
      t0: 1.55, t1: 3.05,
      dynamic(cam, lt) {
        const zc = cycZ(lt);
        const e = easeInOutSine(seg(lt, 1.55, 3.05));
        aim(cam, lerp(5.05, 5.15, e), lerp(1.78, 1.62, e), zc - lerp(5.6, 5.1, e), 7.86, 1.1, zc - 0.05, lerp(45, 43, e));
      },
    },
    { t0: 3.05, t1: 4.85, orbit: true, targetA: [5.85, 1.55, -8.6], targetB: [5.85, 1.68, -8.6], angA: 17, angB: 6, radA: 12.4, radB: 10.8, hA: 2.6, hB: 2.2, fovA: 49, fovB: 46, bulge: 0.25 },
    { t0: 4.85, t1: 7.413, orbit: true, targetA: [5.95, 1.72, -7.5], targetB: [6.34, 1.9, -7.6], angA: 13, angB: 1, radA: 8.6, radB: 8.0, hA: 3.2, hB: 2.35, fovA: 48, fovB: 44, bulge: 0.3 },
  ];

  return {
    id: "b12", start: 67.687, end: 75.1, group: g,
    hideBase: ["gantry", "noPark"],
    update(lt) {
      runBg(lt);
      // during the close-up shots the restriction pole sits a little nearer the booth so the plate stays in frame
      signPole.position.x = lt < 3.0 ? 8.05 : 7.72;

      /* pedestrian */
      const pz = pedZ(lt);
      const pMoving = lt < 4.05 || (lt > 4.9 && lt < 6.6);
      const pPhase = lt < 4.15 ? lt * 6.4 : lt < 4.9 ? 0 : (lt - 4.8) * 6.8;
      ped.group.position.set(6.05, 0.02 + (pMoving ? 0.03 * Math.abs(Math.sin(pPhase)) : 0), pz);
      ped.group.rotation.y = Math.PI * easeInOutSine(seg(lt, 4.18, 4.82)); // faces -z, then turns to +z
      const sw = pMoving ? 0.55 : 0;
      ped.legL.rotation.x = sw * Math.sin(pPhase);
      ped.legR.rotation.x = -sw * Math.sin(pPhase);
      ped.armL.rotation.x = -0.6 * sw * Math.sin(pPhase) + 0.1;
      ped.armR.rotation.x = 0.6 * sw * Math.sin(pPhase) + 0.1;
      ped.upper.rotation.z = pMoving ? 0.035 * Math.sin(pPhase) : 0;
      if (lt > 6.6) { // stands at the line, shakes head
        ped.head.rotation.y = 0.32 * Math.sin((lt - 6.6) * 5.5);
      } else ped.head.rotation.y = 0;

      /* cyclist */
      const cz = cycZ(lt);
      const cMoving = lt < 4.05 || (lt > 5.0 && lt < 6.75);
      const turnE = easeInOutSine(seg(lt, 4.16, 4.94));
      bike.position.set(7.86, 0, cz);
      bike.rotation.y = Math.PI * turnE;
      bike.rotation.z = 0.06 * Math.sin(Math.PI * turnE) + (cMoving ? 0.02 * Math.sin(lt * 5.2) : 0.0);
      const spin = lt < 4.15 ? (1.32 * lt) / 0.4 : lt < 4.95 ? (1.32 * 4.15) / 0.4 : (1.32 * 4.15 + 1.32 * (lt - 4.95)) / 0.4;
      for (const w of wheels) w.rotation.x = -spin;
      const crank = lt < 4.15 ? lt * 7.4 : lt < 4.95 ? Math.sin(lt * 14) * 0.12 : (lt - 4.95) * 7.8;
      const legA = cMoving || lt < 4.95 ? 0.42 * Math.sin(crank) : 0;
      rider.legL.rotation.x = 1.12 + legA;
      rider.legR.rotation.x = 1.12 - legA;
      rider.armL.rotation.x = 1.5; rider.armR.rotation.x = 1.5;
      rider.armL.rotation.z = -0.14; rider.armR.rotation.z = 0.14;
      rider.upper.rotation.x = -0.42 + 0.04 * Math.sin(lt * 5);
      if (lt > 4.15 && lt < 4.95) { bike.rotation.z += 0.05 * Math.sin((lt - 4.15) * 16) * (1 - turnE); }

      /* truck brakes to a stop at the barrier */
      const tu = easeInOutSine(seg(lt, 2.2, 4.95));
      const tz = lerp(16, -5.55, tu);
      truck.group.position.set(3.55, 0, tz);
      truck.group.rotation.z = 0.02 * Math.sin(Math.PI * Math.min(1, seg(lt, 3.6, 4.7)));
      for (const w of truck.wheels) w.rotation.x = -((16 - tz) / 1.12) / truck.wheelR;
      truck.group.visible = lt > 1.9;

      /* barrier arm drops when the ban lands at local ~4.1 */
      const ab = clamp(easeOutBack(seg(lt, 4.12, 4.66), 1.15), 0, 1.06);
      armPivot.rotation.z = lerp(-1.24, 0, ab);
      armPivot.rotation.z += 0.02 * Math.sin(lt * 40) * (lt > 4.66 && lt < 5.0 ? 1 : 0);
      armGlow.opacity = 0.55 + 0.4 * (0.5 + 0.5 * Math.tanh(12 * Math.sin(2 * Math.PI * 1.8 * lt)));
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}
