import { THREE, rbox, std, addMesh, addSprite, clamp, lerp, seg, smooth, mod, easeInOutSine, easeOutCubic, easeOutBack, easeInOutCubic, RAD } from "./lib.js";
import { S, buildCar, buildTruck, buildBus, buildPoliceCar, buildDistractedCar, glowMat } from "./vehicles.js";
import { buildCone, buildTriangle, buildPerson, addPhone, addSpeedSign } from "./props.js";
import { aim, pickShot } from "./cam.js";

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
   BEAT 05 — Kendaraan mogok? Lakukan 4 langkah ini.
   ============================================================ */
export function makeBeat05() {
  const g = new THREE.Group();
  const car = buildCar({ color: 0x1fa28c, roofColor: 0xefe8d6, parked: true });
  car.group.position.set(7.12, 0, -5.2); g.add(car.group);
  const hazLight = new THREE.PointLight(0xff9a2e, 0, 10, 2); hazLight.position.set(7.12, 1.3, -1.8); g.add(hazLight);

  for (const [cx, cz] of [[5.95, 0.55], [5.88, 2.05], [5.82, 3.55]]) g.add(buildCone(cx, cz, 1));
  const tri = buildTriangle(); tri.position.set(6.35, 0.84, -0.95); tri.scale.setScalar(0.001); g.add(tri);

  // breakdown hero in reflective vest, holding a phone
  const hero = buildPerson({ vest: true, shirt: 0x2f4a72, pants: 0x243049, cap: "safety", capColor: 0xf4f0e2 });
  hero.group.position.set(8.78, 0.02, -2.95); hero.group.rotation.y = 2.72; g.add(hero.group);
  const phone = addPhone(hero.armR, 1);

  // patrol car that arrives at step 4
  const patrol = buildPoliceCar(); patrol.group.position.set(7.72, 0, 31); g.add(patrol.group);

  const bg = [
    { b: buildTruck({ color: 0x1fa28c, cargoColor: 0xefe8d6 }), laneX: -3.425, speed: 15, phase: 40 },
    { b: buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), laneX: -3.425, speed: 15, phase: 145 },
    { b: buildCar({ color: 0xe8523f, roofColor: 0x2a2f42 }), laneX: 0.05, speed: 21, phase: 80 },
    { b: buildCar({ color: 0xffc247, roofColor: 0x2f9e73 }), laneX: 0.05, speed: 21, phase: 190 },
    { b: buildCar({ color: 0xece2cf, roofColor: 0x2f6be0 }), laneX: 3.55, speed: 18, phase: 60 },
    { b: buildCar({ color: 0x2f9e73, roofColor: 0xece2cf }), laneX: 3.55, speed: 18, phase: 160 },
  ];
  for (const v of bg) { v.b.group.position.x = v.laneX; g.add(v.b.group); }
  const runBg = makeLoop(bg, 45, 210);

  const pv = new THREE.Vector3(8.2, 1.6, -2.5);
  const shots = [
    { t0: 0, t1: 1.8, orbit: true, targetA: [7.1, 0.95, -5.0], targetB: [7.12, 1.0, -5.0], angA: 342, angB: 24, radA: 4.9, radB: 4.55, hA: 1.08, hB: 0.92, fovA: 50, fovB: 46 },
    { t0: 1.8, t1: 3.95, orbit: true, targetA: [6.35, 0.72, -0.95], targetB: [6.35, 0.7, -0.95], angA: 338, angB: 408, radA: 3.55, radB: 3.15, hA: 0.74, hB: 0.68, fovA: 46, fovB: 50, bulge: 0.32 },
    { t0: 3.95, t1: 6.15, orbit: true, targetA: [8.72, 1.24, -2.95], targetB: [8.72, 1.18, -2.95], angA: 350, angB: 404, radA: 4.55, radB: 4.15, hA: 1.52, hB: 1.22, fovA: 46, fovB: 41 },
    {
      t0: 6.15, t1: 7.75,
      dynamic(cam, lt) {
        const e = easeInOutSine(seg(lt, 6.15, 7.75));
        const ang = lerp(332, 22, e) * RAD, rad = lerp(2.4, 2.05, e);
        aim(cam, pv.x + Math.sin(ang) * rad, pv.y + 0.52 + 0.1 * Math.sin(Math.PI * e), pv.z + Math.cos(ang) * rad,
          pv.x, pv.y + 0.1, pv.z + 0.12, lerp(39, 36, e));
      },
    },
    { t0: 7.75, t1: 9.9, posA: [1.6, 6.2, 10.6], posB: [2.8, 9.4, 12.6], lookA: [6.5, 0.7, -2.0], lookB: [6.8, 0.5, -1.7], fovA: 49, fovB: 46 },
  ];

  return {
    id: "b5", start: 20.55, end: 30.45, group: g,
    hideBase: [],
    update(lt) {
      runBg(lt);
      const hb = 0.5 + 0.5 * Math.tanh(12 * Math.sin(2 * Math.PI * 1.38 * lt));
      car.setHazard(hb); hazLight.intensity = 6.5 * hb;

      // step 2: warning triangle pops into place
      const pop = easeOutBack(seg(lt, 1.85, 2.22), 1.5);
      tri.visible = lt > 1.84; tri.scale.setScalar(0.001 + 1.06 * pop);
      tri.rotation.z = 0.035 * Math.sin(lt * 8.2);
      tri.userData.innerMat.emissiveIntensity = 1.05 + 0.45 * Math.sin(lt * 9.5);

      // step 3: reflective vest glows as the camera swings around
      const vest = smooth(seg(lt, 3.9, 4.35)) * (1 - smooth(seg(lt, 6.0, 6.35)));
      const vpulse = 0.5 + 0.5 * Math.sin(lt * 9.0);
      hero.vestMat.emissiveIntensity = 0.35 + 0.7 * vest * vpulse;
      for (const s of hero.stripes) s.material.emissiveIntensity = 0.85 + 0.65 * vest * vpulse;
      hero.armL.rotation.z = -0.1 - 0.35 * vest * (0.5 + 0.5 * Math.sin(lt * 3.2));

      // step 4: raises phone, rings pulse; patrol car parks behind
      const raise = smooth(seg(lt, 6.05, 6.5));
      hero.armR.rotation.x = lerp(0.1, 1.95, raise);
      hero.armR.rotation.z = lerp(0.1, 0.22, raise);
      hero.head.rotation.x = -0.22 * raise;
      hero.group.updateMatrixWorld(true);
      phone.group.getWorldPosition(pv);
      for (let i = 0; i < phone.waves.length; i++) {
        const c = mod(lt * 1.55 + i * 0.5, 1);
        phone.waves[i].scale.setScalar(0.65 + 1.1 * c);
        phone.waves[i].material.opacity = (1 - c) * 0.6 * raise;
        phone.waves[i].visible = raise > 0.05;
      }
      phone.glowM.opacity = 0.65 + 0.3 * Math.sin(lt * 11);

      const pe = easeOutCubic(seg(lt, 6.55, 8.15));
      const pz = lerp(31, 7.0, pe);
      patrol.group.position.set(7.72, 0, pz);
      for (const w of patrol.wheels) w.rotation.x = -(31 - pz) / patrol.wheelR;
      patrol.setBeacon(lt);
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* ============================================================
   BEAT 06 — Jangan lakukan ini saat mengemudi
   (1) kecepatan  (2) ponsel  (3) alkohol & obat
   ============================================================ */
export function makeBeat06() {
  const g = new THREE.Group();

  /* --- speed set --- */
  const sign = addSpeedSign(g, 6.1, -2.1, "speed80", 1.22);
  const speedCar = buildCar({ color: 0xe8523f, roofColor: 0x262c3c });
  speedCar.group.position.set(3.55, 0, 13); g.add(speedCar.group);

  /* --- phone set --- */
  const phoneCar = buildDistractedCar(); phoneCar.group.visible = false; g.add(phoneCar.group);

  /* --- alcohol / drug set --- */
  const drunk = buildCar({ color: 0xf2b93b, roofColor: 0x2b3040 }); drunk.group.visible = false; g.add(drunk.group);
  const dizzy = new THREE.Group(); dizzy.position.set(0, 2.3, 0); drunk.group.add(dizzy);
  const ringMatA = std(0xffd257, { emissive: 0xffa600, emissiveIntensity: 2.6, roughness: 0.3 });
  const ringA = new THREE.Mesh(new THREE.TorusGeometry(0.72, 0.045, 8, 40), ringMatA); ringA.rotation.x = Math.PI / 2; dizzy.add(ringA);
  const ringB = new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.035, 8, 32), std(0x9fe8ff, { emissive: 0x49bfff, emissiveIntensity: 2.2, roughness: 0.3 }));
  ringB.rotation.x = Math.PI / 2; ringB.rotation.z = 0.7; dizzy.add(ringB);
  const stars = [];
  for (let i = 0; i < 4; i++) {
    const s = new THREE.Mesh(new THREE.OctahedronGeometry(0.11, 0), std(i % 2 ? 0xffe27a : 0xfff7dc, { emissive: 0xffc640, emissiveIntensity: 2.0, roughness: 0.3 }));
    s.position.set(Math.cos(i * Math.PI / 2) * 0.95, 0.06 + 0.05 * (i % 2), Math.sin(i * Math.PI / 2) * 0.95);
    dizzy.add(s); stars.push(s);
  }
  addSprite(dizzy, glowMat(0xffcf55, 0.5), 0, 0, 0, 2.6);

  /* --- background loops per shot --- */
  const L = -3.425, M = 0.05, R = 3.55;
  const bgA = [
    { b: buildTruck({ color: 0x2c5eb8, cargoColor: 0xefe8d6 }), laneX: L, speed: 11, phase: 34.5 },
    { b: buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), laneX: M, speed: 15, phase: 19 },
    { b: buildCar({ color: 0x2f9e73, roofColor: 0xece2cf }), laneX: M, speed: 15, phase: 129 },
    { b: buildCar({ color: 0xf0e9dc, roofColor: 0x2e3a58 }), laneX: L, speed: 11, phase: 110 },
    { b: buildTruck({ color: 0xb5542e, cargoColor: 0xefe8d6 }), laneX: M, speed: 15, phase: 195 },
  ];
  const bgB = [
    { b: buildTruck({ color: 0x1fa28c, cargoColor: 0xefe8d6 }), laneX: L, speed: 9, phase: 2 },
    { b: buildCar({ color: 0xffc247, roofColor: 0x2b3040 }), laneX: L, speed: 9, phase: 112 },
  ];
  const bgC = [
    { b: buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), laneX: L, speed: 10, phase: 155 },
    { b: buildCar({ color: 0xece2cf, roofColor: 0x2f9e73 }), laneX: L, speed: 10, phase: 25 },
    { b: buildTruck({ color: 0x7a4bb5, cargoColor: 0xefe8d6 }), laneX: L, speed: 10, phase: 95 },
  ];
  for (const arr of [bgA, bgB, bgC]) for (const v of arr) { v.b.group.position.x = v.laneX; g.add(v.b.group); }
  const runA = makeLoop(bgA, 45, 220), runB = makeLoop(bgB, 45, 220), runC = makeLoop(bgC, 45, 200);

  const shots = [
    {
      t0: 0, t1: 3.9,
      dynamic(cam, lt) {
        const e = easeInOutSine(seg(lt, 0, 3.9));
        const carZ = 13 - 14.5 * lt;
        aim(cam, -1.65, lerp(1.38, 0.95, e) + 0.06 * Math.sin(lt * 5.2), carZ + lerp(9.4, 7.2, e),
          2.85, 0.95, carZ - 3.2, lerp(54, 46, e));
      },
    },
    {
      t0: 3.9, t1: 7.55,
      dynamic(cam, lt) {
        const u = smooth(seg(lt, 3.9, 7.55));
        const carZ = 10 - 4.8 * (lt - 3.9);
        const carX = 3.55 - 1.15 * smooth(seg(lt, 4.4, 6.1)) + 0.85 * smooth(seg(lt, 6.25, 7.45));
        const dx = 0.35 * Math.sin(lt * 2.3) * (1 - u) * 0; // steering yaw handled in update
        aim(cam, carX - lerp(2.75, 1.95, u), lerp(1.78, 1.42, u) + 0.025 * Math.sin(lt * 7.5), carZ - lerp(4.15, 2.8, u),
          carX - 0.32, 1.34, carZ + 0.18, lerp(40, 36, u));
      },
    },
    {
      t0: 7.55, t1: 9.85,
      dynamic(cam, lt) {
        const th = lt - 7.55;
        const e = easeInOutSine(seg(lt, 7.55, 9.85));
        const zc = 8 - 4.6 * th, xc = 1.78 + 1.55 * Math.sin(2.2 * th + 0.3);
        const ang = lerp(-38, 28, e) * RAD, rad = lerp(11.2, 9.4, e), h = lerp(7.6, 5.5, e);
        aim(cam, xc + Math.sin(ang) * rad, h, zc + 0.2 + Math.cos(ang) * rad, xc, 0.55, zc - 0.4, lerp(49, 45, e));
      },
    },
    {
      t0: 9.85, t1: 11.8,
      dynamic(cam, lt) {
        const th = lt - 7.55;
        const e = smooth(seg(lt, 9.85, 11.8));
        const zc = 8 - 4.6 * th, xc = 1.78 + 1.55 * Math.sin(2.2 * th + 0.3);
        aim(cam, 1.85 + 0.3 * Math.sin(lt * 1.7), lerp(1.28, 0.95, e), zc - lerp(8.6, 6.4, e),
          xc * 0.85, 0.92, zc + 0.4, lerp(52, 47, e));
      },
    },
  ];

  return {
    id: "b6", start: 30.45, end: 42.25, group: g,
    hideBase: ["noPark"],
    update(lt) {
      const A = lt < 3.9, B = lt >= 3.9 && lt < 7.55, C = lt >= 7.55;
      sign.visible = lt < 3.95; speedCar.group.visible = A; phoneCar.group.visible = B; drunk.group.visible = C;
      bgA.forEach((v) => (v.b.group.visible = A)); bgB.forEach((v) => (v.b.group.visible = B)); bgC.forEach((v) => (v.b.group.visible = C));
      if (A) { runA(lt); const cz = 13 - 14.5 * lt; speedCar.group.position.set(3.55, 0.01 * Math.sin(lt * 30), cz); for (const w of speedCar.wheels) w.rotation.x = -(13 - cz) / speedCar.wheelR; }
      if (B) {
        runB(lt);
        const z = 10 - 4.8 * (lt - 3.9);
        const x = 3.55 - 1.15 * smooth(seg(lt, 4.4, 6.1)) + 0.85 * smooth(seg(lt, 6.25, 7.45));
        phoneCar.group.position.set(x, 0, z);
        const dx = 0.04 * (-Math.sin((seg(lt, 4.4, 6.1)) * Math.PI) * seg(lt, 4.4, 6.1) + Math.sin((seg(lt, 6.25, 7.45)) * Math.PI) * seg(lt, 6.25, 7.45));
        phoneCar.group.rotation.y = clamp((3.55 - 1.15 * smooth(seg(lt, 4.4, 6.1)) + 0.85 * smooth(seg(lt, 6.25, 7.45)) - x) * 0, -0.2, 0.2) + 0.11 * Math.sin(lt * 2.4) * smooth(seg(lt, 4.15, 4.8)) * (1 - smooth(seg(lt, 6.1, 7.3)));
        phoneCar.group.rotation.z = 0.018 * Math.sin(lt * 3.1);
        for (const w of phoneCar.wheels) w.rotation.x = -(10 - z) / phoneCar.wheelR;
        phoneCar.glowM.opacity = 0.72 + 0.24 * Math.sin(lt * 10.5);
        phoneCar.pLight.intensity = 2.9 + 0.8 * Math.sin(lt * 10.5);
      }
      if (C) {
        runC(lt);
        const th = lt - 7.55;
        const zc = 8 - 4.6 * th;
        const xc = 1.78 + 1.55 * Math.sin(2.2 * th + 0.3);
        const dxdt = 1.55 * 2.2 * Math.cos(2.2 * th + 0.3);
        const yaw = Math.atan2(-dxdt, 4.6);
        drunk.group.position.set(xc, 0, zc);
        drunk.group.rotation.y = yaw;
        drunk.group.rotation.z = 0.075 * Math.sin(2.2 * th + 1.1);
        for (const w of drunk.wheels) w.rotation.x = -(8 - zc) / drunk.wheelR;
        ringA.rotation.z = lt * 2.2; ringB.rotation.z = -lt * 2.8;
        dizzy.rotation.y = lt * 1.3;
        for (let i = 0; i < stars.length; i++) stars[i].rotation.y = lt * 3 + i;
        ringMatA.emissiveIntensity = 2.0 + 0.9 * Math.sin(lt * 8);
      }
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}
