// Layar yang bukan halaman Flutter: layar pengingat native (ukuran persis BlockOverlay.kt), layar utama HP, dan feed video netral.
export function createLayar({ tl, E }) {
  const gsap = window.gsap;
  const I = {
    main: "M8 5v14l11-7z",
    obrol: "M20 2H4c-1.100 0-2 .9-2 2v18l4-4h14c1.100 0 2-.9 2-2V4c0-1.100-.9-2-2-2z",
    film: "M4 6.500A2.500 2.500 0 0 1 6.500 4h11A2.500 2.500 0 0 1 20 6.500v9A2.500 2.500 0 0 1 17.500 18h-11A2.500 2.500 0 0 1 4 15.500zM10 8v6l5-3zM8 20h8v1.500H8z",
    foto: "M21 19V5c0-1.100-.9-2-2-2H5c-1.100 0-2 .9-2 2v14c0 1.100.9 2 2 2h14c1.100 0 2-.9 2-2zM8.500 13.500l2.500 3.010L14.500 12l4.500 6H5z",
    musik: "M12 3v10.550c-.590-.340-1.270-.550-2-.550-2.210 0-4 1.790-4 4s1.790 4 4 4 4-1.790 4-4V7h4V3z",
    kamera: "M9 2L7.170 4H4c-1.100 0-2 .9-2 2v12c0 1.100.9 2 2 2h16c1.100 0 2-.9 2-2V6c0-1.100-.9-2-2-2h-3.170L15 2zm3 15a5 5 0 1 1 0-10 5 5 0 0 1 0 10z",
    surat: "M20 4H4c-1.100 0-2 .9-2 2v12c0 1.100.9 2 2 2h16c1.100 0 2-.9 2-2V6c0-1.100-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5z",
    telepon: "M6.620 10.790c1.440 2.830 3.760 5.140 6.590 6.590l2.200-2.200c.270-.270.670-.360 1.020-.240 1.120.370 2.330.570 3.570.570.550 0 1 .450 1 1V20c0 .550-.450 1-1 1C10.610 21 3 13.390 3 4c0-.550.450-1 1-1h3.500c.550 0 1 .450 1 1 0 1.250.200 2.450.570 3.570.110.350.030.740-.250 1.020z",
    jam: "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm4.200 14.200L11 13V7h1.500v5.200l4.500 2.700z",
    hati: "M12 21.350l-1.450-1.320C5.400 15.360 2 12.280 2 8.500 2 5.420 4.420 3 7.500 3c1.740 0 3.410.810 4.500 2.090C13.090 3.810 14.760 3 16.500 3 19.580 3 22 5.420 22 8.500c0 3.780-3.400 6.860-8.550 11.540z",
    panah: "M14 9V5l7 7-7 7v-4.100c-5 0-8.500 1.600-11 5.100 1-5 4-10 11-11z",
    gembok: "M18 8h-1V6A5 5 0 0 0 7 6v2H6a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V10a2 2 0 0 0-2-2zm-6 9a2 2 0 1 1 0-4 2 2 0 0 1 0 4zM9 8V6a3 3 0 0 1 6 0v2z",
  };
  const svg = (n, f = "#fff") => `<svg viewBox="0 0 24 24"><path d="${I[n]}" fill="${f}"/></svg>`;

  const APP = [
    ["Kamera", "kamera", "#5d6b82,#38445a"], ["Galeri", "foto", "#38c172,#1f8f5a"], ["Musik", "musik", "#a78bfa,#6d4fe0"], ["Jam", "jam", "#64748b,#334155"],
    ["Media Sosial", "obrol", "#7c83ff,#4f46e5"], ["Video Pendek", "main", "#ff5f7e,#d61f55"], ["Film", "film", "#38bdf8,#2563eb"], ["Surat", "surat", "#fbbf24,#ea8a0a"],
  ];
  /** Layar utama HP netral. `ikon[nama]` dipakai untuk menempel gembok atau centang. */
  function utama(layar, jam) {
    const r = E(layar, "div", "utama");
    E(r, "div", "utama-jam", jam);
    E(r, "div", "utama-tgl", "Kamis");
    const ikon = {};
    APP.forEach(([nama, ic, w], i) => {
      const a = E(r, "div", "app", `<div class="kotak" style="background:linear-gradient(140deg,${w})">${svg(ic)}<div class="kunci">${svg("gembok")}</div><div class="buka">\u2713</div></div><span>${nama}</span>`, {
        left: 18 + (i % 4) * 86 + "px",
        top: 400 + Math.floor(i / 4) * 118 + "px",
      });
      ikon[nama] = a;
    });
    const dok = E(r, "div", "dok");
    [["telepon", "#34d399,#0f9f6e"], ["surat", "#60a5fa,#2563eb"], ["kamera", "#94a3b8,#475569"]].forEach(([ic, w]) => E(dok, "div", "kotak", svg(ic), { background: `linear-gradient(140deg,${w})` }));
    gsap.set(r.querySelectorAll(".kunci,.buka"), { autoAlpha: 0 });
    return { r, ikon };
  }

  /** Feed video pendek tiruan yang netral. */
  function feed(layar, t0, t1) {
    const r = E(layar, "div", "feed", '<div class="gelombang"></div><i class="b1"></i><i class="b2"></i><i class="b3"></i>');
    const sisi = E(r, "div", "feed-sisi");
    ["hati", "obrol", "panah"].forEach((n) => E(sisi, "div", null, svg(n)));
    E(r, "div", "feed-teks", "<u></u><u></u><s></s>");
    const p = E(r, "div", "feed-maju", "<i></i>");
    tl.fromTo(p.firstChild, { scaleX: 0 }, { scaleX: 1, duration: t1 - t0, ease: "none", immediateRender: false }, t0);
    const n = Math.max(1, Math.round((t1 - t0) / 0.45));
    r.querySelectorAll(":scope > i").forEach((e, i) => tl.fromTo(e, { y: 0, scale: 1 }, { y: [-120, 90, -70][i], scale: [1.25, 0.8, 1.35][i], duration: (t1 - t0) / n, yoyo: true, repeat: n - 1, ease: "sine.inOut", immediateRender: false }, t0));
    tl.fromTo(sisi.firstChild, { scale: 1 }, { scale: 1.3, duration: 0.16, yoyo: true, repeat: 3, ease: "power1.inOut", immediateRender: false }, t0 + 0.05);
    return r;
  }

  /** Layar pengingat asli: semua angka dalam dp. Mengembalikan wadah video karakternya. */
  function pengingat(layar) {
    const r = E(layar, "div", "ov");
    const redup = E(r, "div", "ov-redup");
    const k = E(r, "div", "ov-kartu",
      '<div class="ov-judul">Akses ke Video Pendek Dikunci</div><div class="ov-sub">Mode Fokus TrueHabit sedang berjalan.</div><div class="ov-video"></div>' +
      '<div class="ov-tugas">Selesaikan dulu: Baca Buku, Merapikan Kamar (+2 lainnya)</div><div class="ov-tutup">Tutup</div><div class="ov-kerja">Kerjakan Tugas</div>');
    const ic = E(k, "div", "ov-ikon", `<div class="kotak" style="background:linear-gradient(140deg,#ff5f7e,#d61f55)">${svg("main")}</div>`);
    return { r, redup, kartu: k, ikon: ic, video: k.querySelector(".ov-video"), kerja: k.querySelector(".ov-kerja") };
  }
  /** Masuk persis seperti di aplikasi: pudar 250 ms, naik 50 dp dan membesar .9 ke 1 dalam 350 ms dengan pantulan. */
  function pengingatMasuk(o, t) {
    tl.fromTo(o.redup, { opacity: 0 }, { opacity: 1, duration: 0.25, ease: "none" }, t);
    tl.fromTo(o.kartu, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.2, ease: "none" }, t);
    tl.fromTo(o.kartu, { y: 50, scale: 0.9 }, { y: 0, scale: 1, duration: 0.35, ease: "back.out(1.7)" }, t);
    tl.fromTo(o.ikon, { scale: 1 }, { scale: 1.05, duration: 0.6, yoyo: true, repeat: 7, ease: "sine.inOut" }, t + 0.4);
  }
  return { svg, utama, feed, pengingat, pengingatMasuk };
}
