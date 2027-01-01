// Renderer + scene + kamera standar untuk komposisi vertikal 9:16.
import * as THREE from "three";

export function createStage(canvas, { width = 720, height = 1280 } = {}) {
  const W = width, H = height;
  const renderer = new THREE.WebGLRenderer({
    canvas,
    antialias: true,
    alpha: false,
    powerPreference: "high-performance",
    preserveDrawingBuffer: true,
  });
  renderer.setPixelRatio(Math.max(1.5, Math.min(window.devicePixelRatio || 1.5, 2)));
  renderer.setSize(W, H, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.07;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0xf6ede0);
  scene.fog = new THREE.Fog(0xf1e7d8, 12, 26);

  const camera = new THREE.PerspectiveCamera(40, W / H, 0.1, 50);

  return { renderer, scene, camera };
}
