import { THREE, rbox, std, addMesh, addSprite, clamp, lerp, seg, smooth, mod, easeInOutSine, easeOutCubic, easeOutBack, easeInOutCubic, RAD, canvasTex, makeRectSign, signMat } from "./lib.js";
import { S, buildCar, buildTruck, buildBus, buildPoliceCar, glowMat } from "./vehicles.js";
import { buildCone, buildTriangle, buildPerson, addSpeedSign, buildSign, buildPicnicRug } from "./props.js";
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

/* tiny ballistic helper: throws an item, lets it bounce once and settle */
function ballistic(p0, v, tau, restY, g = 11.0) {
  if (tau <= 0) return { x: p0[0], y: p0[1], z: p0[2], rest: 0 };
  const a = g / 2;
  const t1 = (v[1] + Math.sqrt(v[1] * v[1] + 4 * a * Math.max(0.001, p0[1] - restY))) / (2 * a);
  if (tau < t1) return { x: p0[0] + v[0] * tau, y: p0[1] + v[1] * tau - a * tau * tau, z: p0[2] + v[2] * tau, rest: 0 };
  const x1 = p0[0] + v[0] * t1, z1 = p0[2] + v[2] * t1;
  const vy2 = (v[1] - g * t1) * 0.36;
  const t2 = (2 * vy2) / g;
  const tau2 = tau - t1;
  if (tau2 < t2) return { x: x1 + v[0] * 0.6 * tau2, y: restY + vy2 * tau2 - a * tau2 * tau2, z: z1 + v[2] * 0.6 * tau2, rest: tau2 };
  return { x: x1 + v[0] * 0.6 * t2, y: restY, z: z1 + v[2] * 0.6 * t2, rest: tau2 };
}

/* ============================================================
   BEAT 09 — Jangan buang sampah atau turun-naik penumpang
   Stage 1 (0–3.9): car passes lane 3, litter flies onto the shoulder.
   Stage 2 (3.9–8.19): car stopped on the shoulder, passengers hop out.
   ============================================================ */
export function makeBeat09() {
  const g = new THREE.Group();

  /* ---------- stage 1: littering car ---------- */
  const litter = buildCar({ color: 0x1a9b91, roofColor: 0xf0e9dc });
  g.add(litter.group);
  const carZ = (t) => (t <= 3.9 ? 13 - 5.6 * t : -8.84 - 15 * (t - 3.9));

  function makeTrash(kind) {
    const grp = new THREE.Group();
    if (kind === "paper") {
      const m = new THREE.Mesh(new THREE.IcosahedronGeometry(0.155, 1), std(0xf3efe2, { roughness: 0.85, flatShading: true }));
      m.castShadow = true; grp.add(m);
    } else if (kind === "bottle") {
      const pm = std(0x7fd2e8, { roughness: 0.25, metalness: 0.05, transparent: true, opacity: 0.88 });
      addMesh(grp, new THREE.CylinderGeometry(0.08, 0.09, 0.3, 12), pm, 0, 0, 0);
      addMesh(grp, new THREE.CylinderGeometry(0.04, 0.075, 0.12, 12), pm, 0, 0.21, 0);
      addMesh(grp, new THREE.CylinderGeometry(0.045, 0.045, 0.04, 12), std(0x2d6fd0, { roughness: 0.4 }), 0, 0.29, 0);
      addMesh(grp, new THREE.CylinderGeometry(0.092, 0.092, 0.09, 12), std(0xf4efe2, { roughness: 0.5 }), 0, 0, 0, { cast: false });
    } else if (kind === "bag") {
      addMesh(grp, rbox(0.36, 0.32, 0.14, 0.12, 3), std(0xf25b4b, { roughness: 0.5 }), 0, 0, 0);
      addMesh(grp, rbox(0.36, 0.32, 0.15, 0.12, 3), std(0xf8f2e4, { roughness: 0.5 }), 0.05, 0.03, 0, { sx: 0.45 });
      addMesh(grp, new THREE.ConeGeometry(0.08, 0.14, 8), std(0xf25b4b, { roughness: 0.5 }), 0.15, 0.2, 0);
    } else {
      // crushed can
      addMesh(grp, new THREE.CylinderGeometry(0.07, 0.07, 0.2, 12), std(0xe8553f, { roughness: 0.35, metalness: 0.55 }), 0, 0, 0, { rz: Math.PI / 2 });
      addMesh(grp, new THREE.CylinderGeometry(0.072, 0.072, 0.05, 12), std(0xd7deea, { roughness: 0.25, metalness: 0.8 }), 0.1, 0, 0, { rz: Math.PI / 2, cast: false });
    }
    return grp;
  }
  const throws = [
    { kind: "paper", ti: 1.55, vx: 2.45, vy: 3.15, vz: -4.1, spin: 5.4, restY: 0.16 },
    { kind: "bottle", ti: 2.1, vx: 2.95, vy: 3.5, vz: -4.25, spin: 6.2, restY: 0.09 },
    { kind: "bag", ti: 2.58, vx: 2.3, vy: 3.0, vz: -4.0, spin: 3.0, restY: 0.08 },
    { kind: "can", ti: 3.0, vx: 3.3, vy: 3.35, vz: -4.2, spin: 8.0, restY: 0.08 },
    { kind: "paper", ti: 3.36, vx: 2.9, vy: 3.75, vz: -4.4, spin: 4.2, restY: 0.16 },
    { kind: "bottle", ti: 3.62, vx: 2.55, vy: 3.3, vz: -4.15, spin: 5.6, restY: 0.09 },
  ];
  for (const th of throws) {
    th.mesh = makeTrash(th.kind);
    g.add(th.mesh);
  }

  /* ---------- stage 2: car stopped on the shoulder, passengers out ---------- */
  const stopped = buildCar({ color: 0x8fa3c8, roofColor: 0x24304c, parked: true });
  stopped.group.position.set(7.15, 0, -6.7);
  g.add(stopped.group);
  const hazLight = new THREE.PointLight(0xff9a2e, 0, 9, 2.0);
  hazLight.position.set(7.15, 1.25, -3.7); g.add(hazLight);

  // open curbside doors (hinged at their front edge, swinging toward the shoulder)
  const doorMat = std(0x8fa3c8, { roughness: 0.33, metalness: 0.3, envMapIntensity: 1.05 });
  const doorGlass = std(0x0c1526, { roughness: 0.08, metalness: 0.6 });
  function addOpenDoor(hingeZ, angle) {
    const piv = new THREE.Group(); piv.position.set(0.93, 0.9, hingeZ);
    addMesh(piv, rbox(0.08, 0.86, 1.06, 0.06, 2), doorMat, 0, 0, 0.52);
    addMesh(piv, rbox(0.05, 0.38, 0.78, 0.05, 2), doorGlass, 0.025, 0.22, 0.5, { cast: false });
    addMesh(piv, rbox(0.06, 0.06, 0.2, 0.03, 2), S.chrome, 0.06, 0.02, 0.95, { cast: false });
    piv.rotation.y = angle;
    stopped.group.add(piv);
  }
  addOpenDoor(-0.62, 1.02);
  addOpenDoor(0.66, 0.88);

  // two passengers who hop out (woman with duffel bag + boy waving for a ride)
  const woman = buildPerson({ shirt: 0xf25b4b, pants: 0xefe7d6, skin: 0xf2bd8d, longHair: true, hair: 0x2c1d17, scale: 0.94 });
  woman.group.rotation.y = 2.3;
  const duffel = new THREE.Group();
  addMesh(duffel, rbox(0.46, 0.32, 0.26, 0.11, 2), std(0x27467a, { roughness: 0.6 }), 0, 0, 0);
  addMesh(duffel, new THREE.TorusGeometry(0.13, 0.03, 6, 14, Math.PI), std(0x16243f, { roughness: 0.6 }), 0, 0.16, 0);
  duffel.position.set(0, -0.72, 0.02); woman.armL.add(duffel);
  woman.armL.rotation.z = -0.25; woman.armL.rotation.x = 0.08;
  g.add(woman.group);

  const boy = buildPerson({ shirt: 0xffcf48, pants: 0x2d5f9e, skin: 0xf6c59a, scale: 0.7 });
  boy.group.rotation.y = 2.55;
  const backpack = addMesh(boy.upper, rbox(0.44, 0.5, 0.2, 0.1, 2), std(0x18a58c, { roughness: 0.62 }), 0, 1.18, 0.3);
  g.add(boy.group);

  const suitcase = new THREE.Group();
  addMesh(suitcase, rbox(0.5, 0.72, 0.3, 0.09, 2), std(0x18a58c, { roughness: 0.45 }), 0, 0.4, 0);
  addMesh(suitcase, rbox(0.52, 0.09, 0.32, 0.04, 2), std(0xf2b93b, { roughness: 0.45 }), 0, 0.34, 0, { cast: false });
  addMesh(suitcase, new THREE.CylinderGeometry(0.025, 0.025, 0.5, 8), S.chrome, 0.14, 0.95, 0, { cast: false });
  addMesh(suitcase, new THREE.CylinderGeometry(0.025, 0.025, 0.5, 8), S.chrome, -0.14, 0.95, 0, { cast: false });
  addMesh(suitcase, rbox(0.42, 0.05, 0.06, 0.025, 2), std(0x222836, { roughness: 0.5 }), 0, 1.2, 0, { cast: false });
  suitcase.position.set(8.42, 0.02, -8.35); suitcase.rotation.y = 0.5;
  g.add(suitcase);

  // overflowing bin + spilled litter on the shoulder (foreground for stage 2)
  const bin = new THREE.Group();
  const binM = std(0x2f8f62, { roughness: 0.6, metalness: 0.05 });
  addMesh(bin, new THREE.CylinderGeometry(0.34, 0.29, 0.82, 16, 1, false), binM, 0, 0, 0);
  addMesh(bin, new THREE.CylinderGeometry(0.37, 0.37, 0.08, 16), std(0x256f4d, { roughness: 0.6 }), 0, 0.44, 0);
  bin.position.set(9.95, 0.46, -6.9); bin.rotation.z = 0.1; bin.rotation.y = 0.5;
  g.add(bin);
  const spill = [
    { kind: "paper", x: 9.55, y: 0.16, z: -7.55, ry: 0.4 }, { kind: "can", x: 9.8, y: 0.08, z: -7.9, ry: 1.2 },
    { kind: "paper", x: 9.45, y: 0.16, z: -7.95, ry: 2.1 }, { kind: "bottle", x: 10.1, y: 0.09, z: -8.15, ry: 0.3, rz: 1.45 },
    { kind: "bag", x: 9.7, y: 0.08, z: -8.35, ry: 0.8, rz: 0.06 }, { kind: "can", x: 10.15, y: 0.08, z: -7.45, ry: 0.2 },
  ];
  for (const s of spill) {
    const m = makeTrash(s.kind); m.position.set(s.x, s.y, s.z); m.rotation.set(s.rz ?? 0, s.ry ?? 0, s.rz ? 0 : 0.3);
    g.add(m);
  }

  /* ---------- background traffic ---------- */
  const bg = [
    { b: buildTruck({ color: 0x2c5eb8, cargoColor: 0xefe8d6 }), laneX: -3.425, speed: 13, phase: 60 },
    { b: buildCar({ color: 0xf0e9dc, roofColor: 0x2e3a58 }), laneX: -3.425, speed: 13, phase: 160 },
    { b: buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), laneX: 0.05, speed: 18, phase: 25 },
    { b: buildCar({ color: 0xffc247, roofColor: 0x2f9e73 }), laneX: 0.05, speed: 18, phase: 125 },
  ];
  for (const v of bg) { v.b.group.position.x = v.laneX; g.add(v.b.group); }
  const runBg = makeLoop(bg, 46, 215);
  // two lane-3 cars passing during the passenger scene
  const pass = [
    { b: buildCar({ color: 0xe8523f, roofColor: 0x2a2f42 }), laneX: 3.55, speed: 16, phase: 170 },
    { b: buildCar({ color: 0xece2cf, roofColor: 0x2f6be0 }), laneX: 3.55, speed: 16, phase: 95 },
  ];
  for (const v of pass) { v.b.group.position.x = v.laneX; g.add(v.b.group); }
  const runPass = makeLoop(pass, 46, 215);

  /* ---------- cameras ---------- */
  const shots = [
    {
      t0: 0, t1: 3.9,
      dynamic(cam, lt) {
        const e = easeInOutSine(seg(lt, 0, 3.9));
        const zc = carZ(lt);
        aim(cam, lerp(7.5, 7.9, e), lerp(2.25, 1.82, e), lerp(-8.9, -13.2, e), lerp(3.2, 4.1, e), 0.95, zc - 0.4, lerp(45, 49, e));
      },
    },
    { t0: 3.9, t1: 8.187, orbit: true, targetA: [7.95, 1.08, -6.6], targetB: [8.0, 1.2, -6.45], angA: 122, angB: 168, radA: 8.8, radB: 8.0, hA: 1.8, hB: 1.55, fovA: 56, fovB: 52, bulge: 0.45 },
  ];

  return {
    id: "b9", start: 52.5, end: 60.687, group: g,
    hideBase: ["guardrailR", "lampsRight"],
    update(lt) {
      runBg(lt); runPass(lt);
      for (const v of pass) v.b.group.visible = lt > 4.4;

      /* stage 1 */
      const zc = carZ(lt);
      litter.group.position.set(3.55, 0, zc);
      const dist = lt <= 3.9 ? 5.6 * lt : 5.6 * 3.9 + 15 * (lt - 3.9);
      for (const w of litter.wheels) w.rotation.x = -dist / litter.wheelR;
      if (lt > 4.4) litter.group.visible = false;
      litter.group.rotation.z = 0.012 * Math.sin(lt * 4.1);

      for (const th of throws) {
        const tau = lt - th.ti;
        th.mesh.visible = tau > 0;
        if (tau <= 0) continue;
        const p0 = [4.56, 1.26, carZ(th.ti) + 0.45];
        const st = ballistic(p0, [th.vx, th.vy, th.vz], tau, th.restY);
        th.mesh.position.set(st.x, st.y, st.z);
        th.mesh.rotation.set(tau * th.spin * 0.8, tau * th.spin * 0.55, tau * th.spin);
      }

      /* stage 2 */
      const hb = 0.5 + 0.5 * Math.tanh(12 * Math.sin(2 * Math.PI * 1.35 * lt));
      stopped.group.visible = lt > 3.8;
      stopped.setHazard(hb); hazLight.intensity = lt > 3.8 ? 5.5 * hb : 0;

      // woman hops out of the front door
      const ew = easeOutCubic(seg(lt, 3.95, 4.6));
      woman.group.visible = lt > 3.95;
      woman.group.position.set(lerp(7.45, 8.92, ew), 0.02 + 0.16 * Math.sin(Math.PI * ew), lerp(-6.85, -7.72, ew));
      woman.group.rotation.y = lerp(-1.35, -0.72, ew);
      woman.armR.rotation.z = 0.2 + 0.12 * Math.sin(lt * 3.4);
      woman.armR.rotation.x = 0.1 + 0.25 * Math.max(0, Math.sin(lt * 2.3)); // hailing a ride
      woman.head.rotation.y = 0.28 * Math.sin(lt * 1.9);

      // boy pops out of the rear door and waves
      const eb = easeOutCubic(seg(lt, 4.2, 4.82));
      boy.group.visible = lt > 4.2;
      boy.group.position.set(lerp(7.45, 8.3, eb), 0.02 + 0.2 * Math.sin(Math.PI * eb) + 0.06 * Math.abs(Math.sin(lt * 6.2)), lerp(-5.7, -4.2, eb));
      boy.group.rotation.y = lerp(-1.25, -0.5, eb);
      boy.armR.rotation.z = 2.05 + 0.34 * Math.sin(lt * 6.6);
      boy.armR.rotation.x = 0.15;
      boy.head.rotation.z = 0.07 * Math.sin(lt * 3.3);

      suitcase.visible = lt > 4.38;
      const es = easeOutBack(seg(lt, 4.38, 4.8), 1.6);
      suitcase.scale.setScalar(Math.max(0.001, es));
      suitcase.position.y = 0.02;
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}

/* ============================================================
   BEAT 10 — Gunakan rest area (2.625 s)
   Rest house + fuel canopy + parking plaza on the right of the road.
   ============================================================ */
export function makeBeat10() {
  const g = new THREE.Group();

  /* driveway apron cutting through the guardrail */
  const apronMat = std(0x39435e, { roughness: 0.88, metalness: 0.05 });
  addMesh(g, new THREE.PlaneGeometry(13.5, 8.2), apronMat, 15.6, 0.013, -7.9, { rx: -Math.PI / 2, recv: true, cast: false });
  const apronLine = std(0xf4efe2, { roughness: 0.7, emissive: 0x2a2822, emissiveIntensity: 0.8 });
  for (let z = -10.4; z < -5.2; z += 1.5) addMesh(g, new THREE.PlaneGeometry(0.18, 0.85), apronLine, 10.3, 0.02, z, { rx: -Math.PI / 2, cast: false });
  // plaza
  const plaza = addMesh(g, new THREE.PlaneGeometry(24, 26), std(0x333c56, { roughness: 0.9, metalness: 0.04 }), 21.5, 0.011, -10.5, { rx: -Math.PI / 2, recv: true, cast: false });
  plaza.renderOrder = 0;
  // parking bays
  const bayMat = std(0xe9e4d6, { roughness: 0.7, emissive: 0x28251f, emissiveIntensity: 0.7 });
  for (let i = 0; i < 6; i++) addMesh(g, new THREE.PlaneGeometry(0.15, 4.6), bayMat, 11.4 + i * 1.15, 0.022, -14.2, { rx: -Math.PI / 2, cast: false });

  /* fuel canopy (SPBU) */
  const canopy = new THREE.Group(); canopy.position.set(18.6, 0, -10.9); canopy.rotation.y = 0.18; g.add(canopy);
  const colMat = std(0xf1ecdf, { roughness: 0.5, metalness: 0.1 });
  for (const [cx, cz] of [[-3.1, -2.5], [3.1, -2.5], [-3.1, 2.5], [3.1, 2.5]]) {
    addMesh(canopy, new THREE.CylinderGeometry(0.24, 0.27, 5.0, 12), colMat, cx, 2.5, cz);
    addMesh(canopy, new THREE.CylinderGeometry(0.34, 0.34, 0.5, 12), std(0x17a58c, { roughness: 0.5 }), cx, 0.25, cz);
  }
  addMesh(canopy, rbox(7.9, 0.56, 6.4, 0.16, 2), std(0xf4efe2, { roughness: 0.55, metalness: 0.08 }), 0, 5.12, 0);
  addMesh(canopy, rbox(8.04, 0.34, 6.54, 0.12, 2), std(0x15a389, { roughness: 0.48, metalness: 0.1, emissive: 0x063a30, emissiveIntensity: 0.6 }), 0, 4.86, 0);
  // ceiling lights
  const lightMat = std(0xfff3d6, { emissive: 0xffd98a, emissiveIntensity: 3.4, roughness: 0.3 });
  for (const [lx, lz] of [[-1.8, -1.5], [1.8, -1.5], [-1.8, 1.5], [1.8, 1.5]]) addMesh(canopy, rbox(1.1, 0.07, 0.34, 0.03, 2), lightMat, lx, 4.78, lz, { cast: false });
  const warm = new THREE.PointLight(0xffd596, 20, 15, 2); warm.position.set(0, 4.3, 0.6); canopy.add(warm);
  // roof sign
  const spbuTex = canvasTex(768, 192, (x, w, h) => {
    x.fillStyle = "#0f8a70"; x.beginPath(); x.roundRect(6, 6, w - 12, h - 12, 44); x.fill();
    x.lineWidth = 8; x.strokeStyle = "#f6f2e4"; x.beginPath(); x.roundRect(20, 20, w - 40, h - 40, 34); x.stroke();
    x.fillStyle = "#ffd257"; x.textAlign = "center"; x.textBaseline = "middle";
    x.font = "700 66px Fredoka"; x.fillText("SPBU", w * 0.16, h * 0.53);
    x.fillStyle = "#ffffff"; x.font = "700 94px Fredoka"; x.fillText("REST AREA", w * 0.61, h * 0.52);
  });
  addMesh(canopy, new THREE.PlaneGeometry(5.2, 1.3), signMat(spbuTex, 0.55), 0, 6.05, 0.42, { cast: false });
  addMesh(canopy, rbox(5.4, 1.46, 0.2, 0.08, 2), std(0x1d2a44, { roughness: 0.6, metalness: 0.3 }), 0, 6.05, 0.3, { cast: false });
  for (const sx of [-1.7, 1.7]) addMesh(canopy, new THREE.CylinderGeometry(0.07, 0.07, 0.8, 8), std(0x2c3b5a, { roughness: 0.5, metalness: 0.5 }), sx, 5.55, 0.32, { cast: false });

  // pumps
  function pump(px, pz) {
    const p = new THREE.Group(); p.position.set(px, 0, pz); canopy.add(p);
    addMesh(p, rbox(1.5, 0.2, 0.9, 0.08, 2), std(0x9aa4b8, { roughness: 0.7 }), 0, 0.1, 0);
    addMesh(p, rbox(0.86, 1.5, 0.52, 0.14, 2), std(0xf0ebde, { roughness: 0.45, metalness: 0.1 }), 0, 0.95, 0);
    addMesh(p, rbox(0.88, 0.3, 0.54, 0.06, 2), std(0x15a389, { roughness: 0.45 }), 0, 1.52, 0, { cast: false });
    addMesh(p, new THREE.PlaneGeometry(0.56, 0.36), std(0x103048, { roughness: 0.3, emissive: 0x1a6f8a, emissiveIntensity: 1.4 }), 0, 1.08, 0.27, { cast: false });
    addMesh(p, rbox(0.07, 0.62, 0.07, 0.03, 2), std(0x20242e, { roughness: 0.6 }), 0.48, 0.9, 0.1, { cast: false });
  }
  pump(-1.0, -1.35);
  pump(1.55, -1.35);
  pump(-1.0, 1.55);
  pump(1.55, 1.55);

  /* rest house (pavilion) */
  const house = new THREE.Group(); house.position.set(26.6, 0, -14.0); house.rotation.y = -Math.PI / 2 + 0.42; g.add(house);
  const wallM = std(0xf2e6c9, { roughness: 0.72, metalness: 0.02 });
  addMesh(house, rbox(9.4, 3.8, 5.6, 0.28, 3), wallM, 0, 1.9, 0, { recv: true });
  addMesh(house, rbox(9.6, 0.6, 5.8, 0.12, 2), std(0x1a9a84, { roughness: 0.55, metalness: 0.08 }), 0, 0.32, 0);
  // hip roof
  const roof = new THREE.Mesh(new THREE.ConeGeometry(1, 1, 4), std(0x178e79, { roughness: 0.62, metalness: 0.08, flatShading: true }));
  roof.scale.set(7.6, 2.3, 4.9); roof.rotation.y = Math.PI / 4; roof.position.y = 4.95; roof.castShadow = true; house.add(roof);
  addMesh(house, rbox(10.0, 0.24, 6.2, 0.1, 2), std(0xffd257, { roughness: 0.55, metalness: 0.1, emissive: 0x5a3c00, emissiveIntensity: 0.35 }), 0, 3.88, 0, { cast: false });
  const trimM = std(0xffd257, { roughness: 0.55, metalness: 0.1 });
  addMesh(house, new THREE.CylinderGeometry(0.16, 0.2, 0.9, 8), trimM, 0, 6.35, 0, { cast: false });
  // warm windows + door on the front (+z local)
  const winM = std(0xffe2a0, { emissive: 0xffb84d, emissiveIntensity: 2.1, roughness: 0.28 });
  const frameM = std(0x2a3856, { roughness: 0.55, metalness: 0.25 });
  for (const wx of [-3.1, 3.1]) {
    addMesh(house, new THREE.PlaneGeometry(1.9, 1.5), winM, wx, 2.0, 2.815, { cast: false });
    addMesh(house, rbox(2.1, 0.14, 0.1, 0.04, 2), frameM, wx, 1.2, 2.84, { cast: false });
    addMesh(house, rbox(2.1, 0.14, 0.1, 0.04, 2), frameM, wx, 2.8, 2.84, { cast: false });
    addMesh(house, rbox(0.12, 1.5, 0.1, 0.04, 2), frameM, wx, 2.0, 2.84, { cast: false });
  }
  addMesh(house, new THREE.PlaneGeometry(1.35, 2.25), std(0x176f7c, { roughness: 0.4, metalness: 0.2, emissive: 0x0a3440, emissiveIntensity: 0.5 }), 0.0, 1.3, 2.815, { cast: false });
  addMesh(house, rbox(1.6, 0.16, 0.12, 0.05, 2), frameM, 0.0, 2.5, 2.84, { cast: false });
  // glowing facade sign
  const restTex = canvasTex(900, 170, (x, w, h) => {
    x.fillStyle = "#f25b4b"; x.beginPath(); x.roundRect(6, 6, w - 12, h - 12, 48); x.fill();
    x.lineWidth = 7; x.strokeStyle = "#fff6e4"; x.beginPath(); x.roundRect(20, 20, w - 40, h - 40, 38); x.stroke();
    x.fillStyle = "#fff6e4"; x.textAlign = "center"; x.textBaseline = "middle";
    x.font = "700 98px Fredoka"; x.fillText("REST AREA", w / 2, h / 2 + 6);
  });
  addMesh(house, new THREE.PlaneGeometry(5.4, 1.02), signMat(restTex, 0.6), 0, 3.28, 2.86, { cast: false });
  // little terrace table with two guests resting
  addMesh(house, new THREE.CylinderGeometry(0.62, 0.62, 0.08, 20), std(0xf4ead4, { roughness: 0.5 }), 0, 0.86, 4.05);
  addMesh(house, new THREE.CylinderGeometry(0.09, 0.12, 0.84, 10), std(0x2c3856, { roughness: 0.5, metalness: 0.4 }), 0, 0.42, 4.05);
  const g1 = buildPerson({ shirt: 0x18a58c, pants: 0x2c3a5c, sit: true, scale: 0.86 }); g1.group.position.set(-0.95, 0, 4.05); g1.group.rotation.y = Math.PI / 2 + 0.3; g1.armR.rotation.x = 1.1; house.add(g1.group);
  const g2 = buildPerson({ shirt: 0xffcf48, pants: 0x8a4a34, longHair: true, sit: true, scale: 0.86 }); g2.group.position.set(0.95, 0, 4.05); g2.group.rotation.y = -Math.PI / 2 - 0.3; g2.armR.rotation.x = 1.2; house.add(g2.group);
  for (const sx of [-0.95, 0.95]) {
    addMesh(house, new THREE.CylinderGeometry(0.3, 0.28, 0.46, 12), std(0xd98a3c, { roughness: 0.6 }), sx, 0.23, 4.05);
    addMesh(house, new THREE.CylinderGeometry(0.06, 0.06, 0.22, 8), std(0xf6f1e4, { roughness: 0.4 }), sx * 0.55, 0.98, 3.9);
  }

  /* parked car under the canopy + arriving amber car */
  const parked = buildCar({ color: 0xefe7d6, roofColor: 0xe25345, parked: true });
  parked.group.position.set(19.9, 0, -10.4); parked.group.rotation.y = 0.18 + Math.PI; g.add(parked.group);

  const arr = buildCar({ color: 0xf2b93b, roofColor: 0x2b3040 });
  g.add(arr.group);
  const P = [[3.55, 2.4], [3.62, -1.2], [4.9, -4.1], [7.6, -5.9], [10.9, -6.9], [13.6, -7.9], [15.3, -9.5], [15.1, -11.2]];
  function pAt(u) {
    const n = P.length - 1, f = clamp(u) * n, i = Math.min(n - 1, Math.floor(f)), t = f - i;
    const a = P[Math.max(0, i - 1)], b = P[i], c = P[i + 1], d = P[Math.min(n, i + 2)];
    const cr = (p0, p1, p2, p3) => 0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t * t * t);
    return [cr(a[0], b[0], c[0], d[0]), cr(a[1], b[1], c[1], d[1])];
  }
  let totalLen = 0, prev = pAt(0);
  for (let i = 1; i <= 60; i++) { const q = pAt(i / 60); totalLen += Math.hypot(q[0] - prev[0], q[1] - prev[1]); prev = q; }

  /* trees + lamps + parking sign */
  function tree(x, z, s, dark = false) {
    const t = new THREE.Group();
    addMesh(t, new THREE.CylinderGeometry(0.14, 0.22, 1.6, 6), std(0x4a3a34, { roughness: 0.95 }), 0, 0.8, 0, { cast: false });
    const lm = [0x1f5748, 0x276550, 0x2e7058][Math.floor(Math.abs(x * 7 + z * 3)) % 3];
    const m = std(dark ? 0x1c4a40 : lm, { roughness: 0.95, flatShading: true });
    const b1 = addMesh(t, new THREE.IcosahedronGeometry(1.25, 0), m, 0, 2.2, 0); b1.scale.setScalar(1.0);
    const b2 = addMesh(t, new THREE.IcosahedronGeometry(0.9, 0), m, 0.45, 1.75, 0.2);
    const b3 = addMesh(t, new THREE.IcosahedronGeometry(0.82, 0), m, -0.42, 1.85, -0.18);
    t.position.set(x, 0, z); t.scale.setScalar(s); g.add(t);
  }
  tree(11.6, -1.9, 1.35); tree(15.6, 0.8, 1.1); tree(27.4, -3.0, 1.45); tree(31.2, -8.2, 1.55);
  tree(28.8, -18.4, 1.5); tree(13.2, -16.8, 1.25); tree(21.6, -21.5, 1.6); tree(33.0, -13.0, 1.35, true); tree(10.8, -19.4, 1.15, true);
  function lamp(x, z) {
    addMesh(g, new THREE.CylinderGeometry(0.07, 0.1, 3.6, 8), std(0x35405a, { roughness: 0.5, metalness: 0.5 }), x, 1.8, z, { cast: false });
    addMesh(g, new THREE.SphereGeometry(0.22, 12, 10), std(0xfff0c8, { emissive: 0xffd27a, emissiveIntensity: 3.6, roughness: 0.3 }), x, 3.72, z, { cast: false });
    addSprite(g, glowMat(0xffd27a, 0.75), x, 3.72, z, 1.9);
  }
  lamp(12.0, -3.9); lamp(17.8, -5.0); lamp(23.2, -6.4); lamp(27.6, -8.8);
  // blue P sign
  const pSign = buildSign({ tex: makeRectSign(["P"], { w: 256, h: 256, bg: "#1c5fc4", border: "#f4f8f0" }), shape: "rect", w: 1.1, h: 1.1, poleH: 2.5 });
  pSign.position.set(12.6, 0, -10.2); pSign.rotation.y = 0.2; g.add(pSign);

  const shots = [
    { t0: 0, t1: 2.625, posA: [0.6, 3.15, 5.9], posB: [3.6, 4.3, 2.5], lookA: [13.4, 2.55, -10.2], lookB: [16.4, 2.15, -10.8], fovA: 48, fovB: 45 },
  ];

  return {
    id: "b10", start: 60.687, end: 63.312, group: g,
    hideBase: ["noPark", "treesRight", "rightBuildings", "billboard", "guardrailR", "curbR", "lampsRight"],
    update(lt) {
      // arriving car turns into the rest area
      const u = smooth(seg(lt, -0.495, 1.775));
      arr.group.visible = true;
      const q = pAt(u), q2 = pAt(Math.min(1, u + 0.015)), q0 = pAt(Math.max(0, u - 0.015));
      const dx = q2[0] - q0[0], dz = q2[1] - q0[1];
      arr.group.position.set(q[0], 0, q[1]);
      arr.group.rotation.y = Math.atan2(-dx, -dz);
      arr.group.rotation.z = 0.02 * Math.sin(Math.PI * u) * (u < 0.6 ? 1 : -1);
      const dist = totalLen * u;
      for (const w of arr.wheels) w.rotation.x = -dist / arr.wheelR;
      arr.setBrake(u > 0.55 ? 0.35 + 0.3 * Math.sin(lt * 9) ** 2 : 0.2);
      // gentle foliage sway on the two nearest trees is skipped (static environment)
      warm.intensity = 18 + 2.5 * Math.sin(lt * 5.2);
      g1.armR.rotation.x = 1.1 + 0.12 * Math.sin(lt * 3.1);
      g2.armR.rotation.x = 1.2 + 0.12 * Math.sin(lt * 3.1 + 1.2);
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}
