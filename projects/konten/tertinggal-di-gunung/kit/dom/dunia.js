// Dunia jalan TrueHabit dan maskot bermobil. Semua lapisan bergerak dari satu angka jarak, jadi selalu serempak.
export function createDunia({ tl, E, rnd }) {
  const gsap = window.gsap;
  const uri = (svg) => `url("data:image/svg+xml,${encodeURIComponent(svg)}")`;

  /* Bukit berulang tanpa sambungan: gelombang dengan jumlah putaran bulat. */
  function bukit(w, h, dasar, gel, isi, tambahan = "") {
    const y = (x) => gel.reduce((s, [a, k, f]) => s + a * Math.sin((x / w) * Math.PI * 2 * k + f), dasar);
    let d = `M0 ${y(0).toFixed(1)}`;
    for (let x = 12; x <= w; x += 12) d += `L${x} ${y(x).toFixed(1)}`;
    return { y, svg: `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}">${isi}<path d="${d}V${h}H0Z" fill="url(#g)"/>${tambahan}</svg>` };
  }
  const pohon = (x, y, s, a, b) =>
    `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-4" y="-34" width="8" height="38" rx="3" fill="#8a5a34"/><circle cx="0" cy="-58" r="30" fill="${a}"/><circle cx="-9" cy="-66" r="15" fill="${b}" opacity=".55"/></g>`;
  const rumah = (x, y, s) =>
    `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-34" y="-46" width="68" height="50" rx="5" fill="#fff6e6"/><path d="M-44 -44L0 -82L44 -44Z" fill="#e2622b" stroke="#e2622b" stroke-width="6" stroke-linejoin="round"/><rect x="-9" y="-26" width="18" height="30" rx="4" fill="#f59a2e"/><rect x="-28" y="-34" width="14" height="13" rx="3" fill="#8fd3cc"/><rect x="14" y="-34" width="14" height="13" rx="3" fill="#8fd3cc"/></g>`;

  const G = (a, b) => `<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs>`;
  const jauh = bukit(1440, 420, 130, [[46, 2, 0.4], [20, 5, 1.9]], G("#ffc27a", "#ffb05a"));
  const tengah = bukit(1440, 420, 120, [[38, 3, 2.2], [16, 7, 0.6]], G("#fb9f45", "#f48b2c"));
  const T = [];
  [[70, 1, 0], [190, 0.72, 1], [330, 1.05, 0], [455, 0.8, 0], [700, 0.95, 1], [820, 0.7, 0], [1010, 1.1, 0], [1130, 0.78, 1], [1330, 0.9, 0]].forEach(([x, s, n]) => T.push(pohon(x, tengah.y(x) + 6, s, n ? "#2f9c8c" : "#37b3a0", "#8fe0cf")));
  [[575, 1], [1230, 0.92]].forEach(([x, s]) => T.push(rumah(x, tengah.y(x) + 8, s)));
  const tengahSvg = tengah.svg.replace(/<path/, T.join("") + "<path");

  /** atas = tinggi garis cakrawala (px). */
  function jalan(parent, cakrawala = 700) {
    const r = E(parent, "div", "jalan");
    E(r, "div", "langit");
    const sinar = E(r, "div", "sinar", null, { top: cakrawala - 760 + "px" });
    const surya = E(r, "div", "surya", null, { top: cakrawala - 330 + "px" });
    const awan = E(r, "div", "awan", "<i></i><i></i><i></i><i></i>");
    const a = E(r, "div", "bukit", null, { top: cakrawala - 150 + "px", backgroundImage: uri(jauh.svg) });
    const b = E(r, "div", "bukit", null, { top: cakrawala - 66 + "px", backgroundImage: uri(tengahSvg) });
    const tanah = E(r, "div", "tanah", null, { top: cakrawala + 190 + "px" });
    const aspal = E(r, "div", "aspal", '<div class="tepi"></div><div class="garis"></div><div class="tepi bawah"></div>', { top: cakrawala + 130 + "px" });
    const lesat = E(r, "div", "lesat", null, { top: cakrawala - 40 + "px" });
    const acak = rnd(77);
    for (let i = 0; i < 9; i++) E(lesat, "i", null, null, { top: Math.round(acak() * 520) + "px", left: Math.round(acak() * 900) + "px", width: 90 + Math.round(acak() * 190) + "px" });
    gsap.set(lesat, { autoAlpha: 0 });
    let d = 0;
    const lapis = [[a, 0.1], [b, 0.26], [aspal.querySelector(".garis"), 1]];
    for (const [e] of lapis) gsap.set(e, { backgroundPosition: "0px 0px" });
    /** Menambah jarak tempuh dari detik t0 sampai t1. Panggil berurutan. */
    function gerak(t0, t1, jarak, ease = "none") {
      for (const [e, f] of lapis)
        tl.fromTo(e, { backgroundPosition: `${(d * f).toFixed(2)}px 0px` }, { backgroundPosition: `${((d + jarak) * f).toFixed(2)}px 0px`, duration: t1 - t0, ease, immediateRender: false }, t0);
      d += jarak;
    }
    function ngebut(t0, t1) {
      tl.fromTo(lesat, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.18, ease: "none", immediateRender: false }, t0);
      tl.to(lesat, { autoAlpha: 0, duration: 0.25, ease: "none" }, t1 - 0.25);
      [...lesat.children].forEach((e, i) => {
        const n = Math.max(1, Math.round((t1 - t0) / (0.34 + (i % 3) * 0.07)));
        tl.fromTo(e, { x: -900 }, { x: 900, duration: (t1 - t0) / n, repeat: n - 1, ease: "none", immediateRender: false }, t0);
      });
    }
    tl.fromTo(sinar, { rotation: 0 }, { rotation: 40, duration: 60, ease: "none" }, 0);
    [...awan.children].forEach((e, i) => tl.fromTo(e, { x: -30 * i }, { x: 260 + i * 60, duration: 60, ease: "none" }, 0));
    return { r, surya, awan, gerak, ngebut };
  }

  /** Maskot di mobil. (x, y) = titik tengah kontak roda; lebar = lebar gambar 1024 px. */
  function mobil(parent, x, y, lebar) {
    const k = lebar / 1024;
    const m = E(parent, "div", "mobil", null, { left: x + "px", top: y + "px" });
    const skala = E(m, "div", "mobil-skala", null, { transform: `translate(${-520 * k}px, ${-905 * k}px) scale(${k})` });
    const src = (n) => `assets/images/maskot/${n}.webp`;
    const gbr = (p, n, cls) => {
      const i = E(p, "img", cls || "lap");
      i.src = src(n);
      return i;
    };
    const bayang = gbr(skala, "bayang");
    const badan = E(skala, "div", "mobil-badan");
    gbr(badan, "badan");
    const roda = [[585, 861.7, 40, 0.52, "pelek1"], [802.3, 802, 34, 0.508, "pelek2"]].map(([cx, cy, r, s, n]) => {
      const w = E(badan, "div", "pelek", null, { left: Math.round(cx) - r + "px", top: Math.round(cy) - r + "px", width: 2 * r + "px", height: 2 * r + "px", transform: `scaleX(${s})` });
      const p = E(w, "div", "putar");
      const i = gbr(p, n, "pelek-gbr");
      i.style.transform = `scaleX(${1 / s})`;
      return p;
    });
    const tangan = gbr(badan, "tangan", "lap tangan");
    gbr(badan, "manset");
    const lampu = [[202.7, 749.5], [444.5, 773.6]].map(([lx, ly]) => E(badan, "div", "lampu", null, { left: lx + "px", top: ly + "px" }));
    gsap.set(lampu, { opacity: 0, scale: 0.6 });
    const debu = E(m, "div", "debu");
    let putar = 0;
    return {
      m,
      badan,
      bayang,
      /** Roda berputar sejauh jarak jalan yang sama; berhenti selalu di putaran penuh supaya cahayanya wajar. */
      roda(t0, t1, putaran, ease = "none") {
        for (const p of roda) tl.fromTo(p, { rotation: -360 * putar }, { rotation: -360 * (putar + putaran), duration: t1 - t0, ease, immediateRender: false }, t0);
        putar += putaran;
      },
      guncang(t0, t1, tinggi = 5) {
        const n = Math.max(2, Math.round((t1 - t0) / 0.13));
        const n2 = n % 2 ? n + 1 : n;
        tl.fromTo(badan, { y: 0, rotation: 0 }, { y: -tinggi, rotation: 0.35, duration: (t1 - t0) / n2, yoyo: true, repeat: n2 - 1, ease: "sine.inOut", immediateRender: false }, t0);
      },
      /** Badan menukik saat mengerem lalu memantul. */
      rem(t) {
        tl.fromTo(badan, { rotation: 0, y: 0 }, { rotation: -3.4, y: 7, duration: 0.16, ease: "power2.out", immediateRender: false }, t);
        tl.to(badan, { rotation: 0, y: 0, duration: 0.75, ease: "elastic.out(1.1,0.42)" }, t + 0.16);
        const acak = rnd(Math.round(t * 100));
        for (let i = 0; i < 9; i++) {
          const s = 34 + acak() * 58;
          const e = E(debu, "i", null, null, { width: s + "px", height: s + "px", left: lebar * (0.2 + acak() * 0.18) + "px", top: -s * 0.6 + "px" });
          gsap.set(e, { autoAlpha: 0 });
          const a = t - 0.1 + acak() * 0.22;
          tl.fromTo(e, { autoAlpha: 0.95, x: 0, y: 0, scale: 0.3 }, { autoAlpha: 0, x: 70 + acak() * 190, y: -30 - acak() * 120, scale: 1.5, duration: 0.75 + acak() * 0.35, ease: "power2.out", immediateRender: false }, a);
        }
      },
      /** Melambaikan telapak tangan. */
      lambai(t0, kali = 5) {
        gsap.set(tangan, { transformOrigin: "726.7px 558.7px" });
        tl.fromTo(tangan, { rotation: 0 }, { rotation: -16, duration: 0.14, ease: "sine.out", immediateRender: false }, t0);
        tl.fromTo(tangan, { rotation: -16 }, { rotation: 13, duration: 0.17, yoyo: true, repeat: kali * 2 - 1, ease: "sine.inOut", immediateRender: false }, t0 + 0.14);
        tl.to(tangan, { rotation: 0, duration: 0.16, ease: "sine.inOut" }, t0 + 0.14 + 0.17 * kali * 2);
      },
      kedip(t, kali = 2) {
        for (let i = 0; i < kali; i++) {
          tl.fromTo(lampu, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1.15, duration: 0.08, ease: "power2.out", immediateRender: false }, t + i * 0.24);
          tl.to(lampu, { opacity: 0, scale: 0.8, duration: 0.14, ease: "power1.in" }, t + i * 0.24 + 0.09);
        }
      },
      sorot(t0, t1) {
        tl.to(lampu, { opacity: 0.85, scale: 1, duration: 0.25 }, t0);
        tl.to(lampu, { opacity: 0, duration: 0.3 }, t1);
      },
    };
  }
  return { jalan, mobil };
}
