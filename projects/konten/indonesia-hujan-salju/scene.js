// Cerita video ini: koreografi, ekspresi, dan kamera. Alat (kamar, karakter, HP) ada di kit/.
import { seg, smooth } from "./kit/three/util.js";
import { createStage } from "./kit/three/stage.js";
import { createBedroom, addBlanket } from "./kit/three/room.js";
import { createCharacter, createArms } from "./kit/three/character.js";
import { createHandPhone } from "./kit/three/phone.js";

// [mulai, lama] tiap geseran jempol
const SWIPES = [[0.8, 0.4], [2.2, 0.4], [3.6, 0.4]];

export function createScene(canvas) {
  const { renderer, scene, camera } = createStage(canvas);
  const room = createBedroom(scene);
  const me = createCharacter(scene);
  addBlanket(scene);
  const phone = createHandPhone(scene, { skinMat: me.skinMat, swipes: SWIPES });
  const arms = createArms(scene, me);

  function draw(t) {
    const timeP = smooth(seg(t, 0.5, 8));
    room.setTime(timeP, renderer);
    phone.update(t, { clockMinutes: timeP * 120 });

    const breathe = Math.sin(t * 2.1) * 0.004;
    me.torsoPivot.rotation.z = me.TILT + breathe;
    me.neckPivot.rotation.z = -me.torsoPivot.rotation.z - me.NECK_LEAN;
    me.headJoint.rotation.set(0, -0.05, -0.055);

    phone.phoneRig.position.set(0.47, 1.45, 0.28);
    phone.phoneRig.rotation.set(-0.14, -0.42, -0.15);
    arms.elbowPos.copy(arms.elbowBase);
    arms.sync(0, phone);

    camera.position.set(-0.45, 2.38, 6.5);
    camera.lookAt(0, 1.7, -0.45);
    renderer.render(scene, camera);
  }

  draw(0);
  return { draw };
}
