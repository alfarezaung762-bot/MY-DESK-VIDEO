import { THREE, rbox, std, addMesh, canvasTex, roundRect, rng } from "./lib.js";

/* Rounded 3D Smartphone with swappable high-res screen CanvasTexture */
export function buildPhone(screenTex, o = {}) {
  const w = o.w ?? 2.15;
  const h = o.h ?? 4.46;
  const d = o.d ?? 0.18;
  const g = new THREE.Group();

  // Outer aluminum frame (matte dark titanium)
  const frameMat = std(0x22242e, { roughness: 0.26, metalness: 0.72 });
  const backMat = std(0x1f202a, { roughness: 0.35, metalness: 0.55 });
  const rimMat = std(0xffb74d, { roughness: 0.32, metalness: 0.7, emissive: 0x3a2000, emissiveIntensity: 0.18 });

  addMesh(g, rbox(w, h, d, 0.28, 4), frameMat, 0, 0, 0);
  // Subtle warm gold chamfer accent plate
  addMesh(g, rbox(w - 0.04, h - 0.04, d - 0.04, 0.26, 3), rimMat, 0, 0, -0.015, { cast: false });
  // Dark back glass
  addMesh(g, rbox(w - 0.10, h - 0.10, 0.04, 0.23, 3), backMat, 0, 0, -d / 2, { cast: false });

  // Screen surface (emissive CanvasTexture so colors remain punchy under studio lighting)
  const sw = w - 0.16;
  const sh = h - 0.16;
  const shape = new THREE.Shape();
  const rr = 0.22;
  shape.moveTo(-sw / 2 + rr, -sh / 2);
  shape.lineTo(sw / 2 - rr, -sh / 2);
  shape.quadraticCurveTo(sw / 2, -sh / 2, sw / 2, -sh / 2 + rr);
  shape.lineTo(sw / 2, sh / 2 - rr);
  shape.quadraticCurveTo(sw / 2, sh / 2, sw / 2 - rr, sh / 2);
  shape.lineTo(-sw / 2 + rr, sh / 2);
  shape.quadraticCurveTo(-sw / 2, sh / 2, -sw / 2, sh / 2 - rr);
  shape.lineTo(-sw / 2, -sh / 2 + rr);
  shape.quadraticCurveTo(-sw / 2, -sh / 2, -sw / 2 + rr, -sh / 2);
  const screenGeo = new THREE.ShapeGeometry(shape, 16);
  // Normalize UVs 0..1
  const pos = screenGeo.attributes.position;
  const uv = new Float32Array(pos.count * 2);
  for (let i = 0; i < pos.count; i++) {
    uv[i * 2] = (pos.getX(i) + sw / 2) / sw;
    uv[i * 2 + 1] = (pos.getY(i) + sh / 2) / sh;
  }
  screenGeo.setAttribute("uv", new THREE.BufferAttribute(uv, 2));

  const screenMat = new THREE.MeshBasicMaterial({ map: screenTex, toneMapped: false });
  const screen = new THREE.Mesh(screenGeo, screenMat);
  screen.position.z = d / 2 + 0.004;
  g.add(screen);

  // Live per-frame Spotlight Focus Box overlay (exact 540x1140 screen coordinates)
  const spotCanvas = document.createElement("canvas");
  spotCanvas.width = 540;
  spotCanvas.height = 1140;
  const spotCtx = spotCanvas.getContext("2d");
  const spotTex = new THREE.CanvasTexture(spotCanvas);
  spotTex.colorSpace = THREE.SRGBColorSpace;
  spotTex.anisotropy = 8;
  const spotMat = new THREE.MeshBasicMaterial({
    map: spotTex,
    transparent: true,
    toneMapped: false,
    depthWrite: false,
  });
  const spotMesh = new THREE.Mesh(screenGeo, spotMat);
  spotMesh.position.z = d / 2 + 0.009;
  spotMesh.visible = false;
  g.add(spotMesh);

  let _lastSpotKey = "";
  function setSpotlight(spec) {
    if (!spec) {
      if (spotMesh.visible) {
        spotCtx.clearRect(0, 0, 540, 1140);
        spotTex.needsUpdate = true;
        spotMesh.visible = false;
        _lastSpotKey = "";
      }
      return;
    }
    const {
      x = 0, y = 0, w = 0, h = 0,
      r = 22,
      color = "#FF8F00",
      label = "",
      labelPos = "top",
      dim = 0.28,
      pulse = 0,
      badgeColor = null,
      extraDraw = null,
      extraKey = "",
    } = spec;
    const hasBox = w > 1 && h > 1;
    const key = `${Math.round(x)},${Math.round(y)},${Math.round(w)},${Math.round(h)},${Math.round(r)},${color},${label},${labelPos},${dim.toFixed(2)},${pulse.toFixed(2)},${badgeColor || ""},${extraKey}`;
    if (key === _lastSpotKey) return;
    _lastSpotKey = key;

    const c = spotCtx;
    c.clearRect(0, 0, 540, 1140);

    // Optional live UI patches drawn UNDER the spotlight dim/ring (e.g. green AKTIF badges)
    if (extraDraw) {
      c.save();
      extraDraw(c);
      c.restore();
    }

    if (hasBox) {
      // Subtle translucent dim with clean rounded cutout around target element
      if (dim > 0.01) {
        c.save();
        c.fillStyle = `rgba(22, 18, 14, ${dim})`;
        c.beginPath();
        c.rect(0, 0, 540, 1140);
        const rr = Math.min(r, w / 2, h / 2);
        c.moveTo(x + rr, y);
        c.arcTo(x + w, y, x + w, y + h, rr);
        c.arcTo(x + w, y + h, x, y + h, rr);
        c.arcTo(x, y + h, x, y, rr);
        c.arcTo(x, y, x + w, y, rr);
        c.closePath();
        c.fill("evenodd");
        c.restore();
      }

      // Breathing outer glow ring + crisp main spotlight frame
      const expand = 2 + pulse * 4;
      c.save();
      c.strokeStyle = color;
      c.globalAlpha = 0.32 + pulse * 0.16;
      c.lineWidth = 10 + pulse * 4;
      roundRect(c, x - expand, y - expand, w + expand * 2, h + expand * 2, r + expand);
      c.stroke();
      c.restore();

      c.save();
      c.strokeStyle = color;
      c.lineWidth = 5;
      roundRect(c, x, y, w, h, r);
      c.stroke();
      c.restore();

      // Crisp white inner hairline for contrast on orange/dark buttons
      c.save();
      c.strokeStyle = "rgba(255,255,255,0.85)";
      c.lineWidth = 2;
      roundRect(c, x + 3, y + 3, w - 6, h - 6, Math.max(4, r - 3));
      c.stroke();
      c.restore();

      // Clean pill callout label above or below spotlight box
      if (label) {
        const fh = 'Fredoka, "Segoe UI", sans-serif';
        c.save();
        c.font = `700 20px ${fh}`;
        const tw = c.measureText(label).width;
        const bw = Math.min(480, tw + 34);
        const bh = 38;
        let bx = x + w / 2 - bw / 2;
        bx = Math.max(16, Math.min(540 - bw - 16, bx));
        let by = labelPos === "bottom" ? y + h + 14 : y - bh - 12;
        if (by < 56) by = y + h + 14;
        if (by + bh > 1118) by = y - bh - 12;

        c.shadowColor = "rgba(0,0,0,0.28)";
        c.shadowBlur = 12;
        c.shadowOffsetY = 4;
        roundRect(c, bx, by, bw, bh, 19);
        c.fillStyle = badgeColor || color;
        c.fill();
        c.restore();

        c.save();
        c.fillStyle = "#FFFFFF";
        c.font = `700 20px ${fh}`;
        c.textAlign = "center";
        c.textBaseline = "middle";
        c.fillText(label, bx + bw / 2, by + bh / 2 + 1);
        c.restore();
      }
    }

    spotTex.needsUpdate = true;
    spotMesh.visible = true;
  }

  // Side buttons
  addMesh(g, rbox(0.04, 0.55, 0.05, 0.015, 2), frameMat, w / 2 + 0.015, 0.85, 0);
  addMesh(g, rbox(0.04, 0.36, 0.05, 0.015, 2), frameMat, -w / 2 - 0.015, 1.05, 0);
  addMesh(g, rbox(0.04, 0.36, 0.05, 0.015, 2), frameMat, -w / 2 - 0.015, 0.58, 0);

  // Camera punch hole
  addMesh(g, new THREE.CylinderGeometry(0.045, 0.045, 0.01, 16), std(0x0b0c12, { roughness: 0.1 }), 0, sh / 2 - 0.12, d / 2 + 0.008, { rx: Math.PI / 2, cast: false });

  // Soft floor contact drop shadow glow (optional)
  return {
    group: g,
    screenMat,
    setScreen(tex) {
      if (screenMat.map !== tex) {
        screenMat.map = tex;
        screenMat.needsUpdate = true;
      }
    },
    setSpotlight,
  };
}

/* Thick floating 3D UI slab (pop-out card) */
export function buildFloatingSlab(tex, w = 2.1, h = 0.82, borderHex = 0xffa726) {
  const g = new THREE.Group();
  const body = new THREE.Mesh(
    rbox(w, h, 0.08, 0.12, 3),
    std(borderHex, { roughness: 0.38, metalness: 0.25, emissive: borderHex, emissiveIntensity: 0.12 })
  );
  body.castShadow = true;
  g.add(body);

  const face = new THREE.Mesh(
    new THREE.PlaneGeometry(w - 0.08, h - 0.08),
    new THREE.MeshBasicMaterial({ map: tex, transparent: true, toneMapped: false })
  );
  face.position.z = 0.043;
  g.add(face);
  return { group: g, body, face };
}

/* Seamless frameless 3D TrueHabit brand squircle (ZERO dark-orange double frame!) */
export function buildShield(logoImg, glowTex) {
  const g = new THREE.Group();
  const sz = 1.84;
  const hw = sz / 2;
  const rr = 0.42;

  const sqShape = new THREE.Shape();
  sqShape.moveTo(-hw + rr, -hw);
  sqShape.lineTo(hw - rr, -hw);
  sqShape.quadraticCurveTo(hw, -hw, hw, -hw + rr);
  sqShape.lineTo(hw, hw - rr);
  sqShape.quadraticCurveTo(hw, hw, hw - rr, hw);
  sqShape.lineTo(-hw + rr, hw);
  sqShape.quadraticCurveTo(-hw, hw, -hw, hw - rr);
  sqShape.lineTo(-hw, -hw + rr);
  sqShape.quadraticCurveTo(-hw, -hw, -hw + rr, -hw);

  const extGeo = new THREE.ExtrudeGeometry(sqShape, {
    depth: 0.20,
    bevelEnabled: true,
    bevelSegments: 4,
    steps: 1,
    bevelSize: 0.03,
    bevelThickness: 0.04,
    curveSegments: 24,
  });
  extGeo.center();
  const body = new THREE.Mesh(
    extGeo,
    std(0xf58a07, { roughness: 0.30, metalness: 0.12, emissive: 0xe67700, emissiveIntensity: 0.14 })
  );
  body.castShadow = true;
  g.add(body);

  const tex = canvasTex(512, 512, (ctx, w, h) => {
    const gr = ctx.createLinearGradient(0, 0, w, h);
    gr.addColorStop(0, "#FFA726");
    gr.addColorStop(1, "#F57C00");
    ctx.fillStyle = gr;
    ctx.fillRect(0, 0, w, h);
    if (logoImg) {
      const pad = 42;
      ctx.drawImage(logoImg, -pad, -pad, w + pad * 2, h + pad * 2);
    } else {
      ctx.fillStyle = "#fff";
      ctx.font = "700 180px Fredoka, sans-serif";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText("TH", w / 2, h / 2);
    }
  });

  const faceGeo = new THREE.ShapeGeometry(sqShape, 24);
  const pos = faceGeo.attributes.position;
  const uv = new Float32Array(pos.count * 2);
  for (let i = 0; i < pos.count; i++) {
    uv[i * 2] = (pos.getX(i) + hw) / sz;
    uv[i * 2 + 1] = (pos.getY(i) + hw) / sz;
  }
  faceGeo.setAttribute("uv", new THREE.BufferAttribute(uv, 2));

  const front = new THREE.Mesh(
    faceGeo,
    new THREE.MeshBasicMaterial({ map: tex, toneMapped: false })
  );
  front.position.z = 0.142;
  g.add(front);

  const glow = new THREE.Sprite(
    new THREE.SpriteMaterial({
      map: glowTex,
      color: 0xffb74d,
      transparent: true,
      opacity: 0.48,
      blending: THREE.AdditiveBlending,
      depthWrite: false,
    })
  );
  glow.scale.set(4.2, 4.2, 1);
  glow.position.z = -0.2;
  g.add(glow);

  return { group: g, glow };
}

/* Chunky 3D padlock with animated opening shackle */
export function buildPadlock(colorHex = 0xff9100) {
  const g = new THREE.Group();
  const bodyMat = std(colorHex, { roughness: 0.34, metalness: 0.20, emissive: 0xe65100, emissiveIntensity: 0.16 });
  const body = addMesh(g, rbox(1.18, 0.96, 0.46, 0.20, 4), bodyMat, 0, -0.18, 0);
  body.castShadow = true;

  const shacklePivot = new THREE.Group();
  shacklePivot.position.set(-0.34, 0.24, 0);
  const shackleMat = std(0xe6ecf5, { roughness: 0.24, metalness: 0.85 });
  const arc = new THREE.Mesh(new THREE.TorusGeometry(0.34, 0.095, 16, 32, Math.PI), shackleMat);
  arc.position.set(0.34, 0.22, 0);
  arc.castShadow = true;
  shacklePivot.add(arc);
  const legL = addMesh(shacklePivot, new THREE.CylinderGeometry(0.095, 0.095, 0.30, 14), shackleMat, 0, 0.08, 0);
  const legR = addMesh(shacklePivot, new THREE.CylinderGeometry(0.095, 0.095, 0.30, 14), shackleMat, 0.68, 0.08, 0);
  legL.castShadow = true;
  legR.castShadow = true;
  g.add(shacklePivot);

  const keyholeMat = std(0x2a1f1b, { roughness: 0.5 });
  addMesh(g, new THREE.CylinderGeometry(0.11, 0.11, 0.06, 16), keyholeMat, 0, -0.12, 0.23, { rx: Math.PI / 2, cast: false });
  addMesh(g, rbox(0.09, 0.24, 0.05, 0.02, 2), keyholeMat, 0, -0.26, 0.23, { cast: false });

  function setOpen(t) {
    shacklePivot.position.y = 0.24 + t * 0.26;
    shacklePivot.rotation.y = -t * 0.72;
    const c = new THREE.Color(colorHex).lerp(new THREE.Color(0x66bb6a), t);
    bodyMat.color.copy(c);
    bodyMat.emissive.copy(c);
  }

  return { group: g, setOpen };
}

/* Physical 3D rounded toggle pill switch */
export function buildToggle3D(label = "") {
  const g = new THREE.Group();
  const trackMat = std(0xef5350, { roughness: 0.36, metalness: 0.12, emissive: 0xef5350, emissiveIntensity: 0.22 });
  const track = addMesh(g, rbox(1.12, 0.52, 0.22, 0.26, 4), trackMat, 0, 0, 0);
  track.castShadow = true;
  const knob = addMesh(g, new THREE.SphereGeometry(0.22, 20, 16), std(0xffffff, { roughness: 0.24, metalness: 0.05 }), -0.26, 0, 0.11);
  knob.castShadow = true;

  if (label) {
    const tex = canvasTex(360, 108, (ctx, w, h) => {
      ctx.clearRect(0, 0, w, h);
      ctx.fillStyle = "rgba(255,255,255,0.92)";
      roundRect(ctx, 18, 12, w - 36, h - 24, 42);
      ctx.fill();
      ctx.lineWidth = 3;
      ctx.strokeStyle = "rgba(255,167,38,0.28)";
      ctx.stroke();
      ctx.fillStyle = "#2A221E";
      ctx.font = "700 40px Fredoka, sans-serif";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(label, w / 2, h / 2 + 1);
    });
    const lbl = new THREE.Mesh(new THREE.PlaneGeometry(1.78, 0.54), new THREE.MeshBasicMaterial({ map: tex, transparent: true, toneMapped: false }));
    lbl.position.set(-1.58, 0, 0.04);
    g.add(lbl);
  }

  function setOn(t) {
    knob.position.x = -0.26 + t * 0.52;
    const c = new THREE.Color(0xef5350).lerp(new THREE.Color(0x66bb6a), t);
    trackMat.color.copy(c);
    trackMat.emissive.copy(c);
  }
  return { group: g, setOn };
}

/* Dual-segment 3D Pomodoro ring (25m Orange + 5m Teal) */
export function buildPomodoroRing(radius = 0.85) {
  const g = new THREE.Group();
  const focusArc = new THREE.Mesh(
    new THREE.TorusGeometry(radius, 0.14, 16, 48, Math.PI * 1.62),
    std(0xff9100, { roughness: 0.26, metalness: 0.15, emissive: 0xe65100, emissiveIntensity: 0.16 })
  );
  focusArc.rotation.z = Math.PI * 0.5;
  g.add(focusArc);

  const breakArc = new THREE.Mesh(
    new THREE.TorusGeometry(radius, 0.14, 16, 28, Math.PI * 0.34),
    std(0x26a69a, { roughness: 0.28, metalness: 0.15, emissive: 0x26a69a, emissiveIntensity: 0.28 })
  );
  breakArc.rotation.z = Math.PI * 0.5 - Math.PI * 0.36;
  g.add(breakArc);

  const dot = addMesh(g, new THREE.SphereGeometry(0.18, 16, 14), std(0xffffff, { emissive: 0xfff3e0, emissiveIntensity: 0.65 }), 0, radius, 0.05);
  return { group: g, dot };
}

/* Stylized generic 3D app tile (ZERO third-party trademarks or IG/YT logos!) */
export function buildAppTile(kind = "video", hex = 0x334155) {
  const mode = kind === "photo" ? "social" : kind;
  const g = new THREE.Group();
  const tex = canvasTex(256, 256, (ctx, w, h) => {
    const gr = ctx.createLinearGradient(0, 0, w, h);
    if (mode === "video") {
      // Video Pendek — sleek dark slate-navy (matches slide_03!)
      gr.addColorStop(0, "#334155");
      gr.addColorStop(1, "#1E293B");
    } else if (mode === "social") {
      // Media Sosial — clean royal indigo (ZERO Instagram purple-orange camera!)
      gr.addColorStop(0, "#6366F1");
      gr.addColorStop(1, "#4F46E5");
    } else {
      // Streaming Video — crisp ocean blue (matches generic streaming category!)
      gr.addColorStop(0, "#0EA5E9");
      gr.addColorStop(1, "#2563EB");
    }
    ctx.fillStyle = gr;
    roundRect(ctx, 12, 12, w - 24, h - 24, 56);
    ctx.fill();

    ctx.fillStyle = "#ffffff";
    ctx.strokeStyle = "#ffffff";
    if (mode === "video") {
      // Vertical film-reel frame with top/bottom notch bars + subtle centered play icon
      ctx.lineWidth = 14;
      roundRect(ctx, 74, 50, 108, 156, 22);
      ctx.stroke();
      ctx.fillRect(74, 80, 108, 10);
      ctx.fillRect(74, 166, 108, 10);
      ctx.beginPath();
      ctx.moveTo(116, 108);
      ctx.lineTo(150, 128);
      ctx.lineTo(116, 148);
      ctx.closePath();
      ctx.fill();
    } else if (mode === "social") {
      // Chat bubble enclosing two minimalist people silhouettes (generic Media Sosial)
      ctx.lineWidth = 13;
      ctx.lineJoin = "round";
      roundRect(ctx, 50, 56, 156, 118, 34);
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(88, 174);
      ctx.lineTo(74, 206);
      ctx.lineTo(122, 174);
      ctx.fillStyle = "#ffffff";
      ctx.fill();
      // Left person
      ctx.beginPath();
      ctx.arc(102, 100, 16, 0, Math.PI * 2);
      ctx.fill();
      ctx.beginPath();
      ctx.arc(102, 148, 25, Math.PI, 0);
      ctx.fill();
      // Right person
      ctx.beginPath();
      ctx.arc(154, 102, 15, 0, Math.PI * 2);
      ctx.fill();
      ctx.beginPath();
      ctx.arc(154, 148, 23, Math.PI, 0);
      ctx.fill();
    } else {
      // Widescreen TV / monitor outline with stand + two broadcast arcs
      ctx.lineWidth = 14;
      roundRect(ctx, 54, 78, 148, 96, 18);
      ctx.stroke();
      ctx.fillRect(118, 174, 20, 18);
      ctx.fillRect(88, 190, 80, 12);
      ctx.beginPath();
      ctx.moveTo(116, 108);
      ctx.lineTo(150, 126);
      ctx.lineTo(116, 144);
      ctx.closePath();
      ctx.fill();
      ctx.lineWidth = 10;
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.arc(128, 70, 26, Math.PI * 1.18, Math.PI * 1.82);
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(128, 70, 44, Math.PI * 1.24, Math.PI * 1.76);
      ctx.stroke();
    }
  });
  addMesh(g, rbox(1.16, 1.16, 0.22, 0.24, 4), std(hex, { roughness: 0.34, metalness: 0.14 }));
  const face = new THREE.Mesh(new THREE.PlaneGeometry(1.06, 1.06), new THREE.MeshBasicMaterial({ map: tex, transparent: true, toneMapped: false }));
  face.position.z = 0.114;
  g.add(face);

  // Orange checkmark badge (animated scale in Beat 06)
  const badgeTex = canvasTex(128, 128, (ctx) => {
    ctx.fillStyle = "#FF8F00";
    ctx.beginPath();
    ctx.arc(64, 64, 58, 0, Math.PI * 2);
    ctx.fill();
    ctx.lineWidth = 14;
    ctx.strokeStyle = "#fff";
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    ctx.beginPath();
    ctx.moveTo(36, 66);
    ctx.lineTo(56, 86);
    ctx.lineTo(92, 46);
    ctx.stroke();
  });
  const badge = new THREE.Mesh(new THREE.PlaneGeometry(0.46, 0.46), new THREE.MeshBasicMaterial({ map: badgeTex, transparent: true, toneMapped: false }));
  badge.position.set(0.44, 0.44, 0.16);
  g.add(badge);

  return { group: g, badge };
}

/* Golden 3D alarm bell with clapper + pulsing wave rings */
export function buildBell3D(glowTex) {
  const g = new THREE.Group();
  const goldMat = std(0xffb732, { roughness: 0.22, metalness: 0.78, emissive: 0xff8f00, emissiveIntensity: 0.28 });
  const dome = addMesh(g, new THREE.CylinderGeometry(0.28, 0.62, 0.68, 28), goldMat, 0, 0.15, 0);
  dome.castShadow = true;
  addMesh(g, new THREE.SphereGeometry(0.28, 20, 16), goldMat, 0, 0.49, 0);
  addMesh(g, new THREE.TorusGeometry(0.62, 0.085, 12, 28), goldMat, 0, -0.19, 0, { rx: Math.PI / 2 });
  addMesh(g, new THREE.SphereGeometry(0.16, 16, 14), std(0xffe082, { roughness: 0.2, metalness: 0.85 }), 0, -0.32, 0);

  const ringMatL = new THREE.MeshBasicMaterial({ color: 0xffcc4d, transparent: true, opacity: 0.7, side: THREE.DoubleSide });
  const ringL = new THREE.Mesh(new THREE.RingGeometry(0.75, 0.86, 32, 1, Math.PI * 0.65, Math.PI * 0.7), ringMatL);
  const ringR = new THREE.Mesh(new THREE.RingGeometry(0.75, 0.86, 32, 1, -Math.PI * 0.35, Math.PI * 0.7), ringMatL.clone());
  g.add(ringL, ringR);

  const glow = new THREE.Sprite(
    new THREE.SpriteMaterial({
      map: glowTex,
      color: 0xffa726,
      transparent: true,
      opacity: 0.42,
      blending: THREE.AdditiveBlending,
      depthWrite: false,
    })
  );
  glow.scale.set(2.8, 2.8, 1);
  glow.position.z = -0.25;
  g.add(glow);

  return { group: g, ringL, ringR, glow };
}

/* Rotating 3D gold medallion featuring TrueHabit's real badge art */
export function buildMedallion(badgeImg, rimHex = 0xffca28) {
  const g = new THREE.Group();
  const rim = new THREE.Mesh(
    new THREE.CylinderGeometry(1.08, 1.08, 0.18, 40),
    std(rimHex, { roughness: 0.22, metalness: 0.82, emissive: rimHex, emissiveIntensity: 0.16 })
  );
  rim.rotation.x = Math.PI / 2;
  rim.castShadow = true;
  g.add(rim);

  const tex = canvasTex(512, 512, (ctx, w, h) => {
    ctx.clearRect(0, 0, w, h);
    ctx.save();
    ctx.beginPath();
    ctx.arc(w / 2, h / 2, w / 2 - 10, 0, Math.PI * 2);
    ctx.clip();
    const gr = ctx.createRadialGradient(w / 2, h * 0.35, 30, w / 2, h / 2, w * 0.55);
    gr.addColorStop(0, "#fff8e1");
    gr.addColorStop(1, "#ffca28");
    ctx.fillStyle = gr;
    ctx.fillRect(0, 0, w, h);
    if (badgeImg) ctx.drawImage(badgeImg, 24, 24, w - 48, h - 48);
    ctx.restore();
  });
  const face = new THREE.Mesh(new THREE.CircleGeometry(0.96, 40), new THREE.MeshBasicMaterial({ map: tex, transparent: true, toneMapped: false }));
  face.position.z = 0.095;
  g.add(face);
  const back = face.clone();
  back.rotation.y = Math.PI;
  back.position.z = -0.095;
  g.add(back);
  return { group: g };
}

/* Deterministic 3D confetti ribbons for Beat 10 completion */
export function buildConfetti(count = 36) {
  const g = new THREE.Group();
  const r = rng(777);
  const colors = [0xffa726, 0x26a69a, 0x66bb6a, 0xffe082, 0xff7043];
  const pieces = [];
  for (let i = 0; i < count; i++) {
    const mat = std(colors[i % colors.length], { roughness: 0.38, metalness: 0.1, side: THREE.DoubleSide });
    const m = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.06, 0.02), mat);
    pieces.push({
      m,
      ang: r.rr(0, Math.PI * 2),
      spdX: r.rr(0.9, 2.5),
      spdY: r.rr(1.5, 3.6),
      z: r.rr(-0.6, 0.8),
      rotSpd: r.rr(2.0, 6.0),
    });
    g.add(m);
  }
  function update(u) {
    for (const p of pieces) {
      const t = Math.max(0, u);
      p.m.position.x = Math.cos(p.ang) * p.spdX * t;
      p.m.position.y = p.spdY * t - 2.6 * t * t;
      p.m.position.z = p.z + Math.sin(p.ang) * 0.4 * t;
      p.m.rotation.set(t * p.rotSpd, t * p.rotSpd * 0.7, p.ang + t * 2.5);
      p.m.visible = t > 0 && t < 2.2;
    }
  }
  return { group: g, update };
}

/* Subtle 3D tap cursor ring (keeps button text 100% readable!) */
export function buildTapCursor() {
  const g = new THREE.Group();
  const dot = new THREE.Mesh(
    new THREE.SphereGeometry(0.065, 16, 14),
    new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.48, toneMapped: false })
  );
  const ring = new THREE.Mesh(
    new THREE.RingGeometry(0.145, 0.195, 32),
    new THREE.MeshBasicMaterial({ color: 0xff9800, transparent: true, opacity: 0.88, side: THREE.DoubleSide, toneMapped: false })
  );
  g.add(dot, ring);
  return {
    group: g,
    ring,
    dot,
    pulse(p) {
      const s = 1 + p * 1.15;
      ring.scale.set(s, s, 1);
      ring.material.opacity = Math.max(0, 0.88 * (1 - p));
      dot.scale.setScalar(1 - Math.sin(p * Math.PI) * 0.2);
      dot.material.opacity = Math.max(0, 0.50 * (1 - p * 0.85));
    },
  };
}
