// Mesin caption per kata dan label penjelas 3D Real Setup 1. Dipasang oleh index.html, diisi oleh app.js tiap proyek:
//   Setup1.mulai({ kunci: "kata yang kuning", naik: {}, label(lbl, tl, AKHIR) { lbl("TEKS", 1.2, 2.6, 112, "kuning"); } });
// Semua waktu memakai detik video. Kata dan detiknya dari kata.js.
window.Setup1 = (() => {
  const $ = (s) => document.querySelector(s), AKHIR = +$("#root").dataset.duration, tl = window.gsap.timeline({ paused: true }), label = [];

  /** Satu label. top di bawah 400 dihitung dari bawah watermark @ztxalfa (146-164 px). Gaya "boleh" = memang sengaja menutupi wajah. */
  function lbl(teks, a, z, top, kls = "", x = 0, putar = -2) {
    const e = document.createElement("div");
    e.className = "lbl " + kls;
    e.innerHTML = teks;
    e.style.top = (top < 400 ? top + 66 : top) + "px";
    $("#label").appendChild(e);
    tl.set(e, { xPercent: -50, x, autoAlpha: 0 }, 0);
    tl.fromTo(e, { autoAlpha: 1, scale: 0.3, rotation: putar * 3 }, { autoAlpha: 1, scale: 1, rotation: putar, duration: 0.3, ease: "back.out(2.2)", immediateRender: false }, a);
    if (z < AKHIR) tl.to(e, { autoAlpha: 0, scale: 0.85, duration: 0.12 }, z - 0.12);
    label.push({ e, a, z: Math.min(z, AKHIR), kls });
    return e;
  }

  /** Paling banyak 3 kata atau 17 huruf per baris, dan berganti di tanda baca. */
  function caption(kunci, naik) {
    const kuning = new Set(kunci.toLowerCase().split(/\s+/)), baris = [];
    let b = [];
    for (const [i, k] of window.KATA.entries()) {
      b.push(k);
      const l = b.map((x) => x.k).join(" ").length, n = window.KATA[i + 1];
      if (!n || /[.,?!]"?$/.test(k.k) || b.length >= 3 || l + n.k.length > 17) { baris.push(b); b = []; }
    }
    baris.forEach((w, i) => {
      const e = document.createElement("div");
      e.className = "kata";
      e.innerHTML = w.map((x) => { const p = x.k.replace(/["]/g, "").replace(/[.,]$/, ""); return kuning.has(p.toLowerCase().replace(/[?!]/g, "")) ? `<b>${p}</b>` : p; }).join(" ");
      $("#kata").appendChild(e);
      if (naik[w[0].a]) e.style.top = `${905 - naik[w[0].a]}px`;
      const a = Math.max(0, w[0].a - 0.04), z = Math.min(baris[i + 1] ? baris[i + 1][0].a - 0.04 : AKHIR, w[w.length - 1].z + 0.45);
      tl.set(e, { autoAlpha: 0 }, 0);
      tl.fromTo(e, { autoAlpha: 1, scale: 0.84 }, { autoAlpha: 1, scale: 1, duration: 0.12, ease: "back.out(2)", immediateRender: false }, a);
      if (z < AKHIR) tl.set(e, { autoAlpha: 0 }, z);
    });
  }

  /** kunci: kata berwarna kuning. naik: { detik kata pertama: px } menggeser satu caption ke atas. label: fungsi yang memasang semua label. */
  function mulai({ kunci = "", naik = {}, label: pasang = () => {} } = {}) {
    caption(kunci, naik);
    pasang(lbl, tl, AKHIR);
    tl.set({}, {}, AKHIR);
    window.__timelines = { main: tl };
  }
  return { mulai, label, tl, AKHIR };
})();
