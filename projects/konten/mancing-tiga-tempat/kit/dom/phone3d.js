// HP 3D untuk lapisan HTML: badan bertebal, kartu yang keluar dari layar, dan jari yang mengetuk.
// Gaya: phone3d.css. Jangan menganimasikan opacity pada `hp.p`: opacity meratakan 3D-nya. Geser keluar layar saja.
export function createPhone3D({ tl, E }) {
  const gsap = window.gsap;
  const TANGAN =
    '<svg viewBox="4 5 17 20"><path d="M18.84 15.87l-4.54-2.26c-.17-.07-.35-.11-.54-.11H13v-6c0-.83-.67-1.5-1.5-1.5S10 6.67 10 7.5v10.74l-3.43-.72c-.08-.01-.15-.03-.24-.03-.31 0-.59.13-.79.33l-.79.8 4.94 4.94c.27.27.65.44 1.06.44h6.79c.75 0 1.33-.55 1.44-1.28l.75-5.27c.01-.07.02-.14.02-.2 0-.62-.38-1.16-.91-1.38z" fill="#fff" stroke="#2c2623" stroke-width=".75" stroke-linejoin="round"/></svg>';

  /** `gelap`: cahaya oranye di belakang HP, untuk latar gelap. */
  function ponsel(parent, x, y, { gelap = false, tebal = 7 } = {}) {
    const p = E(parent, "div", "p3" + (gelap ? " gelap" : ""), null, { left: x + "px", top: y + "px" });
    const bayang = E(p, "div", "p3-bayang", null, { transform: `translateZ(${-tebal * 2.6 - 26}px)` });
    for (let i = tebal; i >= 1; i--) E(p, "div", "p3-tebal", null, { transform: `translateZ(${-i * 2.6}px)` });
    const badan = E(p, "div", "p3-badan");
    const layar = E(badan, "div", "p3-layar");
    const kilau = E(layar, "div", "p3-kilau", null, { zIndex: 30 });
    E(badan, "div", "p3-kamera");
    const depan = E(p, "div", "p3-depan");
    gsap.set(p, { transformPerspective: 1500, transformStyle: "preserve-3d" });
    return { p, bayang, badan, layar, kilau, depan };
  }

  /** Baris status netral di atas gambar layar aplikasi. */
  function status(layar, jam, putih = false) {
    const s = E(layar, "div", "p3-status" + (putih ? " putih" : ""), `<b>${jam}</b>`, { zIndex: 20 });
    s.insertAdjacentHTML(
      "beforeend",
      '<svg viewBox="0 0 52 14" fill="currentColor"><path d="M0 13h2.6V9H0zM4 13h2.6V6.4H4zM8 13h2.6V3.6H8zM12 13h2.6V1H12z"/><path d="M24.5 3.2c2.2 0 4.2.9 5.7 2.3l1.4-1.6A10.3 10.3 0 0 0 24.5 1c-2.7 0-5.2 1.1-7.1 2.9l1.4 1.6a8.200 8.200 0 0 1 5.700-2.300zm0 4c1.200 0 2.200.4 3 1.200l1.400-1.600a6.300 6.300 0 0 0-8.800 0l1.400 1.600c.8-.8 1.800-1.200 3-1.200zm-1.700 3.500 1.700 2 1.700-2a2.300 2.300 0 0 0-3.400 0z"/><rect x="36" y="2" width="13.500" height="10" rx="2.600" fill="none" stroke="currentColor" stroke-width="1.300"/><rect x="38" y="4" width="8" height="6" rx="1.200"/><rect x="50.300" y="5.200" width="1.500" height="3.600" rx=".7"/></svg>'
    );
    return s;
  }

  function isi(layar, src) {
    const i = E(layar, "img", "isi");
    i.src = src;
    return i;
  }

  /** Kilau yang menyapu layar saat HP berputar. */
  function sapu(hp, t, d = 0.9) {
    tl.fromTo(hp.kilau, { x: 0 }, { x: 820, duration: d, ease: "power1.inOut", immediateRender: false }, t);
  }

  /** Jari masuk, menekan (x,y) pada detik t, lalu pergi. `z` = jarak di depan layar.
   *  `lanjut` = [[x,y,t], ...] ketukan berikutnya oleh jari yang sama. */
  function tekan(parent, x, y, t, { dari = [130, 190], z = 46, tahan = 0.26, warna, s = 1, lanjut = [] } = {}) {
    const j = E(parent, "div", "jari", TANGAN, { left: x + "px", top: y + "px", zIndex: 41 });
    gsap.set(j, { z, scale: s });
    const riak = (rx, ry, rt) => {
      const r = E(parent, "div", "jari-riak", "<i></i><i></i>", { left: rx + "px", top: ry + "px", zIndex: 40 });
      gsap.set(r, { z: z - 2, scale: s });
      [...r.children].forEach((e, i) => {
        if (warna) Object.assign(e.style, { borderColor: warna, background: "transparent" });
        gsap.set(e, { autoAlpha: 0 });
        tl.fromTo(e, { autoAlpha: 0.95, scale: 0.3 }, { autoAlpha: 0, scale: 1.5 - i * 0.35, duration: 0.55, ease: "power2.out", immediateRender: false }, rt + i * 0.09);
      });
    };
    tl.fromTo(j, { autoAlpha: 0, x: dari[0], y: dari[1], rotation: 10 }, { autoAlpha: 1, x: 0, y: 0, rotation: -8, duration: 0.42, ease: "power3.out" }, t - 0.5);
    let akhir = t, px = 0, py = 0;
    [[x, y, t], ...lanjut].forEach(([nx, ny, nt], i) => {
      if (i) tl.to(j, { x: nx - x, y: ny - y, duration: Math.min(0.34, nt - akhir - 0.28), ease: "power2.inOut" }, nt - 0.08 - Math.min(0.34, nt - akhir - 0.28));
      tl.to(j, { scale: 0.84 * s, duration: 0.09, ease: "power2.in" }, nt - 0.07);
      tl.to(j, { scale: s, duration: 0.2, ease: "back.out(2)" }, nt + 0.05);
      riak(nx, ny, nt);
      [akhir, px, py] = [nt, nx - x, ny - y];
    });
    tl.to(j, { autoAlpha: 0, x: px + dari[0] * 0.7, y: py + dari[1] * 0.7, duration: 0.3, ease: "power2.in" }, akhir + tahan);
  }

  /** Sorotan lembut: sekelilingnya meredup dan cincinnya selalu di LUAR kotak, jadi tulisan tidak pernah tercoret.
   *  daftar = [[detik, [x, y, w, h], sudut], ...] dalam px layar HP. Saat berpindah, cincinnya padam dulu. */
  function sorot(hp, daftar, akhir, { warna = "#ffa726", jarak = 4 } = {}) {
    const e = E(hp.layar, "div", "p3-sorot", null, { zIndex: 25 });
    const c = E(e, "div", "cincin");
    c.style.setProperty("--w", warna);
    const bentuk = ([x, y, w, h], r) => ({ left: x - jarak, top: y - jarak, width: w + 2 * jarak, height: h + 2 * jarak, borderRadius: r + jarak });
    daftar.forEach(([t, k, r = 16], i) => {
      if (i) {
        tl.to(c, { opacity: 0, duration: 0.08, ease: "none" }, t);
        tl.to(e, { ...bentuk(k, r), duration: 0.42, ease: "power3.inOut" }, t);
        tl.to(c, { opacity: 1, duration: 0.16, ease: "none" }, t + 0.36);
        return;
      }
      gsap.set(e, { autoAlpha: 0, ...bentuk(k, r) });
      tl.to(e, { autoAlpha: 1, duration: 0.22, ease: "none" }, t);
      tl.fromTo(c, { opacity: 0, scale: 1.05 }, { opacity: 1, scale: 1, duration: 0.34, ease: "back.out(2)" }, t + 0.08);
    });
    tl.to(e, { autoAlpha: 0, duration: 0.2, ease: "none" }, akhir - 0.2);
    return e;
  }

  return { ponsel, status, isi, sapu, tekan, sorot };
}
