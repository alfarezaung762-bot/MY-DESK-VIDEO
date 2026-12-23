import { THREE, rbox, std, addMesh, addSprite, clamp, lerp, seg, smooth, mod, easeInOutSine, easeOutCubic, easeOutBack, RAD } from "./lib.js";
import { S, buildCar, buildTruck, buildBus, glowMat } from "./vehicles.js";
import { buildPerson } from "./props.js";
import { aim, pickShot } from "./cam.js";

function makeLoop(list, startZ = 46, len = 224) {
  return (lt) => {
    for (const v of list) {
      const d = v.phase + v.speed * lt;
      v.b.group.position.z = startZ - mod(d, len);
      if (v.laneX !== undefined) v.b.group.position.x = v.laneX;
      for (const w of v.b.wheels) w.rotation.x = -d / v.b.wheelR;
    }
  };
}

function shieldOutline(k = 1) {
  const s = new THREE.Shape();
  s.moveTo(0, 1.0 * k);
  s.quadraticCurveTo(0.42 * k, 0.9 * k, 0.8 * k, 0.86 * k);
  s.quadraticCurveTo(0.88 * k, 0.2 * k, 0.62 * k, -0.32 * k);
  s.quadraticCurveTo(0.34 * k, -0.8 * k, 0, -1.04 * k);
  s.quadraticCurveTo(-0.34 * k, -0.8 * k, -0.62 * k, -0.32 * k);
  s.quadraticCurveTo(-0.88 * k, 0.2 * k, -0.8 * k, 0.86 * k);
  s.quadraticCurveTo(-0.42 * k, 0.9 * k, 0, 1.0 * k);
  return s;
}

/* ============================================================
   BEAT 13 — Utamakan keselamatan, agar sampai tujuan dengan aman
   ============================================================ */
export function makeBeat13() {
  const g = new THREE.Group();

  /* ---------- glowing safety shield above the shoulder ---------- */
  const shield = new THREE.Group();
  shield.position.set(6.95, 2.65, -9.8);
  shield.scale.setScalar(1.3);
  g.add(shield);

  const rim = new THREE.Mesh(
    new THREE.ExtrudeGeometry(shieldOutline(1.1), { depth: 0.14, bevelEnabled: true, bevelThickness: 0.05, bevelSize: 0.05, bevelSegments: 2, curveSegments: 28 }),
    std(0xffc94a, { roughness: 0.3, metalness: 0.55, emissive: 0x7a4a00, emissiveIntensity: 0.85 })
  );
  rim.position.z = -0.2; rim.castShadow = true; shield.add(rim);

  const bodyMat = std(0x15b89e, { roughness: 0.26, metalness: 0.38, emissive: 0x064a3f, emissiveIntensity: 0.75, envMapIntensity: 1.15 });
  const body = new THREE.Mesh(
    new THREE.ExtrudeGeometry(shieldOutline(0.95), { depth: 0.18, bevelEnabled: true, bevelThickness: 0.065, bevelSize: 0.06, bevelSegments: 3, curveSegments: 28 }),
    bodyMat
  );
  body.position.z = -0.09; body.castShadow = true; shield.add(body);

  const checkMat = std(0xfff8e6, { roughness: 0.24, metalness: 0.1, emissive: 0xffe2a6, emissiveIntensity: 0.95 });
  const c1 = new THREE.Mesh(rbox(0.46, 0.215, 0.14, 0.09, 2), checkMat);
  c1.position.set(-0.26, -0.08, 0.11); c1.rotation.z = -0.79; shield.add(c1);
  const c2 = new THREE.Mesh(rbox(0.86, 0.215, 0.14, 0.09, 2), checkMat);
  c2.position.set(0.15, 0.07, 0.11); c2.rotation.z = 0.88; shield.add(c2);

  // halo ring behind the shield
  const ring = new THREE.Mesh(new THREE.TorusGeometry(1.46, 0.05, 10, 64), std(0xffd166, { roughness: 0.3, metalness: 0.5, emissive: 0xff9d1a, emissiveIntensity: 1.6 }));
  ring.position.z = -0.34; shield.add(ring);
  for (let i = 0; i < 8; i++) {
    const a = (i / 8) * Math.PI * 2;
    const dot = new THREE.Mesh(new THREE.SphereGeometry(0.06, 10, 8), std(0xfff1c4, { emissive: 0xffc24a, emissiveIntensity: 2.6, roughness: 0.3 }));
    dot.position.set(Math.cos(a) * 1.46, Math.sin(a) * 1.46, -0.3); ring.add(dot);
  }
  const auraMat = glowMat(0x45f0d2, 0.5);
  addSprite(shield, auraMat, 0, 0.05, -0.42, 3.5);
  const goldAura = glowMat(0xffd166, 0.42);
  addSprite(shield, goldAura, 0, 0.1, -0.5, 2.3);

  // expanding pulse rings behind the shield
  const pulses = [];
  for (let i = 0; i < 3; i++) {
    const pm = new THREE.MeshBasicMaterial({ color: 0x6ff5dd, transparent: true, opacity: 0.4, side: THREE.DoubleSide, depthWrite: false, blending: THREE.AdditiveBlending });
    const pr = new THREE.Mesh(new THREE.TorusGeometry(1.25, 0.035, 8, 60), pm);
    pr.position.z = -0.42; shield.add(pr); pulses.push(pr);
  }

  // floating sparkles around the hero zone
  const sparks = [];
  const sparkDefs = [
    [4.95, 4.25, -9.6, 0xffd166, 0.6], [9.0, 4.15, -9.5, 0xffd166, 0.55], [5.05, 1.65, -9.8, 0xff7a68, 0.5],
    [8.95, 1.8, -9.7, 0x5cf5dc, 0.5], [6.1, 4.55, -9.6, 0x5cf5dc, 0.45], [7.9, 4.45, -9.7, 0xff7a68, 0.45],
    [4.55, 3.0, -10.0, 0x5cf5dc, 0.4], [9.45, 2.95, -9.9, 0xffd166, 0.45],
  ];
  for (const [sx, sy, sz, col, sc] of sparkDefs) {
    const sp = addSprite(g, glowMat(col, 0.9), sx, sy, sz, sc);
    sparks.push({ sp, y: sy, ph: sx * 1.7 + sy });
  }

  /* ---------- driver + officer on the shoulder ---------- */
  const driver = buildPerson({ shirt: 0x2f7de0, pants: 0x27314c, skin: 0xf2bd8d, longHair: true, hair: 0x33201a, longSleeve: true, scale: 0.98 });
  driver.group.position.set(5.9, 0.02, -6.5); driver.group.rotation.y = Math.PI + 0.12;
  g.add(driver.group);

  const officer = buildPerson({ shirt: 0x3558b8, pants: 0x1d2b4a, skin: 0xf2bd8d, cap: "officer", capColor: 0x2b56b4, vest: true, longSleeve: true, scale: 1.02 });
  officer.group.position.set(8.02, 0.02, -6.5); officer.group.rotation.y = Math.PI - 0.12;
  addMesh(officer.armL, new THREE.CylinderGeometry(0.045, 0.05, 0.44, 10), std(0xff5a3a, { emissive: 0xff2a10, emissiveIntensity: 2.8, roughness: 0.3 }), 0, -0.86, 0);
  const batonGlow = glowMat(0xff5a3a, 0.8);
  addSprite(officer.armL, batonGlow, 0, -1.08, 0, 1.15);
  g.add(officer.group);

  /* ---------- smooth convoy passing under the shield ---------- */
  const bg = [
    { b: buildTruck({ color: 0x2c5eb8, cargoColor: 0xefe8d6 }), laneX: -3.425, speed: 14, phase: 38 },
    { b: buildCar({ color: 0xf0e9dc, roofColor: 0x2e3a58 }), laneX: -3.425, speed: 14, phase: 7 },
    { b: buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), laneX: 0.05, speed: 18, phase: 46 },
    { b: buildCar({ color: 0xffc247, roofColor: 0x2f9e73 }), laneX: 0.05, speed: 18, phase: 6 },
    { b: buildBus({ color: 0xe9c64a, stripe: 0x1e7c6e }), laneX: 0.05, speed: 18, phase: 199 },
    { b: buildCar({ color: 0x1a9b91, roofColor: 0xf0e9dc }), laneX: 3.55, speed: 16, phase: 27 },
    { b: buildCar({ color: 0xf25b4b, roofColor: 0x262c3c }), laneX: 3.55, speed: 16, phase: 218 },
  ];
  for (const v of bg) { v.b.group.position.x = v.laneX; g.add(v.b.group); }
  const runBg = makeLoop(bg, 46, 224);

  const shots = [
    { t0: 0, t1: 2.45, posA: [7.15, 2.0, 4.3], posB: [7.0, 2.05, 3.1], lookA: [6.95, 2.25, -8.2], lookB: [6.95, 2.3, -8.2], fovA: 46, fovB: 45 },
    { t0: 2.45, t1: 5.04, posA: [6.72, 1.85, 3.25], posB: [6.95, 2.15, 2.45], lookA: [6.9, 2.3, -8.3], lookB: [6.95, 2.42, -8.5], fovA: 45, fovB: 43 },
  ];

  return {
    id: "b13", start: 75.1, end: 80.14, group: g,
    hideBase: ["noPark", "gantry", "lampsRight"],
    update(lt) {
      runBg(lt);

      // shield: pops in, floats, pulses
      const ein = easeOutBack(seg(lt, 0.12, 0.78), 1.7);
      shield.scale.setScalar(1.3 * (0.42 + 0.58 * ein));
      shield.position.y = 2.65 + 0.08 * Math.sin(lt * 1.9) - 0.22 * (1 - smooth(seg(lt, 0.12, 0.7)));
      shield.rotation.z = 0.03 * Math.sin(lt * 1.5) - 0.1 * (1 - smooth(seg(lt, 0.12, 0.7)));
      shield.rotation.y = 0.06 * Math.sin(lt * 1.1);
      ring.rotation.z = lt * 0.35;
      auraMat.opacity = 0.42 + 0.14 * Math.sin(lt * 3.1);
      goldAura.opacity = 0.34 + 0.1 * Math.sin(lt * 2.3 + 1);
      bodyMat.emissiveIntensity = 0.65 + 0.25 * Math.sin(lt * 2.6);
      for (let i = 0; i < pulses.length; i++) {
        const c = mod(lt * 0.42 + i / pulses.length, 1);
        pulses[i].scale.setScalar(0.8 + c * 1.45);
        pulses[i].material.opacity = (1 - c) * 0.5 * smooth(seg(lt, 0.3, 0.9));
      }
      for (const s of sparks) {
        s.sp.position.y = s.y + 0.16 * Math.sin(lt * 2.2 + s.ph);
        s.sp.material.opacity = 0.72 + 0.28 * Math.sin(lt * 4.1 + s.ph * 2.0);
      }

      // driver + officer: friendly waves
      driver.armR.rotation.x = 0.18;
      driver.armR.rotation.z = 1.66 + 0.4 * Math.sin(lt * 4.6);
      driver.armL.rotation.z = -0.18;
      driver.group.position.y = 0.02 + 0.04 * Math.abs(Math.sin(lt * 2.6));
      driver.head.rotation.z = 0.05 * Math.sin(lt * 2.6);
      driver.head.rotation.y = 0.12 * Math.sin(lt * 1.5);

      officer.armR.rotation.x = 0.2;
      officer.armR.rotation.z = 1.56 + 0.4 * Math.sin(lt * 4.3 + 1.2);
      officer.armL.rotation.x = 0.35 + 0.1 * Math.sin(lt * 2.2);
      officer.armL.rotation.z = -0.25;
      officer.group.position.y = 0.02 + 0.04 * Math.abs(Math.sin(lt * 2.6 + 1.0));
      officer.group.rotation.y = Math.PI - 0.12 + 0.08 * Math.sin(lt * 1.4);
      batonGlow.opacity = 0.7 + 0.25 * Math.sin(lt * 8.5);
    },
    camera(lt, cam) { pickShot(shots, lt, cam); },
  };
}
