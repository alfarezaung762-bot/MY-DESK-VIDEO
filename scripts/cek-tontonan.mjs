// Mengukur apakah sebuah video cukup hidup untuk ditonton: node scripts/cek-tontonan.mjs <video.mp4>
// Yang diukur: pergantian gambar, bagian terlalu lama tanpa potongan, gambar nyaris diam, dan bagian gelap.
// Angka ini hanya penunjuk tempat yang perlu dilihat; bukan ramalan jumlah penonton.
import { spawn } from "node:child_process";

const video = process.argv[2];
if (!video) { console.error("Pakai: node scripts/cek-tontonan.mjs <video.mp4>"); process.exit(1); }
const FPS = 10, W = 90, H = 85, N = W * H * 3;
// Caption dan bilah atas dipotong supaya teks yang berganti tidak dihitung sebagai gerakan.
const p = spawn("ffmpeg", ["-v", "error", "-hwaccel", "auto", "-i", video, "-an", "-vf", `fps=${FPS},crop=iw:ih*0.53:0:ih*0.15,scale=${W}:${H}`, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]);
let sisa = Buffer.alloc(0), lama = null, galat = "";
const beda = [], terang = [];
p.stderr.on("data", (d) => (galat += d));
p.stdout.on("data", (d) => {
  sisa = Buffer.concat([sisa, d]);
  while (sisa.length >= N) {
    const f = Buffer.from(sisa.subarray(0, N));
    sisa = sisa.subarray(N);
    let s = 0, l = 0;
    for (let i = 0; i < N; i++) { l += f[i]; if (lama) s += Math.abs(f[i] - lama[i]); }
    beda.push(lama ? s / N : 0);
    terang.push(l / N);
    lama = f;
  }
});
p.on("close", (kode) => {
  if (kode || !beda.length) { console.error("Gagal membaca video:", galat.slice(-300)); process.exit(1); }
  const d = (i) => (i / FPS).toFixed(1), total = beda.length / FPS;
  const med = (a) => [...a].sort((x, y) => x - y)[a.length >> 1] ?? 0;
  // Potongan: lonjakan yang jauh di atas gerakan di sekitarnya.
  const potong = [];
  for (let i = 1; i < beda.length; i++) {
    const sekitar = med(beda.slice(Math.max(1, i - 6), i + 7).filter((_, k, a) => a.length));
    if (beda[i] > 14 && beda[i] > sekitar * 3 && beda[i] >= beda[i - 1] && (!potong.length || i - potong.at(-1) > 3)) potong.push(i);
  }
  const batas = [0, ...potong, beda.length], shot = batas.slice(1).map((b, i) => [batas[i], b]);
  const rentang = (cocok, min) => {
    const hasil = [];
    for (let i = 0, a = -1; i <= beda.length; i++) {
      if (i < beda.length && cocok(i)) { if (a < 0) a = i; }
      else { if (a >= 0 && i - a >= min * FPS) hasil.push(`${d(a)}-${d(i)}`); a = -1; }
    }
    return hasil;
  };
  const gerak = (a, b) => med(beda.slice(a + 1, b).filter((_, i) => !potong.includes(a + 1 + i)));
  const tulis = (n, x) => console.log(`${n.padEnd(34)}: ${x}`);
  console.log(video.split(/[\\/]/).pop());
  tulis("durasi", `${total.toFixed(1)} dtk`);
  tulis("potongan gambar", `${potong.length}, rata-rata tiap ${(total / shot.length).toFixed(1)} dtk`);
  tulis("potongan di 5 detik pertama", potong.filter((i) => i <= 5 * FPS).map(d).join(", ") || "tidak ada");
  tulis("gerak 3 detik pertama / seluruhnya", `${gerak(0, 3 * FPS).toFixed(1)} / ${gerak(0, beda.length).toFixed(1)}`);
  tulis("lebih dari 6 dtk tanpa potongan", shot.filter(([a, b]) => b - a > 6 * FPS).map(([a, b]) => `${d(a)}-${d(b)}`).join(", ") || "tidak ada");
  tulis("nyaris diam (1,5 dtk ke atas)", rentang((i) => i > 0 && beda[i] < 0.5, 1.5).join(", ") || "tidak ada");
  tulis("gelap (2 dtk ke atas)", rentang((i) => terang[i] < 45, 2).join(", ") || "tidak ada");
});
