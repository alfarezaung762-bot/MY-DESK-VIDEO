// Kamar tidur: cahaya, dinding, kasur, bantal, jendela, jam dinding, selimut.
import * as THREE from "three";
import { RoundedBoxGeometry } from "../../vendor/RoundedBoxGeometry.js";
import { lerp, std, V } from "./util.js";
import { createSdfMesh, box, cone } from "./sdf.js";
import { makeClockFaceTex, makeSkyCanvas, makeFabricTex } from "./textures.js";

export function createBedroom(scene) {
  // Bright, soft, natural bedroom daylight (always bright & pleasant, gently warms toward dusk)
  const hemi = new THREE.HemisphereLight(0xfffcf4, 0xdcc7ab, 1.48);
  scene.add(hemi);

  const sunKey = new THREE.DirectionalLight(0xfff4de, 1.62);
  sunKey.position.set(-4.2, 5.4, 4.0);
  sunKey.castShadow = true;
  sunKey.shadow.mapSize.set(1024, 1024);
  sunKey.shadow.bias = -0.0006;
  scene.add(sunKey);

  const fillFront = new THREE.DirectionalLight(0xffeeda, 0.72);
  fillFront.position.set(3.4, 3.0, 5.0);
  scene.add(fillFront);

  // Warm cream plaster bedroom wall
  const wallMat = std(0xf4eadb, { roughness: 0.94 });
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(20, 14), wallMat);
  wall.position.set(0, 3.0, -2.55);
  wall.receiveShadow = true;
  scene.add(wall);

  // Left upholstered headboard behind pillows
  const headboardMat = std(0xd8cbb9, { roughness: 0.90 });
  const headboard = new THREE.Mesh(new RoundedBoxGeometry(0.38, 2.2, 5.8, 3, 0.14), headboardMat);
  headboard.position.set(-2.35, 1.18, -0.2);
  headboard.receiveShadow = true;
  scene.add(headboard);

  // Bed mattress (warm linen grey-cream)
  const mattressMat = std(0xded7cd, { roughness: 0.92, map: makeFabricTex("#ded7cd", "rgba(255,255,255,0.18)") });
  const mattress = new THREE.Mesh(new RoundedBoxGeometry(7.8, 0.85, 6.4, 4, 0.28), mattressMat);
  mattress.position.set(0.8, 0.02, -0.15);
  mattress.receiveShadow = true;
  scene.add(mattress);

  // Two fluffy white pillows stacked cleanly BEHIND character's head & shoulders!
  const whitePillowMat = std(0xfcf8f2, { roughness: 0.94 });
  const pBack = new THREE.Mesh(new RoundedBoxGeometry(1.55, 1.25, 2.05, 5, 0.42), whitePillowMat);
  pBack.position.set(-1.38, 1.00, -1.05);
  pBack.rotation.z = -0.32;
  pBack.rotation.y = 0.22;
  pBack.castShadow = true;
  pBack.receiveShadow = true;
  scene.add(pBack);

  const pFront = new THREE.Mesh(new RoundedBoxGeometry(1.26, 1.02, 1.55, 5, 0.36), whitePillowMat);
  pFront.position.set(-1.10, 0.86, -0.32);
  pFront.rotation.z = -0.42;
  pFront.rotation.y = 0.16;
  pFront.castShadow = true;
  pFront.receiveShadow = true;
  scene.add(pFront);

  // Bantal kecil di pinggang supaya punggung jelas bertumpu (tidak ada celah di bawahnya)
  const pLumbar = new THREE.Mesh(new RoundedBoxGeometry(0.62, 0.66, 1.05, 5, 0.27), whitePillowMat);
  pLumbar.position.set(-0.6, 0.66, -0.12);
  pLumbar.rotation.z = -0.45;
  pLumbar.castShadow = true;
  pLumbar.receiveShadow = true;
  scene.add(pLumbar);

  // Warm caramel accent cushion behind the phone (exact reference composition!)
  const caramelMat = std(0xcd9665, { roughness: 0.88 });
  const pCaramel = new THREE.Mesh(new RoundedBoxGeometry(1.42, 0.82, 1.26, 5, 0.34), caramelMat);
  pCaramel.position.set(1.22, 0.72, -1.02);
  pCaramel.rotation.set(0.16, -0.32, 0.12);
  pCaramel.castShadow = true;
  pCaramel.receiveShadow = true;
  scene.add(pCaramel);

  // Back wall Window (left, seated cleanly BELOW top headline area!)
  const sky = makeSkyCanvas();
  const winGroup = new THREE.Group();
  winGroup.position.set(-1.02, 2.52, -2.48);
  const winSky = new THREE.Mesh(
    new THREE.PlaneGeometry(1.88, 1.62),
    new THREE.MeshBasicMaterial({ map: sky.tex, toneMapped: false })
  );
  const wFrameMat = std(0xfcf7ef, { roughness: 0.55 });
  const tBar = new THREE.Mesh(new RoundedBoxGeometry(2.08, 0.11, 0.12, 2, 0.03), wFrameMat);
  tBar.position.set(0, 0.85, 0.05);
  const bBar = tBar.clone(); bBar.position.y = -0.85;
  const lBar = new THREE.Mesh(new RoundedBoxGeometry(0.11, 1.82, 0.12, 2, 0.03), wFrameMat);
  lBar.position.set(-0.98, 0, 0.05);
  const rBar = lBar.clone(); rBar.position.x = 0.98;
  const mV = new THREE.Mesh(new THREE.BoxGeometry(0.06, 1.62, 0.07), wFrameMat);
  mV.position.z = 0.04;
  winGroup.add(winSky, tBar, bBar, lBar, rBar, mV);
  scene.add(winGroup);

  // Back wall Clock (right, seated cleanly BELOW top headline area & 100% inside frame!)
  const clockGroup = new THREE.Group();
  clockGroup.position.set(1.06, 2.50, -2.42);
  const clockRim = new THREE.Mesh(
    new THREE.TorusGeometry(0.58, 0.072, 16, 48),
    std(0xffa726, { roughness: 0.30, metalness: 0.30, emissive: 0xd96b00, emissiveIntensity: 0.10 })
  );
  const clockFace = new THREE.Mesh(
    new THREE.CircleGeometry(0.56, 48),
    new THREE.MeshBasicMaterial({ map: makeClockFaceTex(), toneMapped: false })
  );
  clockFace.position.z = 0.02;

  const hourPivot = new THREE.Group();
  hourPivot.position.z = 0.052;
  const hourHand = new THREE.Mesh(new RoundedBoxGeometry(0.058, 0.28, 0.03, 2, 0.01), std(0x2b2824, { roughness: 0.3 }));
  hourHand.position.y = 0.12;
  hourPivot.add(hourHand);

  const minPivot = new THREE.Group();
  minPivot.position.z = 0.070;
  const minHand = new THREE.Mesh(new RoundedBoxGeometry(0.040, 0.41, 0.03, 2, 0.01), std(0xef5350, { roughness: 0.3 }));
  minHand.position.y = 0.18;
  minPivot.add(minHand);

  const cCap = new THREE.Mesh(new THREE.CylinderGeometry(0.054, 0.054, 0.045, 16), std(0xffa726, { roughness: 0.25, metalness: 0.5 }));
  cCap.rotation.x = Math.PI / 2;
  cCap.position.z = 0.085;
  clockGroup.add(clockRim, clockFace, hourPivot, minPivot, cCap);
  scene.add(clockGroup);

  // Subtle warm bedside lamp glow brightening right wall gently as time passes
  const warmLamp = new THREE.PointLight(0xffcb80, 0.42, 7.0, 1.4);
  warmLamp.position.set(1.85, 2.0, -0.4);
  scene.add(warmLamp);

  /**
   * timeP 0..1: siang cerah -> senja, sekaligus memutar jam dinding.
   * startHour = angka jarum pendek saat timeP 0; hours = lama waktu yang berlalu saat timeP 1.
   */
  function setTime(timeP, renderer, { startHour = 3, hours = 2 } = {}) {
    sky.update(timeP);
    scene.background.setHex(0xf6ede0).lerp(new THREE.Color(0xe6e1ea), timeP);
    wallMat.color.setHex(0xf4eadb).lerp(new THREE.Color(0xe2dde8), timeP);
    sunKey.intensity = lerp(1.68, 0.92, timeP);
    sunKey.color.setHex(0xfff4de).lerp(new THREE.Color(0xffd2a8), timeP);
    hemi.intensity = lerp(1.48, 1.18, timeP);
    warmLamp.intensity = lerp(0.38, 1.35, timeP);
    renderer.toneMappingExposure = lerp(1.07, 1.04, timeP);

    minPivot.rotation.z = -timeP * Math.PI * (2 * hours);
    hourPivot.rotation.z = -((startHour / 12) * Math.PI * 2) - timeP * ((hours / 12) * Math.PI * 2);
  }

  return { setTime };
}

/** Selimut di pangkuan; panggil setelah karakter dibuat. */
export function addBlanket(scene) {
  const blanketMat = std(0xc9c6c0, { roughness: 0.94, map: makeFabricTex("#c9c6c0", "rgba(0,0,0,0.06)") });

  // Selimut satu kulit yang membungkus pinggul dan kaki; lutut sisi jauh ditekuk supaya terbaca "duduk di kasur"
  // tanpa menutupi tangan yang memegang HP.
  blanketMat.map.repeat.set(1, 1);
  const blanket = createSdfMesh(blanketMat, { min: [-0.45, 0.0, -0.85], max: [2.75, 1.45, 1.95], cell: 0.028, uvScale: 2.4 });
  blanket.build([
    box(V(1.22, 0.3, 0.6), V(1.34, 0.27, 1.18), 0.22),
    cone(V(0.1, 0.42, 0.42), V(1.15, 0.52, 0.55), 0.23, 0.18, 0.2),
    cone(V(1.15, 0.52, 0.55), V(2.0, 0.42, 0.6), 0.18, 0.14, 0.2),
    cone(V(0.25, 0.42, -0.1), V(1.34, 0.8, -0.28), 0.23, 0.15, 0.24),
    cone(V(1.34, 0.8, -0.28), V(2.0, 0.42, -0.2), 0.15, 0.14, 0.22),
    cone(V(1.34, 0.32, -0.28), V(1.34, 0.74, -0.28), 0.34, 0.15, 0.2), // isi bawah lutut supaya tidak berongga
  ]);
  scene.add(blanket.mesh);

}
