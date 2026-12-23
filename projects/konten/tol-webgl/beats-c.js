import { THREE, rbox, std, addMesh, addSprite, clamp, lerp, seg, smooth, mod, easeInOutSine, easeInOutCubic, easeOutCubic, canvasTex, RAD } from "./lib.js";
import { S, buildCar, buildTruck, buildBus, glowMat } from "./vehicles.js";
import { buildCone, buildStripedBarrier } from "./props.js";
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

/* glowing road-direction arrow decal: dir +1 points toward +z, -1 toward -z */
function arrowTexture(color, dir = 1) {
  return canvasTex(256, 512, (x, w, h) => {
    x.clearRect(0, 0, w, h);
    const tipY = dir > 0 ? 486 : 26, baseY = dir > 0 ? 322 : 190, tailY = dir > 0 ? 26 : 486;
    x.fillStyle = color;
    x.beginPath();
    x.moveTo(128, tipY); x.lineTo(238, baseY); x.lineTo(172, baseY); x.lineTo(172, tailY);
    x.lineTo(84, tailY); x.lineTo(84, baseY); x.lineTo(18, baseY); x.closePath(); x.fill();
    x.strokeStyle = "rgba(255,255,255,0.55)"; x.lineWidth = 7; x.stroke();
  });
}
function arrowDecal(x, z, color = "#ffc24a", dir = 1, len = 2.8, w = 1.3) {
  const geo = new THREE.PlaneGeometry(w, len); geo.rotateX(-Math.PI / 2);
  const mat = new THREE.MeshBasicMaterial({ map: arrowTexture(color, dir), transparent: true, opacity: 0.92, depthWrite: false, toneMapped: false });
  const m = new THREE.Mesh(geo, mat); m.position.set(x, 0.045, z); m.renderOrder = 2;
  return m;
}

/* ============================================================
   BEAT 07 — Dilarang mundur, putar balik, atau melawan arus
   ============================================================ */
export function makeBeat07() {
  const g = new THREE.Group();

  /* --- shot 1: reversing in the right lane --- */
  const s1 = new THREE.Group(); g.add(s1);
  const rev = buildCar({ color: 0xf0e9dc, roofColor: 0x2e3a58 });
  s1.add(rev.group);
  const revMat = std(0xfffaf0, { emissive: 0xfff2cf, emissiveIntensity: 4.6, roughness: 0.25 });
  const revGlow = glowMat(0xfff0c8, 0.95);
  for (const sx of [-1, 1]) {
    addMesh(rev.group, rbox(0.4, 0.17, 0.09, 0.05, 2), revMat, sx * 0.44, 0.78, 2.08, { cast: false });
    addSprite(rev.group, revGlow, sx * 0.44, 0.78, 2.24, 1.75);
  }
  for (const z of [-4.6, -1.6, 1.4, 4.4, 7.4]) s1.add(arrowDecal(3.55, z, "#ffd257", 1));

  /* --- shot 2: U-turn across the carriageway --- */
  const s2 = new THREE.Group(); g.add(s2);
  const turn = buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 });
  s2.add(turn.group);
  const ucx = 0.05, ucz = -8.0, uR = 3.3, uArrowR = 1.72;
  const pts = [];
  for (let i = 0; i <= 36; i++) {
    const a = 0.1 - (Math.PI - 0.08) * (i / 36);
    pts.push(new THREE.Vector3(ucx + Math.cos(a) * uArrowR, 0.055, ucz + Math.sin(a) * uArrowR));
  }
  const arrowMat = new THREE.MeshBasicMaterial({ color: 0xffc24a, transparent: true, opacity: 0.95, toneMapped: false, depthWrite: false });
  const uTube = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 44, 0.13, 8, false), arrowMat);
  uTube.renderOrder = 2; s2.add(uTube);
  const tip = new THREE.Mesh(new THREE.ConeGeometry(0.42, 0.85, 4), arrowMat);
  tip.rotation.x = Math.PI / 2; tip.rotation.y = Math.PI / 4; tip.position.set(ucx - uArrowR, 0.065, ucz + 0.42); tip.scale.z = 0.22; s2.add(tip);
  // dashed "no" bar across the arrow exit
  for (const dx of [-0.35, 0.35]) {
    const bar = arrowDecal(0.05 + dx, -8.9, "#ff5a3c", 1, 1.5, 0.26);
    bar.rotation.y = Math.PI / 2; bar.material.opacity = 0.85; s2.add(bar);
  }

  /* --- shot 3: wrong-way driver against traffic --- */
  const s3 = new THREE.Group(); g.add(s3);
  const wrong = buildCar({ color: 0xe8523f, roofColor: 0x262c3c });
  s3.add(wrong.group);
  for (const z of [-15.5, -12.2, -8.9, -5.6, -2.3]) s3.add(arrowDecal(-3.425, z, "#ff6b4a", 1));
  addSprite(wrong.group, glowMat(0xffe0a8, 0.5), 0, 0.9, 4.4, 6.2);

  /* background streams (hidden during the U-turn) */
  const bg1 = [
    { b: buildTruck({ color: 0x1fa28c, cargoColor: 0xefe8d6 }), laneX: -3.425, speed: 13, phase: 34 },
    { b: buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), laneX: -3.425, speed: 13, phase: 132 },
    { b: buildCar({ color: 0xffc247, roofColor: 0x2b3040 }), laneX: 0.05, speed: 18, phase: 20 },
    { b: buildCar({ color: 0x2f9e73, roofColor: 0xece2cf }), laneX: 0.05, speed: 18, phase: 112 },
  ];
  const bg3 = [
    { b: buildCar({ color: 0xf0e9dc, roofColor: 0x2e3a58 }), laneX: 0.05, speed: 17, phase: 164 },
    { b: buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), laneX: 0.05, speed: 17, phase: 62 },
    { b: buildCar({ color: 0xffc247, roofColor: 0x2b3040 }), laneX: 3.55, speed: 19, phase: 140 },
    { b: buildBus({ color: 0xe9c64a, stripe: 0x1e7c6e }), laneX: 3.55, speed: 19, phase: 40 },
  ];
  for (const arr of [bg1, bg3]) for (const v of arr) { v.b.group.position.x = v.laneX; g.add(v.b.group); }
  const run1 = makeLoop(bg1, 42, 200), run3 = makeLoop(bg3, 42, 200);

  const shots = [
    {
      t0: 0, t1: 1.85,
      dynamic(cam, lt) {
        const e = easeInOutSine(seg(lt, 0, 1.85));
        const zc = -6.2 + 3.6 * lt;
        aim(cam, lerp(6.5, 5.85, e), lerp(1.25, 1.05, e), zc + lerp(5.5, 5.1, e),
          lerp(3.95, 3.6, e), 0.86, zc + 0.5, lerp(45, 42, e));
      },
    },
    { t0: 1.85, t1: 3.85, orbit: true, targetA: [0.05, 0.6, -8.5], targetB: [0.05, 0.55, -8.4], angA: 18, angB: -32, radA: 9.4, radB: 8.6, hA: 6.4, hB: 5.0, fovA: 48, fovB: 45 },
    {
      t0: 3.85, t1: 6.125,
      dynamic(cam, lt) {
        const e = easeInOutSine(seg(lt, 3.85, 6.125));
        const zc = -9 + 5.2 * (lt - 3.85);
        aim(cam, 1.78 + 0.18 * Math.sin(lt * 2.1), lerp(1.2, 1.02, e), zc + 6.7 - 0.8 * e,
          -2.9, 0.92, zc + 0.5, lerp(52, 47, e));
      },
    },
  ];

  return {
    id: "b7", start: 42.25, end: 48.375, group: g,
    hideBase: [],
    update(lt) {
      const A = lt < 1.85, B = lt >= 1.85 && lt < 3.85, C = lt >= 3.85;
      s1.visible = A; s2.visible = B; s3.visible = C;
      bg1.forEach((v) => (v.b.group.visible = A)); bg3.forEach((v) => (v.b.group.visible = C));
      if (A) {
        run1(lt);
        const zc = -6.2 + 3.6 * lt;
        rev.group.position.set(3.55, 0, zc);
        for (const w of rev.wheels) w.rotation.x = (6.2 + zc) / rev.wheelR;
        rev.setHazard(0.25 + 0.75 * (0.5 + 0.5 * Math.tanh(10 * Math.sin(2 * Math.PI * 1.5 * lt))));
        rev.setBrake(0.45);
      } else if (B) {
        const e = easeInOutSine(seg(lt, 1.95, 4.05));
        const a = -Math.PI * e;
        turn.group.position.set(ucx + uR * Math.cos(a), 0, ucz + uR * Math.sin(a));
        turn.group.rotation.y = -a;
        for (const w of turn.wheels) w.rotation.x = -(uR * Math.abs(a)) / turn.wheelR;
        turn.setBrake(0.4 * smooth(seg(lt, 2.0, 2.4)) * (1 - smooth(seg(lt, 3.5, 3.9))));
        arrowMat.opacity = 0.78 + 0.2 * Math.sin(lt * 9);
      } else if (C) {
        run3(lt);
        const zc = -9 + 5.2 * (lt - 3.85);
        wrong.group.position.set(-3.425, 0.012 * Math.sin(lt * 24), zc);
        wrong.group.rotation.y = Math.PI;
        for (const w of wrong.wheels) w.rotation.x = (zc + 9) / wrong.wheelR;
        wrong.setHazard(0);
      }
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* ============================================================
   BEAT 08 — Jangan menyalip lewat bahu jalan
   ============================================================ */
export function makeBeat08() {
  const g = new THREE.Group();
  const amber = buildCar({ color: 0xf2b93b, roofColor: 0x2b3040 }); g.add(amber.group);
  const teal = buildCar({ color: 0x1a9b91, roofColor: 0xf0e9dc }); g.add(teal.group);

  // roadworks barrier blocking the shoulder, with cones around it
  const barrier = buildStripedBarrier(3.4); barrier.position.set(7.08, 0, -20.8); g.add(barrier);
  const barrier2 = buildStripedBarrier(2.0); barrier2.position.set(7.2, 0, -23.0); g.add(barrier2);
  g.add(buildCone(5.72, -18.75, 1.15), buildCone(8.82, -18.75, 1.15), buildCone(5.75, -17.0, 1.05));

  const bg = [
    { b: buildTruck({ color: 0x2c5eb8, cargoColor: 0xefe8d6 }), laneX: -3.425, speed: 12, phase: 80 },
    { b: buildCar({ color: 0xf0e9dc, roofColor: 0x2e3a58 }), laneX: -3.425, speed: 12, phase: 170 },
    { b: buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), laneX: 0.05, speed: 17, phase: 30 },
    { b: buildCar({ color: 0xe8523f, roofColor: 0x2a2f42 }), laneX: 0.05, speed: 17, phase: 130 },
  ];
  for (const v of bg) { v.b.group.position.x = v.laneX; g.add(v.b.group); }
  const runBg = makeLoop(bg, 42, 205);

  const zA = (t) => 2.5 - 4.0 * t;
  const zT = (t) => 8.5 - 5.0 * t - 1.1 * Math.pow(Math.max(0, t - 0.9), 2);
  const xT = (t) => 3.55 + 3.15 * smooth(seg(t, 0.5, 1.15)) - 2.85 * smooth(seg(t, 2.95, 3.55));
  const yawT = (t) => Math.atan2(-(xT(t + 0.02) - xT(t - 0.02)), -(zT(t + 0.02) - zT(t - 0.02)));

  const shots = [
    {
      t0: 0, t1: 2.2,
      dynamic(cam, lt) {
        const e = easeInOutSine(seg(lt, 0, 2.2));
        const xa = 3.55, xt = xT(lt), za = zA(lt), zt = zT(lt);
        const tx = (xa + xt) / 2, tz = (za + zt) / 2 - 0.8;
        aim(cam, tx + lerp(2.2, 3.8, e), lerp(6.2, 5.4, e), tz + lerp(8.8, 7.4, e),
          tx - 0.2, 0.55, tz - 0.6, lerp(47, 45, e));
      },
    },
    {
      t0: 2.2, t1: 4.125,
      dynamic(cam, lt) {
        const e = easeInOutSine(seg(lt, 2.2, 4.125));
        const xt = xT(lt), zt = zT(lt);
        aim(cam, xt - lerp(6.6, 4.6, e), lerp(4.9, 6.4, e), zt + lerp(9.4, 6.9, e),
          xt - lerp(1.3, 0.9, e), 0.55, zt - 2.4, lerp(47, 43, e));
      },
    },
  ];

  return {
    id: "b8", start: 48.375, end: 52.5, group: g,
    hideBase: [],
    update(lt) {
      runBg(lt);
      const za = zA(lt), zt = zT(lt), xt = xT(lt);
      amber.group.position.set(3.55, 0, za);
      teal.group.position.set(xt, 0, zt);
      teal.group.rotation.y = yawT(lt);
      teal.group.rotation.z = -0.035 * Math.sin(seg(lt, 0.5, 1.15) * Math.PI) + 0.03 * Math.sin(seg(lt, 2.95, 3.55) * Math.PI);
      for (const w of amber.wheels) w.rotation.x = -(2.5 - za) / amber.wheelR;
      for (const w of teal.wheels) w.rotation.x = -(8.5 - zt) / teal.wheelR;
      const brA = smooth(seg(lt, 3.3, 3.65));
      amber.setBrake(brA);
      const brT = 0.25 * smooth(seg(lt, 2.85, 3.05)) * (1 - smooth(seg(lt, 3.45, 3.75)));
      teal.setBrake(brT);
      const bk = 0.5 + 0.5 * Math.tanh(12 * Math.sin(lt * 9));
      barrier.userData.beacon.emissiveIntensity = 1.2 + 3.4 * bk;
      barrier2.userData.beacon.emissiveIntensity = 1.2 + 3.4 * (1 - bk);
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}
