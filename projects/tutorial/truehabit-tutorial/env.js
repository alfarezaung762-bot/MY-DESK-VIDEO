import { THREE, rbox, std, addMesh, rng } from "./lib.js";

/* Bright sunlit cream-peach productivity studio base matching Play Store slides */
export function buildStudioBase(glowTex) {
  const g = new THREE.Group();
  const parts = {};

  // Warm light oak / cream matte desk
  const deskGroup = new THREE.Group();
  const deskTop = addMesh(deskGroup, rbox(14, 0.36, 9, 0.16, 3), std(0xf2e3ce, { roughness: 0.80, metalness: 0.02 }), 0, -2.80, -0.4, { recv: true, cast: false });
  deskTop.receiveShadow = true;
  // Soft warm trim strip
  addMesh(deskGroup, rbox(14, 0.08, 0.12, 0.03, 2), std(0xe5cda9, { roughness: 0.65, metalness: 0.04 }), 0, -2.63, 4.02, { cast: false });
  // Soft off-white desk mat beneath phone
  addMesh(deskGroup, rbox(6.4, 0.04, 3.8, 0.18, 2), std(0xfffaf2, { roughness: 0.90, metalness: 0.01 }), 0, -2.61, 0.0, { recv: true, cast: false });
  parts.desk = deskGroup;
  g.add(deskGroup);

  // Bright warm sunlit studio wall + concentric amber rings (exact slide motif!)
  const wallGroup = new THREE.Group();
  const wallMat = std(0xfff5e4, { roughness: 0.96, metalness: 0.0 });
  const wall = addMesh(wallGroup, new THREE.PlaneGeometry(38, 30), wallMat, 0, 2.0, -7.8, { cast: false, recv: true });
  wall.receiveShadow = true;

  const halo1 = new THREE.Mesh(
    new THREE.RingGeometry(2.35, 2.95, 72),
    new THREE.MeshBasicMaterial({ color: 0xffb74d, transparent: true, opacity: 0.18, side: THREE.DoubleSide })
  );
  halo1.position.set(0, 0.15, -4.6);
  wallGroup.add(halo1);

  const halo2 = new THREE.Mesh(
    new THREE.RingGeometry(3.45, 3.88, 72),
    new THREE.MeshBasicMaterial({ color: 0xffcc80, transparent: true, opacity: 0.22, side: THREE.DoubleSide })
  );
  halo2.position.set(0, 0.15, -4.7);
  wallGroup.add(halo2);

  const halo3 = new THREE.Mesh(
    new THREE.RingGeometry(4.48, 4.72, 72),
    new THREE.MeshBasicMaterial({ color: 0xffe0b2, transparent: true, opacity: 0.24, side: THREE.DoubleSide })
  );
  halo3.position.set(0, 0.15, -4.8);
  wallGroup.add(halo3);

  parts.wall = wallGroup;
  g.add(wallGroup);

  // Pastel terracotta potted succulent (right back corner)
  const plantGroup = new THREE.Group();
  plantGroup.position.set(2.95, -2.59, -1.6);
  addMesh(plantGroup, new THREE.CylinderGeometry(0.42, 0.30, 0.56, 20), std(0xec9274, { roughness: 0.72 }), 0, 0.28, 0);
  addMesh(plantGroup, new THREE.CylinderGeometry(0.45, 0.42, 0.10, 20), std(0xe07e5f, { roughness: 0.72 }), 0, 0.55, 0);
  const leafMat = std(0x66bb6a, { roughness: 0.58 });
  for (let i = 0; i < 6; i++) {
    const ang = (i / 6) * Math.PI * 2;
    const leaf = addMesh(plantGroup, rbox(0.24, 0.46, 0.12, 0.06, 2), leafMat, Math.cos(ang) * 0.17, 0.78, Math.sin(ang) * 0.17, {
      rx: Math.sin(ang) * 0.45,
      rz: -Math.cos(ang) * 0.45,
    });
    leaf.rotation.y = ang;
  }
  parts.plant = plantGroup;
  g.add(plantGroup);

  // Clean cream-orange coffee mug (left back corner)
  const mugGroup = new THREE.Group();
  mugGroup.position.set(-2.95, -2.59, -1.35);
  addMesh(mugGroup, new THREE.CylinderGeometry(0.32, 0.30, 0.58, 20), std(0xffffff, { roughness: 0.35 }), 0, 0.29, 0);
  const handle = new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.045, 10, 20), std(0xffa726, { roughness: 0.38 }));
  handle.position.set(-0.32, 0.29, 0);
  mugGroup.add(handle);
  addMesh(mugGroup, new THREE.CylinderGeometry(0.27, 0.27, 0.04, 18), std(0x7c4d2b, { roughness: 0.28 }), 0, 0.55, 0, { cast: false });
  parts.mug = mugGroup;
  g.add(mugGroup);

  // Soft sunlit translucent pastel bokeh spheres
  const bokehGroup = new THREE.Group();
  const r = rng(20261222);
  const bokehColors = [0xffcc66, 0xffa726, 0x80cbc4, 0xffab91];
  const bokehList = [];
  for (let i = 0; i < 14; i++) {
    const col = bokehColors[i % bokehColors.length];
    const mat = new THREE.MeshBasicMaterial({
      color: col,
      transparent: true,
      opacity: r.rr(0.10, 0.18),
    });
    const sz = r.rr(0.11, 0.26);
    const m = new THREE.Mesh(new THREE.SphereGeometry(sz, 14, 12), mat);
    const x = r.rr(-4.2, 4.2);
    const y = r.rr(-1.8, 3.4);
    const z = r.rr(-5.8, -2.4);
    m.position.set(x, y, z);
    bokehGroup.add(m);
    bokehList.push({ m, x, y, z, spd: r.rr(0.5, 1.3), ph: r.rr(0, 6.28) });
  }
  const aura = new THREE.Sprite(
    new THREE.SpriteMaterial({
      map: glowTex,
      color: 0xffd596,
      transparent: true,
      opacity: 0.24,
      depthWrite: false,
    })
  );
  aura.position.set(0, 0.15, -2.6);
  aura.scale.set(7.2, 7.2, 1);
  bokehGroup.add(aura);
  parts.bokeh = bokehGroup;
  g.add(bokehGroup);

  function update(t) {
    halo1.rotation.z = t * 0.08;
    halo2.rotation.z = -t * 0.05;
    halo3.rotation.z = t * 0.03;
    for (const b of bokehList) {
      b.m.position.y = b.y + Math.sin(t * b.spd + b.ph) * 0.15;
      b.m.position.x = b.x + Math.cos(t * b.spd * 0.7 + b.ph) * 0.09;
    }
  }

  return { group: g, parts, aura, update };
}
