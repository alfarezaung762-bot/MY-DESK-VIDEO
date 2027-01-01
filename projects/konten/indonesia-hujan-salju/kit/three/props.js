// Properti lepas pakai.
import * as THREE from "three";
import { makeShockTex } from "./textures.js";

export function createAlertBadge(scene) {
  // Shock "!" badge tucked clearly beside her head (100% inside frame, clear of headline!)
  const shockSprite = new THREE.Sprite(
    new THREE.SpriteMaterial({ map: makeShockTex(), transparent: true, opacity: 0 })
  );
  shockSprite.position.set(-0.20, 2.02, 0.55);
  shockSprite.scale.set(0.52, 0.52, 1);
  scene.add(shockSprite);
  return shockSprite;
}
