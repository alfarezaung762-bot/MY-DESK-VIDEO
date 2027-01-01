// Pembantu lapisan HTML di atas adegan: elemen, judul, ketukan, konfeti, caption, progress bar.
// Butuh GSAP global (vendor/gsap.min.js).
export function createMotion({ tl, world }) {
  const gsap = window.gsap;

function E(parent, tag, cls, html, css) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (html != null) e.innerHTML = html;
  if (css) Object.assign(e.style, css);
  parent.appendChild(e);
  return e;
}
function rnd(seed) {
  let s = seed >>> 0;
  return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
}

/* ------------------------------------------------------------- IKON SVG */
const IC = {
  video: '<svg viewBox="0 0 64 64"><rect x="18" y="8" width="28" height="48" rx="7" fill="none" stroke="#fff" stroke-width="5"/><path d="M28 24l12 8-12 8z" fill="#fff"/></svg>',
  social: '<svg viewBox="0 0 64 64"><rect x="6" y="10" width="52" height="36" rx="10" fill="#fff"/><path d="M16 46v12l14-12z" fill="#fff"/><circle cx="21" cy="28" r="4" fill="#4f46e5"/><circle cx="32" cy="28" r="4" fill="#4f46e5"/><circle cx="43" cy="28" r="4" fill="#4f46e5"/></svg>',
  stream: '<svg viewBox="0 0 64 64"><rect x="6" y="12" width="52" height="34" rx="6" fill="none" stroke="#fff" stroke-width="5"/><path d="M28 21l12 8-12 8z" fill="#fff"/><rect x="22" y="50" width="20" height="5" rx="2.5" fill="#fff"/></svg>',
  lock: '<svg viewBox="0 0 64 64"><rect x="14" y="28" width="36" height="28" rx="8" fill="#fff"/><path d="M22 28v-8a10 10 0 0 1 20 0v8" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/><circle cx="32" cy="42" r="4.5" fill="#f57c00"/></svg>',
  timer: '<svg viewBox="0 0 64 64"><circle cx="32" cy="36" r="20" fill="none" stroke="#fff" stroke-width="6"/><path d="M32 36V24M32 36l9 6" stroke="#fff" stroke-width="6" stroke-linecap="round" fill="none"/><rect x="26" y="6" width="12" height="6" rx="3" fill="#fff"/></svg>',
  bell: '<svg viewBox="0 0 76 84"><path d="M38 6a22 22 0 0 0-22 22v16L8 58h60l-8-14V28A22 22 0 0 0 38 6z" fill="#FF9800"/><circle cx="38" cy="68" r="10" fill="#FF9800"/></svg>',
  check: '<svg viewBox="0 0 64 64"><path d="M14 34l12 12 24-28" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  play: '<svg viewBox="0 0 34 34"><path d="M6 3l24 14L6 31z" fill="#fff"/></svg>',
};
function tile(parent, kind, x, y, size) {
  const t = E(parent, "div", "tile " + kind, IC[kind], { left: x + "px", top: y + "px", width: size + "px", height: size + "px" });
  E(t, "div", "lockring");
  E(t, "div", "lockbadge", IC.lock);
  E(t, "div", "okbadge", "\u2713");
  return t;
}

/* -------------------------------------------------------------- HELPER */
function pop(el, t0, t1, o = {}) {
  tl.fromTo(
    el,
    { autoAlpha: 0, y: o.y ?? 30, x: o.x ?? 0, scale: o.s ?? 0.86, rotation: o.r0 ?? 0 },
    { autoAlpha: 1, y: 0, x: 0, scale: o.sTo ?? 1, rotation: o.r ?? 0, duration: o.d ?? 0.5, ease: o.ease ?? "back.out(1.6)" },
    t0
  );
  if (t1 != null) tl.to(el, { autoAlpha: 0, y: o.yOut ?? -18, scale: o.sOut ?? 0.97, duration: 0.25, ease: "power2.in" }, t1 - 0.25);
}
function beat(t0, t1, first, last) {
  const b = E(world, "div", "beat");
  if (first) gsap.set(b, { autoAlpha: 1 });
  else tl.fromTo(b, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.2, ease: "none" }, t0);
  if (!last) tl.to(b, { autoAlpha: 0, duration: 0.25, ease: "none" }, t1 - 0.25);
  return b;
}
function H(parent, html, top, o = {}) {
  const h = E(parent, "div", "hl" + (o.light ? " light" : ""), html, { top: top + "px", fontSize: (o.size || 56) + "px" });
  return h;
}
function phone(parent, left, top, glow) {
  const ph = E(parent, "div", "ph" + (glow ? " glow" : ""), null, { left: left + "px", top: top + "px" });
  const ps = E(ph, "div", "ps");
  return { ph, ps };
}
function layerImg(ps, src) {
  const i = E(ps, "img", "layer");
  i.src = src;
  return i;
}
function tapAt(parent, x, y, t) {
  const tp = E(parent, "div", "tap", null, { left: x + "px", top: y + "px" });
  const ring = E(tp, "div", "ring");
  const dot = E(tp, "div", "dot");
  gsap.set([ring, dot], { autoAlpha: 0 });
  tl.fromTo(dot, { autoAlpha: 0, scale: 1.8 }, { autoAlpha: 1, scale: 1, duration: 0.3, ease: "power2.out" }, t - 0.4);
  tl.to(dot, { scale: 0.72, duration: 0.1, ease: "power2.in" }, t - 0.06);
  tl.fromTo(ring, { autoAlpha: 0, scale: 0.35 }, { autoAlpha: 0.95, scale: 0.5, duration: 0.04, ease: "none" }, t);
  tl.to(ring, { autoAlpha: 0, scale: 1.8, duration: 0.55, ease: "power2.out" }, t + 0.04);
  tl.to(dot, { autoAlpha: 0, duration: 0.22 }, t + 0.22);
}
function confetti(parent, cx, cy, t, n, seed) {
  const r = rnd(seed);
  const cols = ["#ffa726", "#26a69a", "#66bb6a", "#ffe082", "#ff7043"];
  for (let i = 0; i < n; i++) {
    const p = E(parent, "div", "cf", null, { left: cx + "px", top: cy + "px", background: cols[i % cols.length] });
    gsap.set(p, { autoAlpha: 0 });
    const ang = r() * Math.PI * 2;
    const dist = 140 + r() * 260;
    const dx = Math.cos(ang) * dist;
    const dy = Math.sin(ang) * dist - 90;
    tl.fromTo(p, { autoAlpha: 0, x: 0, y: 0, scale: 0.4, rotation: 0 }, { autoAlpha: 1, x: dx, y: dy, scale: 1, rotation: r() * 720 - 360, duration: 0.55, ease: "power2.out" }, t);
    tl.to(p, { y: dy + 180 + r() * 120, autoAlpha: 0, rotation: "+=180", duration: 0.7, ease: "power1.in" }, t + 0.55);
  }
}
function swap(parent, items, cls, css) {
  items.forEach(([txt, a, b], i) => {
    const e = E(parent, "div", cls, txt, css);
    if (i === 0) {
      tl.to(e, { autoAlpha: 0, duration: 0.05, ease: "none" }, b);
    } else {
      tl.fromTo(e, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.05, ease: "none" }, a);
      if (b != null) tl.to(e, { autoAlpha: 0, duration: 0.05, ease: "none" }, b);
    }
  });
}

  /** list: [[mulai, selesai, html], ...] */
  function captions(box, list) {
    list.forEach(([a, b, html], i) => {
      const c = E(box, "div", "caption", html);
      tl.fromTo(c, { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.28, ease: "power4.out" }, a);
      if (i < list.length - 1) tl.to(c, { autoAlpha: 0, duration: 0.18, ease: "power1.in" }, b);
    });
  }

  /** Seperti captions, tetapi tiap kata menyala saat diucapkan (waktunya dibagi menurut panjang kata). */
  function captionsNyala(box, list) {
    list.forEach(([a, b, html], i) => {
      const c = E(box, "div", "caption nyala", html);
      const kata = [];
      const bungkus = (n) => {
        for (const x of [...n.childNodes]) {
          if (x.nodeType !== 3) {
            bungkus(x);
            continue;
          }
          const f = document.createDocumentFragment();
          for (const bagian of x.textContent.split(/(\s+)/)) {
            if (!bagian) continue;
            if (/^\s+$/.test(bagian)) f.append(" ");
            else {
              const s = document.createElement("span");
              s.textContent = bagian;
              f.append(s);
              kata.push(s);
            }
          }
          x.replaceWith(f);
        }
      };
      bungkus(c);
      tl.fromTo(c, { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.28, ease: "power4.out" }, a);
      const bobot = kata.map((k) => k.textContent.replace(/[^\p{L}\p{N}]/gu, "").length + 1.6 + (/[,.?!\u2014]$/.test(k.textContent) ? 2.4 : 0));
      const total = bobot.reduce((x, y) => x + y, 0);
      let maju = 0;
      kata.forEach((k, j) => {
        const t = a + ((b - a - 0.08) * maju) / total;
        maju += bobot[j];
        tl.fromTo(k, { opacity: 0.34 }, { opacity: 1, duration: 0.14, ease: "power1.out" }, t);
        if (k.closest("b")) tl.fromTo(k, { y: 0 }, { y: -3, duration: 0.1, yoyo: true, repeat: 1, ease: "power2.out" }, t);
      });
      if (i < list.length - 1) tl.to(c, { autoAlpha: 0, duration: 0.18, ease: "power1.in" }, Math.min(b + 0.12, list[i + 1][0] - 0.16));
    });
  }

  return { E, rnd, IC, tile, pop, beat, H, phone, layerImg, tapAt, confetti, swap, captions, captionsNyala };
}
