// Pembantu adegan di atas motion.js, phone3d.js, dan layar.js: klip, pose HP, kartu yang terangkat dari layar, gembok, denyut, dan latar.
export function createAdegan({ tl, E, rnd, tile, L, isi }) {
  const gsap = window.gsap;
  const $ = (s) => document.querySelector(s);

  const gambar = (parent, src, cls, css) => {
    const i = E(parent, "img", cls, null, css);
    i.src = "assets/images/" + src;
    return i;
  };
  /** Ikon godaan yang sama dengan ikon di layar utama HP. */
  const ubin = (parent, jenis, x, y, u) => {
    const t = tile(parent, jenis, x, y, u);
    t.firstElementChild.outerHTML = L.svg({ video: "main", social: "obrol", stream: "film" }[jenis]);
    return t;
  };
  const layar = (hp, nama) => isi(hp.layar, "assets/images/app/" + nama + ".webp");
  /** Memindahkan <video> dari index.html ke tempatnya. Pembungkusnya yang dianimasikan, bukan videonya. */
  const klip = (id, parent, cls = "isi") => {
    const v = document.getElementById(id);
    v.className = cls;
    parent.appendChild(v);
    return v;
  };
  const muncul = (e, t, d = 0.01) => tl.fromTo(e, { autoAlpha: 0 }, { autoAlpha: 1, duration: d, ease: "none" }, t);
  const hilang = (e, t, d = 0.01) => tl.to(e, { autoAlpha: 0, duration: d, ease: "none" }, t);
  /** Rangkaian pose HP: [detik, lama, tujuan, ease]. */
  const pose = (hp, awal, langkah) => {
    gsap.set(hp.p, awal);
    for (const [t, d, ke, ease] of langkah) tl.to(hp.p, { ...ke, duration: d, ease: ease || "power3.inOut" }, t);
  };
  /** Kartu asli yang terangkat keluar dari layar HP. Ukuran dalam px layar HP. */
  const angkat = (hp, [x, y, w, h], t0, t1, { z = 95, s = 1.1, dy = -6, r = 17 } = {}) => {
    const k = E(hp.depan, "div", "p3-kartu", null, { left: x + "px", top: y + "px", width: w + "px", height: h + "px", borderRadius: r + "px" });
    gsap.set(k, { z: 0 });
    muncul(k, t0);
    tl.to(k, { z, scale: s, y: dy, duration: 0.6, ease: "back.out(1.5)" }, t0);
    if (t1 != null) {
      tl.to(k, { z: 0, scale: 1, y: 0, duration: 0.32, ease: "power2.inOut" }, t1 - 0.32);
      hilang(k, t1);
    }
    return k;
  };
  const gembok = (hp, x, y, t, u = 31) => {
    const g = E(hp.depan, "div", "gembok", L.svg("gembok"), { left: x - u / 2 + "px", top: y - u / 2 + "px", width: u + "px", height: u + "px" });
    gsap.set(g, { z: 14 });
    tl.fromTo(g, { autoAlpha: 0, scale: 2.8, rotation: -24 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.3, ease: "back.out(1.6)" }, t);
    return g;
  };
  const denyut = (parent, x, y, w, h, t, { warna = "#ff7043", dari = 0.94, ke = 1.35, d = 0.7 } = {}) => {
    const e = E(parent, "div", "denyut", null, { left: x + "px", top: y + "px", width: w + "px", height: h + "px", borderColor: warna });
    gsap.set(e, { autoAlpha: 0 });
    tl.fromTo(e, { autoAlpha: 0.9, scale: dari }, { autoAlpha: 0, scale: ke, duration: d, ease: "power2.out", immediateRender: false }, t);
    return e;
  };

  /** Bentuk lembut di latar. geser = [[detik, -1 | 1], ...]: ikut bergeser saat adegan berganti. */
  function hias(durasi, geser, jumlah = 16) {
    const akar = $("#hias");
    const r = rnd(9);
    const jenis = ["bulat", "cincin", "kotak", "teal"];
    for (let i = 0; i < jumlah; i++) {
      const z = r();
      const u = 26 + z * z * 150;
      const kiri = i % 2 ? 470 + r() * 280 : -60 + r() * 260;
      const w = E(akar, "div", null, null, { left: kiri + "px", top: 20 + ((i * 83) % 1180) + "px", width: u + "px", height: u + "px", opacity: 0.2 + r() * 0.26, filter: z > 0.72 ? "blur(9px)" : z < 0.2 ? "blur(2.5px)" : "none" });
      const e = E(w, "i", jenis[i % 4]);
      tl.fromTo(e, { y: 60 + z * 90, rotation: -30 }, { y: -90 - z * 160, rotation: 80 + r() * 120, duration: durasi, ease: "none" }, 0);
      let x = 0;
      geser.forEach(([t, arah]) => {
        x += arah * (40 + z * 190);
        tl.to(w, { x, duration: 0.85, ease: "power3.inOut" }, t);
      });
    }
  }

  return { gambar, ubin, layar, klip, muncul, hilang, pose, angkat, gembok, denyut, hias };
}
