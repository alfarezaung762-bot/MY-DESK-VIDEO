// Generator sprite modular v2 untuk rig 2D-in-3D:
// 1. 3 sudut pandang (depan, samping/3-4 profil, belakang) -> bebas moonwalking!
// 2. Pakaian bermotif & berlapis keren (kemeja flanel kotak-kotak terbuka atas kaus putih + gesper emas,
//    batik marun-emas + peci garis emas, tunik oranye motif bunga + hijab krem berpin, flanel merah-hitam).
// 3. Sprite kerumunan utuh (crowd_1..4) untuk instancing skala massal 50-100+ warga.
// 4. Papan & properti lokal Indonesia (warung Bu Tini, rencengan saset, surat peringatan tajam, HP berita).
// Skala seragam: 0.001875 m/px (tinggi dewasa ~1,65 m).
import { createRequire } from "node:module";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const P = path.dirname(fileURLToPath(import.meta.url));
const PROJ = path.resolve(P, "..");
const ROOT = path.resolve(PROJ, "../../..");
const OUT = path.join(PROJ, "blender/sprites");
fs.mkdirSync(OUT, { recursive: true });

const butuh = createRequire(path.join(ROOT, "runtimes/hyperframes/package.json"));
const puppeteer = await import(pathToFileURL(butuh.resolve("puppeteer-core")).href);
const akar = path.join(os.homedir(), ".cache/hyperframes/chrome");
const exe = fs.readdirSync(akar, { recursive: true }).find((f) => f.endsWith("chrome-headless-shell.exe"));

const browser = await (puppeteer.default ?? puppeteer).launch({
  executablePath: path.join(akar, exe),
  headless: "shell",
  args: ["--allow-file-access-from-files", "--hide-scrollbars"],
});

async function renderSvg(name, w, h, svg, bg = "transparent") {
  const page = await browser.newPage();
  await page.setViewport({ width: w, height: h, deviceScaleFactor: 1 });
  await page.setContent(`<!DOCTYPE html><html><head><meta charset="utf-8"><style>
    *{margin:0;padding:0;box-sizing:border-box}
    html,body{width:${w}px;height:${h}px;background:${bg};overflow:hidden}
    svg{display:block}
  </style></head><body>${svg}</body></html>`);
  await page.screenshot({ path: path.join(OUT, name), type: "png", omitBackground: bg === "transparent" });
  await page.close();
}

const OUTL = "#1E1815";

// Pattern SVG flanel kotak-kotak biru-teal-navy & merah-hitam
const flanelTealDefs = `
  <pattern id="flTeal" width="44" height="44" patternUnits="userSpaceOnUse">
    <rect width="44" height="44" fill="#1F7A8C"/>
    <rect x="0" y="0" width="22" height="44" fill="#134C5C" opacity="0.55"/>
    <rect x="0" y="0" width="44" height="22" fill="#2AA4B8" opacity="0.45"/>
    <line x1="22" y1="0" x2="22" y2="44" stroke="#F4EFE6" stroke-width="2.5" opacity="0.72"/>
    <line x1="0" y1="22" x2="44" y2="22" stroke="#F4EFE6" stroke-width="2.5" opacity="0.72"/>
    <line x1="11" y1="0" x2="11" y2="44" stroke="#FFD23F" stroke-width="1.6" opacity="0.55"/>
    <line x1="0" y1="11" x2="44" y2="11" stroke="#FFD23F" stroke-width="1.6" opacity="0.55"/>
  </pattern>`;

const flanelRedDefs = `
  <pattern id="flRed" width="40" height="40" patternUnits="userSpaceOnUse">
    <rect width="40" height="40" fill="#A62626"/>
    <rect x="0" y="0" width="20" height="40" fill="#1D1919" opacity="0.58"/>
    <rect x="0" y="0" width="40" height="20" fill="#D13C3C" opacity="0.42"/>
    <line x1="20" y1="0" x2="20" y2="40" stroke="#F3E7D3" stroke-width="2" opacity="0.48"/>
    <line x1="0" y1="20" x2="40" y2="20" stroke="#F3E7D3" stroke-width="2" opacity="0.48"/>
  </pattern>`;

const batikMaroonDefs = `
  <pattern id="batikM" width="38" height="38" patternUnits="userSpaceOnUse">
    <rect width="38" height="38" fill="#6E202C"/>
    <path d="M19 3 L32 19 L19 35 L6 19 Z" fill="none" stroke="#EAB854" stroke-width="2.6" opacity="0.88"/>
    <ellipse cx="19" cy="19" rx="5.5" ry="7.5" fill="#FFD268" opacity="0.82"/>
    <circle cx="0" cy="0" r="3.2" fill="#F6E9CE" opacity="0.72"/>
    <circle cx="38" cy="0" r="3.2" fill="#F6E9CE" opacity="0.72"/>
    <circle cx="0" cy="38" r="3.2" fill="#F6E9CE" opacity="0.72"/>
    <circle cx="38" cy="38" r="3.2" fill="#F6E9CE" opacity="0.72"/>
  </pattern>`;

const tunikBungaDefs = `
  <pattern id="tunikO" width="42" height="42" patternUnits="userSpaceOnUse">
    <rect width="42" height="42" fill="#D96B2B"/>
    <circle cx="14" cy="14" r="5" fill="#FFE8C2" opacity="0.82"/>
    <circle cx="14" cy="14" r="2.2" fill="#9E3B16"/>
    <circle cx="34" cy="30" r="4.5" fill="#FFE8C2" opacity="0.75"/>
    <circle cx="34" cy="30" r="2" fill="#9E3B16"/>
    <circle cx="32" cy="10" r="2.5" fill="#FFD23F" opacity="0.8"/>
    <circle cx="8" cy="34" r="2.5" fill="#FFD23F" opacity="0.8"/>
  </pattern>`;

// -------------------- BADAN HERO (3 SUDUT) --------------------
const heroBadanDepan = `<svg width="320" height="340" viewBox="0 0 320 340" xmlns="http://www.w3.org/2000/svg">
  <defs>${flanelTealDefs}</defs>
  <rect x="138" y="14" width="44" height="50" rx="14" fill="#E8B486" stroke="${OUTL}" stroke-width="11"/>
  <!-- Celana chino gelap + sabuk kulit & gesper emas -->
  <rect x="86" y="232" width="148" height="72" rx="22" fill="#2A303C" stroke="${OUTL}" stroke-width="12"/>
  <rect x="82" y="232" width="156" height="22" rx="5" fill="#5A3921" stroke="${OUTL}" stroke-width="6"/>
  <rect x="142" y="229" width="36" height="28" rx="4" fill="#F2C14E" stroke="${OUTL}" stroke-width="5"/>
  <rect x="150" y="236" width="20" height="14" rx="2" fill="#5A3921"/>
  <!-- Kemeja flanel kotak-kotak terbuka atas kaus dalam putih -->
  <path d="M72 104 Q76 48 160 44 Q244 48 248 104 L252 226 Q252 242 232 242 L88 242 Q68 242 68 226 Z" fill="url(#flTeal)" stroke="${OUTL}" stroke-width="13" stroke-linejoin="round"/>
  <!-- Kaus dalam putih ber-rib di tengah -->
  <path d="M124 48 Q160 66 196 48 L194 238 L126 238 Z" fill="#F7F5F0" stroke="${OUTL}" stroke-width="6" stroke-linejoin="round"/>
  <line x1="146" y1="62" x2="146" y2="232" stroke="#D8D4CC" stroke-width="3" opacity="0.5"/>
  <line x1="174" y1="62" x2="174" y2="232" stroke="#D8D4CC" stroke-width="3" opacity="0.5"/>
  <!-- Kerah kemeja flanel kiri & kanan + saku dada berkancing -->
  <path d="M120 48 L134 94 L106 86 Z" fill="#134C5C" stroke="${OUTL}" stroke-width="5" stroke-linejoin="round"/>
  <path d="M200 48 L186 94 L214 86 Z" fill="#134C5C" stroke="${OUTL}" stroke-width="5" stroke-linejoin="round"/>
  <rect x="200" y="132" width="34" height="36" rx="4" fill="#196678" stroke="${OUTL}" stroke-width="5"/>
  <line x1="200" y1="142" x2="234" y2="142" stroke="${OUTL}" stroke-width="4"/>
  <circle cx="217" cy="148" r="3" fill="#FFD23F"/>
</svg>`;

const heroBadanSamping = `<svg width="300" height="340" viewBox="0 0 300 340" xmlns="http://www.w3.org/2000/svg">
  <defs>${flanelTealDefs}</defs>
  <rect x="128" y="14" width="44" height="50" rx="14" fill="#E8B486" stroke="${OUTL}" stroke-width="11"/>
  <rect x="92" y="232" width="116" height="72" rx="22" fill="#2A303C" stroke="${OUTL}" stroke-width="12"/>
  <rect x="88" y="232" width="124" height="22" rx="5" fill="#5A3921" stroke="${OUTL}" stroke-width="6"/>
  <rect x="164" y="229" width="30" height="28" rx="4" fill="#F2C14E" stroke="${OUTL}" stroke-width="5"/>
  <path d="M84 104 Q88 48 150 44 Q212 48 216 104 L218 226 Q218 242 198 242 L102 242 Q82 242 82 226 Z" fill="url(#flTeal)" stroke="${OUTL}" stroke-width="13" stroke-linejoin="round"/>
  <!-- Garis bukaan kemeja & kaus putih menghadap kanan -->
  <path d="M168 50 L198 54 L208 236 L170 236 Z" fill="#F7F5F0" stroke="${OUTL}" stroke-width="6" stroke-linejoin="round"/>
  <path d="M162 48 L176 92 L148 84 Z" fill="#134C5C" stroke="${OUTL}" stroke-width="5" stroke-linejoin="round"/>
</svg>`;

const heroBadanBelakang = `<svg width="320" height="340" viewBox="0 0 320 340" xmlns="http://www.w3.org/2000/svg">
  <defs>${flanelTealDefs}</defs>
  <rect x="138" y="14" width="44" height="50" rx="14" fill="#D5A072" stroke="${OUTL}" stroke-width="11"/>
  <!-- Celana belakang & sabuk tanpa gesper depan -->
  <rect x="86" y="232" width="148" height="72" rx="22" fill="#232833" stroke="${OUTL}" stroke-width="12"/>
  <rect x="82" y="232" width="156" height="20" rx="4" fill="#4A2E1A" stroke="${OUTL}" stroke-width="6"/>
  <line x1="160" y1="252" x2="160" y2="300" stroke="#181C24" stroke-width="6"/>
  <!-- Punggung kemeja flanel kotak-kotak + jahitan bahu (yoke) -->
  <path d="M72 104 Q76 48 160 44 Q244 48 248 104 L252 226 Q252 242 232 242 L88 242 Q68 242 68 226 Z" fill="url(#flTeal)" stroke="${OUTL}" stroke-width="13" stroke-linejoin="round"/>
  <path d="M76 106 Q160 116 244 106" fill="none" stroke="#103E4A" stroke-width="6"/>
  <line x1="160" y1="112" x2="160" y2="232" stroke="#103E4A" stroke-width="3.5" opacity="0.45"/>
</svg>`;

// -------------------- KEPALA HERO (3 SUDUT) --------------------
function kepalaHeroDepan(mode = "senyum") {
  let brows = `<path d="M120 130 L164 126" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>
               <path d="M196 126 L240 130" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>`;
  let eyes = `<ellipse cx="144" cy="166" rx="13" ry="18" fill="${OUTL}"/>
              <ellipse cx="149" cy="159" rx="4.5" ry="5.5" fill="#FFF"/>
              <ellipse cx="216" cy="166" rx="13" ry="18" fill="${OUTL}"/>
              <ellipse cx="221" cy="159" rx="4.5" ry="5.5" fill="#FFF"/>`;
  let mouth = `<path d="M146 218 Q182 242 214 216" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>`;
  let sweat = "";

  if (mode === "kedip") {
    eyes = `<path d="M128 168 Q144 177 160 168" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>
            <path d="M200 168 Q216 177 232 168" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>`;
  } else if (mode === "kaget") {
    brows = `<path d="M118 118 Q142 104 164 114" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>
             <path d="M196 114 Q218 104 242 118" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>`;
    eyes = `<ellipse cx="144" cy="164" rx="15" ry="20" fill="#FFF" stroke="${OUTL}" stroke-width="6"/>
            <circle cx="144" cy="165" r="8" fill="${OUTL}"/><circle cx="147" cy="161" r="3" fill="#FFF"/>
            <ellipse cx="216" cy="164" rx="15" ry="20" fill="#FFF" stroke="${OUTL}" stroke-width="6"/>
            <circle cx="216" cy="165" r="8" fill="${OUTL}"/><circle cx="219" cy="161" r="3" fill="#FFF"/>`;
    mouth = `<ellipse cx="180" cy="222" rx="18" ry="21" fill="#6F2323" stroke="${OUTL}" stroke-width="9"/>`;
  } else if (mode === "panik") {
    brows = `<path d="M118 114 L162 128" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>
             <path d="M242 114 L198 128" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>`;
    eyes = `<ellipse cx="144" cy="165" rx="16" ry="21" fill="#FFF" stroke="${OUTL}" stroke-width="6"/>
            <circle cx="144" cy="166" r="6" fill="${OUTL}"/>
            <ellipse cx="216" cy="165" rx="16" ry="21" fill="#FFF" stroke="${OUTL}" stroke-width="6"/>
            <circle cx="216" cy="166" r="6" fill="${OUTL}"/>`;
    mouth = `<path d="M148 216 Q180 202 212 216 L206 244 Q180 236 154 244 Z" fill="#FFF" stroke="${OUTL}" stroke-width="8" stroke-linejoin="round"/>
             <line x1="154" y1="227" x2="206" y2="227" stroke="${OUTL}" stroke-width="5"/>`;
    sweat = `<path d="M254 128 Q266 152 254 166 Q242 152 254 128 Z" fill="#7CC9FF" stroke="${OUTL}" stroke-width="5"/>`;
  } else if (mode === "mikir") {
    brows = `<path d="M120 132 L164 130" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>
             <path d="M196 118 Q218 108 240 122" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>`;
    mouth = `<path d="M158 224 L204 218" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>`;
  } else if (mode === "senang") {
    brows = `<path d="M118 122 Q142 110 164 122" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>
             <path d="M196 122 Q218 110 242 122" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>`;
    mouth = `<path d="M140 208 Q180 256 220 208 Z" fill="#FFF" stroke="${OUTL}" stroke-width="9" stroke-linejoin="round"/>
             <line x1="146" y1="220" x2="214" y2="220" stroke="${OUTL}" stroke-width="4" opacity="0.5"/>`;
  }

  return `<svg width="360" height="320" viewBox="0 0 360 320" xmlns="http://www.w3.org/2000/svg">
    <defs><radialGradient id="skin" cx="42%" cy="32%" r="65%"><stop offset="0%" stop-color="#FFE0BE"/><stop offset="72%" stop-color="#F2BF91"/><stop offset="100%" stop-color="#D99B6B"/></radialGradient></defs>
    <ellipse cx="76" cy="176" rx="22" ry="28" fill="#EBB98B" stroke="${OUTL}" stroke-width="11"/>
    <ellipse cx="284" cy="176" rx="22" ry="28" fill="#EBB98B" stroke="${OUTL}" stroke-width="11"/>
    <rect x="84" y="48" width="192" height="226" rx="76" fill="url(#skin)" stroke="${OUTL}" stroke-width="13"/>
    <path d="M84 164 L78 110 Q78 54 138 34 L130 52 Q172 12 230 28 L216 48 Q272 38 282 98 L276 164 L264 156 L262 120 Q244 96 216 98 L226 114 Q190 88 152 102 L162 116 Q128 94 100 122 L96 156 Z" fill="#1E1916" stroke="#1E1916" stroke-width="11" stroke-linejoin="round"/>
    <path d="M146 50 Q182 36 218 46" stroke="#47413D" stroke-width="8" stroke-linecap="round" fill="none" opacity="0.65"/>
    ${brows}${eyes}${mouth}${sweat}
  </svg>`;
}

function kepalaHeroSamping(mode = "senyum") {
  // Profil 3/4 menghadap KANAN (+X)
  let brows = `<path d="M168 128 L210 124" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>
               <path d="M232 126 L262 132" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>`;
  let eyes = `<ellipse cx="192" cy="166" rx="11" ry="17" fill="${OUTL}"/><ellipse cx="196" cy="159" rx="4" ry="5" fill="#FFF"/>
              <ellipse cx="246" cy="166" rx="9" ry="15" fill="${OUTL}"/><ellipse cx="249" cy="160" rx="3" ry="4" fill="#FFF"/>`;
  let mouth = `<path d="M196 220 Q228 240 250 216" stroke="${OUTL}" stroke-width="9" stroke-linecap="round" fill="none"/>`;
  let sweat = "";
  if (mode === "panik") {
    brows = `<path d="M166 114 L208 126" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>
             <path d="M262 118 L230 128" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>`;
    eyes = `<ellipse cx="192" cy="165" rx="14" ry="19" fill="#FFF" stroke="${OUTL}" stroke-width="6"/><circle cx="196" cy="166" r="6" fill="${OUTL}"/>
            <ellipse cx="246" cy="165" rx="11" ry="17" fill="#FFF" stroke="${OUTL}" stroke-width="5"/><circle cx="249" cy="166" r="5" fill="${OUTL}"/>`;
    mouth = `<path d="M194 218 Q224 206 250 218 L244 242 Q220 234 198 242 Z" fill="#FFF" stroke="${OUTL}" stroke-width="7" stroke-linejoin="round"/>`;
    sweat = `<path d="M150 132 Q160 154 150 166 Q140 154 150 132 Z" fill="#7CC9FF" stroke="${OUTL}" stroke-width="4"/>`;
  } else if (mode === "senang") {
    mouth = `<path d="M190 210 Q224 252 252 208 Z" fill="#FFF" stroke="${OUTL}" stroke-width="8" stroke-linejoin="round"/>`;
  }
  return `<svg width="360" height="320" viewBox="0 0 360 320" xmlns="http://www.w3.org/2000/svg">
    <defs><radialGradient id="sks" cx="55%" cy="32%" r="65%"><stop offset="0%" stop-color="#FFE0BE"/><stop offset="72%" stop-color="#F2BF91"/><stop offset="100%" stop-color="#D99B6B"/></radialGradient></defs>
    <!-- Kepala profil 3/4 menghadap kanan -->
    <rect x="88" y="48" width="188" height="226" rx="76" fill="url(#sks)" stroke="${OUTL}" stroke-width="13"/>
    <!-- Telinga di sisi kiri/belakang -->
    <ellipse cx="94" cy="176" rx="22" ry="28" fill="#EBB98B" stroke="${OUTL}" stroke-width="11"/>
    <!-- Rambut laki muda jambul menyapu ke kanan -->
    <path d="M88 188 Q74 114 96 68 Q138 22 222 26 Q278 36 286 92 L262 84 Q276 112 246 106 L256 122 Q208 88 162 114 L152 198 L128 190 Q122 142 100 186 Z" fill="#1E1916" stroke="#1E1916" stroke-width="10" stroke-linejoin="round"/>
    <path d="M148 54 Q198 40 242 54" stroke="#47413D" stroke-width="8" stroke-linecap="round" fill="none" opacity="0.65"/>
    ${brows}${eyes}${mouth}${sweat}
  </svg>`;
}

const kepalaHeroBelakang = `<svg width="360" height="320" viewBox="0 0 360 320" xmlns="http://www.w3.org/2000/svg">
  <!-- Telinga kiri & kanan -->
  <ellipse cx="76" cy="176" rx="22" ry="28" fill="#D5A072" stroke="${OUTL}" stroke-width="11"/>
  <ellipse cx="284" cy="176" rx="22" ry="28" fill="#D5A072" stroke="${OUTL}" stroke-width="11"/>
  <!-- Bentuk kepala belakang -->
  <rect x="84" y="48" width="192" height="226" rx="76" fill="#E6B284" stroke="${OUTL}" stroke-width="13"/>
  <!-- Rambut belakang penuh bertekstur + potongan pendek rapi (tanpa wajah!) -->
  <path d="M86 202 Q74 116 96 66 Q128 24 180 22 Q232 24 264 66 Q286 116 274 202 Q234 226 180 228 Q126 226 86 202 Z" fill="#1E1916" stroke="#1E1916" stroke-width="11" stroke-linejoin="round"/>
  <path d="M132 62 Q180 42 228 62" stroke="#47413D" stroke-width="8" stroke-linecap="round" fill="none" opacity="0.55"/>
  <path d="M126 218 Q180 236 234 218" stroke="#2D2622" stroke-width="5" stroke-linecap="round" fill="none" opacity="0.6"/>
</svg>`;

// -------------------- WARGA BERMOTIF KEREN (BATIK, HIJAB, FLANEL) --------------------
function wargaBadanSvg(jenis) {
  if (jenis === "warga1") {
    // Batik marun-emas + sabuk gesper emas
    return `<svg width="320" height="340" viewBox="0 0 320 340" xmlns="http://www.w3.org/2000/svg">
      <defs>${batikMaroonDefs}</defs>
      <rect x="138" y="14" width="44" height="50" rx="14" fill="#DFA87C" stroke="${OUTL}" stroke-width="11"/>
      <rect x="86" y="232" width="148" height="72" rx="22" fill="#1E2C42" stroke="${OUTL}" stroke-width="12"/>
      <rect x="82" y="232" width="156" height="22" rx="5" fill="#4C301C" stroke="${OUTL}" stroke-width="6"/>
      <rect x="144" y="229" width="32" height="28" rx="4" fill="#F2C14E" stroke="${OUTL}" stroke-width="5"/>
      <path d="M72 104 Q76 48 160 44 Q244 48 248 104 L252 226 Q252 242 232 242 L88 242 Q68 242 68 226 Z" fill="url(#batikM)" stroke="${OUTL}" stroke-width="13" stroke-linejoin="round"/>
      <line x1="160" y1="50" x2="160" y2="238" stroke="${OUTL}" stroke-width="6"/>
      <circle cx="160" cy="96" r="4.5" fill="#FFD268"/><circle cx="160" cy="142" r="4.5" fill="#FFD268"/><circle cx="160" cy="188" r="4.5" fill="#FFD268"/>
    </svg>`;
  } else if (jenis === "warga2") {
    // Tunik oranye motif bunga/titik
    return `<svg width="320" height="340" viewBox="0 0 320 340" xmlns="http://www.w3.org/2000/svg">
      <defs>${tunikBungaDefs}</defs>
      <rect x="138" y="14" width="44" height="50" rx="14" fill="#E6B284" stroke="${OUTL}" stroke-width="11"/>
      <rect x="86" y="232" width="148" height="72" rx="22" fill="#2A4658" stroke="${OUTL}" stroke-width="12"/>
      <path d="M70 104 Q76 48 160 44 Q244 48 250 104 L260 250 Q260 264 236 264 L84 264 Q60 264 60 250 Z" fill="url(#tunikO)" stroke="${OUTL}" stroke-width="13" stroke-linejoin="round"/>
      <path d="M108 50 Q160 92 212 50" fill="none" stroke="#8C3612" stroke-width="8"/>
    </svg>`;
  }
  // warga3: Flanel merah-hitam kotak-kotak atas kaus putih
  return `<svg width="320" height="340" viewBox="0 0 320 340" xmlns="http://www.w3.org/2000/svg">
    <defs>${flanelRedDefs}</defs>
    <rect x="138" y="14" width="44" height="50" rx="14" fill="#E2AE80" stroke="${OUTL}" stroke-width="11"/>
    <rect x="86" y="232" width="148" height="72" rx="22" fill="#2D2B2B" stroke="${OUTL}" stroke-width="12"/>
    <rect x="82" y="232" width="156" height="22" rx="5" fill="#4A2E1A" stroke="${OUTL}" stroke-width="6"/>
    <rect x="144" y="229" width="32" height="28" rx="4" fill="#F2C14E" stroke="${OUTL}" stroke-width="5"/>
    <path d="M72 104 Q76 48 160 44 Q244 48 248 104 L252 226 Q252 242 232 242 L88 242 Q68 242 68 226 Z" fill="url(#flRed)" stroke="${OUTL}" stroke-width="13" stroke-linejoin="round"/>
    <path d="M126 48 Q160 66 194 48 L192 238 L128 238 Z" fill="#F7F5F0" stroke="${OUTL}" stroke-width="6"/>
  </svg>`;
}

function kepalaWargaSvg(jenis = "warga1", mode = "senang") {
  const eyes = mode === "kedip"
    ? `<path d="M128 168 Q144 177 160 168" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>
       <path d="M200 168 Q216 177 232 168" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>`
    : `<path d="M128 172 Q144 152 160 172" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>
       <path d="M200 172 Q216 152 232 172" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>`;
  const mouth = `<path d="M144 212 Q180 250 216 212 Z" fill="#FFF" stroke="${OUTL}" stroke-width="8" stroke-linejoin="round"/>`;
  if (jenis === "warga2") {
    return `<svg width="360" height="320" viewBox="0 0 360 320" xmlns="http://www.w3.org/2000/svg">
      <path d="M68 282 Q58 138 88 84 Q120 32 180 30 Q242 32 274 84 Q304 138 292 282 Q232 308 180 304 Q128 308 68 282 Z" fill="#EFE0C6" stroke="${OUTL}" stroke-width="12" stroke-linejoin="round"/>
      <rect x="102" y="76" width="156" height="190" rx="68" fill="#F2C69B" stroke="${OUTL}" stroke-width="9"/>
      <circle cx="180" cy="276" r="8" fill="#F2C14E" stroke="${OUTL}" stroke-width="4"/>
      ${eyes}${mouth}
    </svg>`;
  }
  const peci = jenis === "warga1"
    ? `<path d="M88 122 L96 42 Q180 26 264 42 L272 122 Q180 106 88 122 Z" fill="#1D1C22" stroke="${OUTL}" stroke-width="11" stroke-linejoin="round"/>
       <path d="M92 104 Q180 90 268 104" stroke="#EAB854" stroke-width="7" fill="none"/>`
    : `<path d="M84 162 L80 104 Q90 42 180 34 Q270 42 280 104 L276 162 Q256 106 180 108 Q106 106 84 162 Z" fill="#2A211C" stroke="${OUTL}" stroke-width="11" stroke-linejoin="round"/>`;
  return `<svg width="360" height="320" viewBox="0 0 360 320" xmlns="http://www.w3.org/2000/svg">
    <ellipse cx="76" cy="176" rx="22" ry="28" fill="#D5A072" stroke="${OUTL}" stroke-width="11"/>
    <ellipse cx="284" cy="176" rx="22" ry="28" fill="#D5A072" stroke="${OUTL}" stroke-width="11"/>
    <rect x="84" y="48" width="192" height="226" rx="76" fill="#EBB98B" stroke="${OUTL}" stroke-width="13"/>
    ${peci}${eyes}${mouth}
  </svg>`;
}

// Lengan atas (dengan potongan lengan kemeja pendek bermotif di pangkal!)
function lenganAtasSvg(sleeveColor = "#1F7A8C") {
  return `<svg width="96" height="156" viewBox="0 0 96 156" xmlns="http://www.w3.org/2000/svg">
    <line x1="48" y1="28" x2="48" y2="128" stroke="${OUTL}" stroke-width="24" stroke-linecap="round"/>
    <rect x="26" y="14" width="44" height="58" rx="16" fill="${sleeveColor}" stroke="${OUTL}" stroke-width="8"/>
  </svg>`;
}
function lenganBawahSvg() {
  return `<svg width="96" height="168" viewBox="0 0 96 168" xmlns="http://www.w3.org/2000/svg">
    <line x1="48" y1="26" x2="48" y2="126" stroke="${OUTL}" stroke-width="23" stroke-linecap="round"/>
    <circle cx="48" cy="134" r="23" fill="#F2C8A0" stroke="${OUTL}" stroke-width="10"/>
  </svg>`;
}
function kakiSvg(alas = "sepatu", belakang = false) {
  let foot;
  if (alas === "sandal") {
    foot = belakang
      ? `<rect x="28" y="378" width="94" height="18" rx="8" fill="#F8F5EE" stroke="${OUTL}" stroke-width="8"/>
         <rect x="38" y="362" width="74" height="18" rx="8" fill="#D5A072" stroke="${OUTL}" stroke-width="7"/>`
      : `<path d="M26 382 Q66 376 122 380 L124 396 L24 396 Z" fill="#F8F5EE" stroke="${OUTL}" stroke-width="8" stroke-linejoin="round"/>
         <path d="M46 378 Q72 356 104 378" fill="none" stroke="#1E74D8" stroke-width="10" stroke-linecap="round"/>
         <ellipse cx="52" cy="368" rx="18" ry="13" fill="#EBB98B" stroke="${OUTL}" stroke-width="7"/>`;
  } else if (alas === "warga") {
    foot = `<path d="M24 380 Q52 350 112 364 L118 390 L24 390 Z" fill="#3B424D" stroke="${OUTL}" stroke-width="9" stroke-linejoin="round"/>
            <rect x="20" y="382" width="102" height="16" rx="8" fill="#F4F1EA" stroke="${OUTL}" stroke-width="8"/>`;
  } else {
    foot = belakang
      ? `<rect x="28" y="354" width="92" height="34" rx="12" fill="#DE3A2E" stroke="${OUTL}" stroke-width="9"/>
         <rect x="24" y="382" width="100" height="16" rx="8" fill="#F8F5EE" stroke="${OUTL}" stroke-width="8"/>`
      : `<path d="M24 380 Q52 350 112 364 L118 390 L24 390 Z" fill="#DE3A2E" stroke="${OUTL}" stroke-width="9" stroke-linejoin="round"/>
         <rect x="20" y="382" width="102" height="16" rx="8" fill="#F8F5EE" stroke="${OUTL}" stroke-width="8"/>`;
  }
  return `<svg width="150" height="416" viewBox="0 0 150 416" xmlns="http://www.w3.org/2000/svg">
    <line x1="75" y1="24" x2="75" y2="366" stroke="${OUTL}" stroke-width="25" stroke-linecap="round"/>
    ${foot}
  </svg>`;
}

// -------------------- CROWD BILLBOARD (1 BIDANG RINGAN UNTUK INSTANCING 50-100+ WARGA!) --------------------
function crowdSvg({ variant = 1, bakso = true }) {
  const defs = `${batikMaroonDefs}${tunikBungaDefs}${flanelRedDefs}${flanelTealDefs}`;
  let body, head, bowl = "";
  if (variant === 1) {
    body = `<path d="M110 300 Q114 252 190 248 Q266 252 270 300 L274 432 Q274 450 252 450 L128 450 Q106 450 106 432 Z" fill="url(#batikM)" stroke="${OUTL}" stroke-width="12"/>`;
    head = `<rect x="122" y="84" width="136" height="160" rx="58" fill="#EBB98B" stroke="${OUTL}" stroke-width="12"/>
            <path d="M120 132 L128 70 Q190 56 252 70 L260 132 Q190 116 120 132 Z" fill="#1D1C22" stroke="${OUTL}" stroke-width="10"/>
            <path d="M124 118 Q190 104 256 118" stroke="#EAB854" stroke-width="6" fill="none"/>`;
  } else if (variant === 2) {
    body = `<path d="M108 300 Q114 252 190 248 Q266 252 272 300 L282 466 L98 466 Z" fill="url(#tunikO)" stroke="${OUTL}" stroke-width="12"/>`;
    head = `<path d="M104 256 Q96 142 122 100 Q150 62 190 60 Q230 62 258 100 Q284 142 276 256 Z" fill="#EFE0C6" stroke="${OUTL}" stroke-width="12"/>
            <rect x="134" y="102" width="112" height="136" rx="52" fill="#F2C69B" stroke="${OUTL}" stroke-width="8"/>`;
  } else if (variant === 3) {
    body = `<path d="M110 300 Q114 252 190 248 Q266 252 270 300 L274 432 Q274 450 252 450 L128 450 Q106 450 106 432 Z" fill="url(#flRed)" stroke="${OUTL}" stroke-width="12"/>
            <rect x="166" y="254" width="48" height="190" fill="#F7F5F0" stroke="${OUTL}" stroke-width="5"/>`;
    head = `<rect x="122" y="84" width="136" height="160" rx="58" fill="#EBB98B" stroke="${OUTL}" stroke-width="12"/>
            <path d="M122 150 Q122 72 190 68 Q258 72 258 150 Q232 108 190 112 Q148 108 122 150 Z" fill="#2A211C" stroke="${OUTL}" stroke-width="10"/>`;
  } else {
    body = `<path d="M110 300 Q114 252 190 248 Q266 252 270 300 L274 432 Q274 450 252 450 L128 450 Q106 450 106 432 Z" fill="url(#flTeal)" stroke="${OUTL}" stroke-width="12"/>`;
    head = `<rect x="122" y="84" width="136" height="160" rx="58" fill="#E2AE80" stroke="${OUTL}" stroke-width="12"/>
            <path d="M120 144 Q134 62 190 64 Q246 62 260 144 Q236 106 190 106 Q144 106 120 144 Z" fill="#1E1916" stroke="${OUTL}" stroke-width="10"/>`;
  }
  if (bakso) {
    bowl = `<g transform="translate(38 176) scale(0.55)"><path d="M26 78 Q36 154 110 154 Q184 154 194 78 Z" fill="#F8F5EE" stroke="${OUTL}" stroke-width="11"/><ellipse cx="110" cy="78" rx="84" ry="26" fill="#D7B27A" stroke="${OUTL}" stroke-width="10"/><circle cx="96" cy="72" r="22" fill="#9A8570" stroke="${OUTL}" stroke-width="8"/><circle cx="136" cy="72" r="20" fill="#8C7560" stroke="${OUTL}" stroke-width="8"/></g>`;
  }
  return `<svg width="380" height="720" viewBox="0 0 380 720" xmlns="http://www.w3.org/2000/svg">
    <defs>${defs}</defs>
    <!-- Kaki -->
    <line x1="158" y1="456" x2="152" y2="672" stroke="${OUTL}" stroke-width="20" stroke-linecap="round"/>
    <line x1="222" y1="456" x2="228" y2="672" stroke="${OUTL}" stroke-width="20" stroke-linecap="round"/>
    <rect x="114" y="666" width="60" height="28" rx="10" fill="#3B424D" stroke="${OUTL}" stroke-width="8"/>
    <rect x="206" y="666" width="60" height="28" rx="10" fill="#3B424D" stroke="${OUTL}" stroke-width="8"/>
    <!-- Lengan bersorak/angkat bakso -->
    <path d="M114 294 Q68 274 72 208" stroke="${OUTL}" stroke-width="18" stroke-linecap="round" fill="none"/>
    <circle cx="72" cy="204" r="18" fill="#F2C8A0" stroke="${OUTL}" stroke-width="8"/>
    <path d="M266 294 Q312 272 308 198" stroke="${OUTL}" stroke-width="18" stroke-linecap="round" fill="none"/>
    <circle cx="308" cy="194" r="18" fill="#F2C8A0" stroke="${OUTL}" stroke-width="8"/>
    ${body}${head}
    <path d="M156 164 Q168 148 180 164" stroke="${OUTL}" stroke-width="8" stroke-linecap="round" fill="none"/>
    <path d="M200 164 Q212 148 224 164" stroke="${OUTL}" stroke-width="8" stroke-linecap="round" fill="none"/>
    <path d="M164 196 Q190 226 216 196 Z" fill="#FFF" stroke="${OUTL}" stroke-width="7"/>
    ${bowl}
  </svg>`;
}

// -------------------- PROP & PAPAN LOKAL --------------------
const warungSpanduk = `<svg width="1024" height="240" viewBox="0 0 1024 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="8" y="8" width="1008" height="224" rx="14" fill="#1F7A4C" stroke="#FFF" stroke-width="14"/>
  <text x="512" y="122" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="84" fill="#FFD23F" letter-spacing="3">WARUNG BU TINI</text>
  <text x="512" y="182" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="38" fill="#FFF" letter-spacing="5">ES TEH • KOPI • GORENGAN</text>
</svg>`;

const rencengan = `<svg width="240" height="480" viewBox="0 0 240 480" xmlns="http://www.w3.org/2000/svg">
  <line x1="36" y1="0" x2="36" y2="460" stroke="#222" stroke-width="5"/>
  <line x1="120" y1="0" x2="120" y2="460" stroke="#222" stroke-width="5"/>
  <line x1="204" y1="0" x2="204" y2="460" stroke="#222" stroke-width="5"/>
  ${[0, 1, 2, 3, 4].map((r) => `
    <rect x="8" y="${18 + r * 86}" width="56" height="72" rx="6" fill="#E5382C" stroke="${OUTL}" stroke-width="5"/>
    <rect x="16" y="${30 + r * 86}" width="40" height="18" rx="4" fill="#FFD23F"/>
    <rect x="92" y="${18 + r * 86}" width="56" height="72" rx="6" fill="#1C6FC2" stroke="${OUTL}" stroke-width="5"/>
    <rect x="100" y="${30 + r * 86}" width="40" height="18" rx="4" fill="#FFF"/>
    <rect x="176" y="${18 + r * 86}" width="56" height="72" rx="6" fill="#F2994A" stroke="${OUTL}" stroke-width="5"/>
    <rect x="184" y="${30 + r * 86}" width="40" height="18" rx="4" fill="#4A2A14"/>
  `).join("")}
</svg>`;

const propSurat = `<svg width="240" height="170" viewBox="0 0 240 170" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="14" width="220" height="142" rx="14" fill="#F8ECD2" stroke="${OUTL}" stroke-width="11"/>
  <path d="M16 20 L120 96 L224 20" fill="none" stroke="#C9B288" stroke-width="9" stroke-linejoin="round"/>
  <circle cx="120" cy="96" r="28" fill="#D9362B" stroke="#7D1812" stroke-width="7"/>
  <text x="120" y="103" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="16" fill="#FFF">30 H</text>
</svg>`;
const propHp = `<svg width="130" height="220" viewBox="0 0 130 220" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="110" height="200" rx="22" fill="#1D2430" stroke="${OUTL}" stroke-width="10"/>
  <rect x="20" y="28" width="90" height="162" rx="10" fill="#E9F2FC"/>
  <rect x="28" y="38" width="74" height="26" rx="5" fill="#D9362B"/>
  <text x="65" y="56" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="14" fill="#FFF">BERITA</text>
  <rect x="28" y="76" width="74" height="54" rx="6" fill="#6F7A8A"/>
  <rect x="28" y="140" width="74" height="10" rx="5" fill="#2A3442"/>
  <rect x="28" y="158" width="54" height="10" rx="5" fill="#5D6B7E"/>
</svg>`;
const propBakso = `<svg width="220" height="170" viewBox="0 0 220 170" xmlns="http://www.w3.org/2000/svg">
  <path d="M26 78 Q36 154 110 154 Q184 154 194 78 Z" fill="#F8F5EE" stroke="${OUTL}" stroke-width="11" stroke-linejoin="round"/>
  <path d="M40 108 Q110 120 180 108" fill="none" stroke="#C8342A" stroke-width="9"/>
  <ellipse cx="110" cy="78" rx="84" ry="26" fill="#D7B27A" stroke="${OUTL}" stroke-width="10"/>
  <circle cx="80" cy="74" r="22" fill="#A08B78" stroke="${OUTL}" stroke-width="8"/>
  <circle cx="122" cy="64" r="24" fill="#927B67" stroke="${OUTL}" stroke-width="8"/>
  <circle cx="148" cy="80" r="19" fill="#A5907D" stroke="${OUTL}" stroke-width="8"/>
  <ellipse cx="106" cy="88" rx="18" ry="8" fill="#46A84C"/>
</svg>`;
const suratZoom = `<svg width="768" height="1024" viewBox="0 0 768 1024" xmlns="http://www.w3.org/2000/svg">
  <rect x="18" y="18" width="732" height="988" rx="26" fill="#FAF0D7" stroke="#5E4022" stroke-width="16"/>
  <rect x="46" y="46" width="676" height="932" rx="16" fill="none" stroke="#C59E63" stroke-width="7"/>
  <rect x="120" y="110" width="528" height="84" rx="14" fill="#D13227"/>
  <text x="384" y="168" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="48" fill="#FFF" letter-spacing="3">PERINGATAN!</text>
  <text x="384" y="310" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="56" fill="#1E1815">HABISKAN</text>
  <text x="384" y="402" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="74" fill="#C42B22">Rp23 TRILIUN</text>
  <line x1="120" y1="455" x2="648" y2="455" stroke="#B7925E" stroke-width="6"/>
  <text x="384" y="545" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="56" fill="#1E1815">DALAM 30 HARI</text>
  <text x="384" y="645" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="42" fill="#3D2B1F">• WAJIB DIBELANJAKAN</text>
  <text x="384" y="715" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="42" fill="#3D2B1F">• DILARANG MENABUNG</text>
  <rect x="124" y="790" width="520" height="120" rx="18" fill="#1E1815"/>
  <text x="384" y="868" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="56" fill="#FFD23F">ATAU PENJARA!</text>
</svg>`;
const beritaHp = `<svg width="540" height="900" viewBox="0 0 540 900" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="520" height="880" rx="56" fill="#171E29" stroke="#39465A" stroke-width="14"/>
  <rect x="34" y="52" width="472" height="796" rx="34" fill="#F4F7FB"/>
  <rect x="34" y="52" width="472" height="106" fill="#C92E25"/>
  <text x="270" y="122" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="46" fill="#FFF">BERITA TERKINI</text>
  <rect x="64" y="192" width="412" height="230" rx="18" fill="#5D6673"/>
  <path d="M64 360 L476 360 L476 422 L64 422 Z" fill="#3B414A"/>
  <ellipse cx="195" cy="368" rx="68" ry="20" fill="#8B9EB3"/>
  <ellipse cx="348" cy="382" rx="82" ry="24" fill="#7D91A8"/>
  <text x="270" y="505" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="44" fill="#16202C">134 RUAS</text>
  <text x="270" y="562" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="46" fill="#C92E25">JALAN RUSAK</text>
  <rect x="96" y="610" width="348" height="76" rx="16" fill="#FFD23F"/>
  <text x="270" y="662" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="38" fill="#16202C">96 KM • 1 KAB.</text>
  <rect x="64" y="726" width="412" height="22" rx="11" fill="#CBD5E1"/>
  <rect x="64" y="766" width="318" height="22" rx="11" fill="#CBD5E1"/>
</svg>`;
const papanBakso = `<svg width="1024" height="240" viewBox="0 0 1024 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="8" y="8" width="1008" height="224" rx="16" fill="#FFF2CE" stroke="#7A211A" stroke-width="14"/>
  <rect x="28" y="28" width="968" height="184" rx="8" fill="none" stroke="#DE3A2E" stroke-width="8"/>
  <text x="512" y="124" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="86" fill="#C82820" letter-spacing="3">BAKSO GRATIS</text>
  <text x="512" y="182" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="38" fill="#3B2314" letter-spacing="5">UNTUK 290 JUTA WARGA</text>
</svg>`;
const rambuJalan = `<svg width="640" height="320" viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="620" height="300" rx="28" fill="#1A7A4C" stroke="#FFF" stroke-width="18"/>
  <text x="320" y="138" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="76" fill="#FFF">134 RUAS</text>
  <text x="320" y="226" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="56" fill="#FFD23F">96 KM SELESAI</text>
</svg>`;

// -------------------- KAKEK ANGKRINGAN (MODULAR RIG) --------------------
const kakekBadan = `<svg width="320" height="340" viewBox="0 0 320 340" xmlns="http://www.w3.org/2000/svg">
  <defs>${batikMaroonDefs}</defs>
  <rect x="138" y="14" width="44" height="50" rx="14" fill="#DCA578" stroke="${OUTL}" stroke-width="11"/>
  <!-- Sarung / celana gelap hangat -->
  <rect x="82" y="230" width="156" height="76" rx="22" fill="#2A2624" stroke="${OUTL}" stroke-width="12"/>
  <rect x="82" y="230" width="156" height="20" rx="4" fill="#4A2E1A" stroke="${OUTL}" stroke-width="6"/>
  <!-- Kemeja krem + rompi cokelat hangat bermotif tradisional -->
  <path d="M72 104 Q76 48 160 44 Q244 48 248 104 L252 226 Q252 242 232 242 L88 242 Q68 242 68 226 Z" fill="#8A532A" stroke="${OUTL}" stroke-width="13" stroke-linejoin="round"/>
  <!-- Pola belah ketupat halus di rompi cokelat -->
  <path d="M100 100 L118 118 L100 136 L82 118 Z M220 100 L238 118 L220 136 L202 118 Z M100 164 L118 182 L100 200 L82 182 Z M220 164 L238 182 L220 200 L202 182 Z" fill="#B67A45" opacity="0.55"/>
  <!-- Kaus dalam / kerah putih krem -->
  <path d="M126 48 L160 112 L194 48 L194 238 L126 238 Z" fill="#F6EBD4" stroke="${OUTL}" stroke-width="6" stroke-linejoin="round"/>
  <!-- Kancing baju -->
  <circle cx="160" cy="134" r="5" fill="#4A2E1A"/><circle cx="160" cy="172" r="5" fill="#4A2E1A"/><circle cx="160" cy="210" r="5" fill="#4A2E1A"/>
  <!-- Kerah lipat hangat -->
  <path d="M120 48 L160 104 L132 108 L102 68 Z" fill="#6E3E1C" stroke="${OUTL}" stroke-width="5" stroke-linejoin="round"/>
  <path d="M200 48 L160 104 L188 108 L218 68 Z" fill="#6E3E1C" stroke="${OUTL}" stroke-width="5" stroke-linejoin="round"/>
</svg>`;

function kepalaKakekSvg(mode = "senang") {
  const eyes = mode === "kedip"
    ? `<path d="M128 168 Q144 176 160 168" stroke="${OUTL}" stroke-width="9" stroke-linecap="round" fill="none"/>
       <path d="M200 168 Q216 176 232 168" stroke="${OUTL}" stroke-width="9" stroke-linecap="round" fill="none"/>`
    : `<path d="M124 172 Q144 148 164 172" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>
       <path d="M196 172 Q216 148 236 172" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>`;
  return `<svg width="360" height="320" viewBox="0 0 360 320" xmlns="http://www.w3.org/2000/svg">
    <defs><radialGradient id="skk" cx="44%" cy="32%" r="65%"><stop offset="0%" stop-color="#F6D0AE"/><stop offset="75%" stop-color="#E5AF82"/><stop offset="100%" stop-color="#CA8E60"/></radialGradient></defs>
    <ellipse cx="76" cy="176" rx="22" ry="28" fill="#D5A072" stroke="${OUTL}" stroke-width="11"/>
    <ellipse cx="284" cy="176" rx="22" ry="28" fill="#D5A072" stroke="${OUTL}" stroke-width="11"/>
    <rect x="84" y="48" width="192" height="226" rx="76" fill="url(#skk)" stroke="${OUTL}" stroke-width="13"/>
    <!-- Rambut putih tipis di pelipis -->
    <path d="M84 156 Q80 118 96 106 L108 118 Q100 144 96 164 Z" fill="#F2EFEA" stroke="${OUTL}" stroke-width="5"/>
    <path d="M276 156 Q280 118 264 106 L252 118 Q260 144 264 164 Z" fill="#F2EFEA" stroke="${OUTL}" stroke-width="5"/>
    <!-- Peci hitam khas angkringan -->
    <path d="M88 122 L98 34 Q180 20 262 34 L272 122 Q180 104 88 122 Z" fill="#1C191A" stroke="${OUTL}" stroke-width="11" stroke-linejoin="round"/>
    <path d="M94 106 Q180 92 266 106" stroke="#D9A84E" stroke-width="5" fill="none" opacity="0.7"/>
    <!-- Alis putih tebal ramah -->
    <path d="M118 134 Q142 122 164 134" stroke="#F4F1EC" stroke-width="11" stroke-linecap="round" fill="none"/>
    <path d="M196 134 Q218 122 242 134" stroke="#F4F1EC" stroke-width="11" stroke-linecap="round" fill="none"/>
    ${eyes}
    <!-- Kumis putih melengkung + senyum hangat -->
    <path d="M140 204 Q162 186 180 202 Q198 186 220 204 Q202 216 180 208 Q158 216 140 204 Z" fill="#F5F2ED" stroke="${OUTL}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M150 226 Q180 248 210 226" stroke="${OUTL}" stroke-width="9" stroke-linecap="round" fill="none"/>
    <!-- Pipi hangat -->
    <ellipse cx="118" cy="196" rx="14" ry="8" fill="#E68A73" opacity="0.45"/>
    <ellipse cx="242" cy="196" rx="14" ry="8" fill="#E68A73" opacity="0.45"/>
  </svg>`;
}

// -------------------- PROP TANGAN BARU (UANG 20K, KOPI, SURAT ROBEK) --------------------
const propUang20k = `<svg width="240" height="124" viewBox="0 0 240 124" xmlns="http://www.w3.org/2000/svg">
  <rect x="8" y="8" width="224" height="108" rx="12" fill="#2A9D68" stroke="${OUTL}" stroke-width="10"/>
  <rect x="22" y="20" width="196" height="84" rx="7" fill="#46B982" stroke="#186E47" stroke-width="5"/>
  <circle cx="62" cy="62" r="24" fill="#9AE3BE" stroke="#186E47" stroke-width="4"/>
  <text x="148" y="72" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="40" fill="#FFF" stroke="#0E4A2E" stroke-width="2">20K</text>
  <text x="148" y="94" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="14" fill="#E6FFF2">RUPIAH</text>
</svg>`;

const propKopi = `<svg width="160" height="180" viewBox="0 0 160 180" xmlns="http://www.w3.org/2000/svg">
  <!-- Gelas kaca hangat angkringan dengan kopi hitam -->
  <path d="M36 52 L124 52 L114 156 Q112 166 98 166 L62 166 Q48 166 46 156 Z" fill="#F6F2E8" stroke="${OUTL}" stroke-width="10" stroke-linejoin="round"/>
  <path d="M44 82 L116 82 L110 148 Q108 156 98 156 L62 156 Q52 156 50 148 Z" fill="#3B2112"/>
  <ellipse cx="80" cy="82" rx="36" ry="9" fill="#59331C"/>
  <!-- Tatakan / pegangan panas -->
  <rect x="40" y="100" width="80" height="24" rx="4" fill="#C9986B" stroke="${OUTL}" stroke-width="5"/>
  <!-- Garis uap hangat -->
  <path d="M62 40 Q54 24 66 14" stroke="#FFF" stroke-width="6" stroke-linecap="round" fill="none" opacity="0.8"/>
  <path d="M92 38 Q102 22 88 12" stroke="#FFF" stroke-width="6" stroke-linecap="round" fill="none" opacity="0.8"/>
</svg>`;

const propSuratRobek = `<svg width="240" height="170" viewBox="0 0 240 170" xmlns="http://www.w3.org/2000/svg">
  <polygon points="10,16 112,16 98,52 118,86 96,120 112,156 10,156" fill="#FAF0D7" stroke="${OUTL}" stroke-width="9" stroke-linejoin="round"/>
  <polygon points="130,16 230,16 230,156 128,156 116,120 136,86 118,52" fill="#FAF0D7" stroke="${OUTL}" stroke-width="9" stroke-linejoin="round"/>
  <text x="60" y="96" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="24" fill="#1E8A52">BE</text>
  <text x="176" y="96" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="24" fill="#1E8A52">BAS!</text>
</svg>`;

// -------------------- PAPAN & JAM BAGIAN 2 & 3 (TANPA NAMA SENSITIF / JIS) --------------------
const papanPlts = `<svg width="1024" height="240" viewBox="0 0 1024 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="8" y="8" width="1008" height="224" rx="16" fill="#133A63" stroke="#FFD23F" stroke-width="14"/>
  <text x="512" y="120" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="82" fill="#FFD23F" letter-spacing="3">PLTS SURYA</text>
  <text x="512" y="184" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="42" fill="#FFF" letter-spacing="5">444 DESA PELOSOK</text>
</svg>`;

const papanStadion = `<svg width="1024" height="240" viewBox="0 0 1024 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="8" y="8" width="1008" height="224" rx="16" fill="#132D4F" stroke="#FFF" stroke-width="14"/>
  <rect x="28" y="28" width="968" height="184" rx="8" fill="none" stroke="#FFD23F" stroke-width="7"/>
  <text x="512" y="118" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="76" fill="#FFD23F" letter-spacing="3">STADION MEGAH</text>
  <text x="512" y="182" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="38" fill="#FFF" letter-spacing="4">STANDAR INTERNASIONAL</text>
</svg>`;

const papanRs = `<svg width="1024" height="240" viewBox="0 0 1024 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="8" y="8" width="1008" height="224" rx="16" fill="#FFFFFF" stroke="#D93025" stroke-width="16"/>
  <rect x="44" y="84" width="76" height="24" rx="5" fill="#D93025"/>
  <rect x="70" y="58" width="24" height="76" rx="5" fill="#D93025"/>
  <text x="556" y="120" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="74" fill="#16283B" letter-spacing="2">RUMAH SAKIT</text>
  <text x="556" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="36" fill="#D93025" letter-spacing="4">STANDAR INTERNASIONAL</text>
</svg>`;

const papanSekolah = `<svg width="1024" height="240" viewBox="0 0 1024 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="8" y="8" width="1008" height="224" rx="16" fill="#1E5EA8" stroke="#FFF" stroke-width="14"/>
  <text x="512" y="120" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="78" fill="#FFD23F" letter-spacing="2">9 SEKOLAH</text>
  <text x="512" y="182" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="36" fill="#FFF" letter-spacing="4">STANDAR INTERNASIONAL</text>
</svg>`;

const papanSembako = `<svg width="1024" height="240" viewBox="0 0 1024 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="8" y="8" width="1008" height="224" rx="16" fill="#1E7D4A" stroke="#FFD23F" stroke-width="14"/>
  <text x="512" y="120" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="76" fill="#FFF" letter-spacing="2">SEMBAKO GRATIS</text>
  <text x="512" y="184" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="40" fill="#FFD23F" letter-spacing="4">790.000 PAKET WARGA</text>
</svg>`;

const papanHari29 = `<svg width="1024" height="240" viewBox="0 0 1024 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="8" y="8" width="1008" height="224" rx="16" fill="#C92A22" stroke="#FFD23F" stroke-width="14"/>
  <text x="512" y="120" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="88" fill="#FFF" letter-spacing="4">HARI 29</text>
  <text x="512" y="184" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="42" fill="#FFD23F" letter-spacing="5">SISA 1 HARI LAGI!</text>
</svg>`;

const jam2340On = `<svg width="640" height="240" viewBox="0 0 640 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="620" height="220" rx="26" fill="#12141A" stroke="#525B6B" stroke-width="12"/>
  <text x="320" y="160" text-anchor="middle" font-family="Consolas, Arial Black, monospace" font-weight="900" font-size="146" fill="#FF3E38" letter-spacing="10">23:40</text>
</svg>`;

const jam2340Off = `<svg width="640" height="240" viewBox="0 0 640 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="620" height="220" rx="26" fill="#12141A" stroke="#525B6B" stroke-width="12"/>
  <text x="320" y="160" text-anchor="middle" font-family="Consolas, Arial Black, monospace" font-weight="900" font-size="146" fill="#FF3E38" letter-spacing="10">23 40</text>
</svg>`;

const jam0000 = `<svg width="640" height="240" viewBox="0 0 640 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="620" height="220" rx="26" fill="#0F1F18" stroke="#2ED97E" stroke-width="12"/>
  <text x="320" y="142" text-anchor="middle" font-family="Consolas, Arial Black, monospace" font-weight="900" font-size="130" fill="#3DF590" letter-spacing="10">00:00</text>
  <text x="320" y="198" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="38" fill="#FFD23F" letter-spacing="8">BEBAS!</text>
</svg>`;

const angkringanSpanduk = `<svg width="1024" height="240" viewBox="0 0 1024 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="8" y="8" width="1008" height="224" rx="14" fill="#FFF3D6" stroke="#B83A2D" stroke-width="14"/>
  <rect x="28" y="28" width="968" height="184" rx="8" fill="none" stroke="#E07A3A" stroke-width="6"/>
  <text x="512" y="124" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="86" fill="#C23A2E" letter-spacing="4">ANGKRINGAN</text>
  <text x="512" y="182" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="34" fill="#4A2A14" letter-spacing="4">KOPI • NASI KUCING • GORENGAN</text>
</svg>`;

// Render semua
await renderSvg("hero_badan_depan.png", 320, 340, heroBadanDepan);
await renderSvg("hero_badan_samping.png", 300, 340, heroBadanSamping);
await renderSvg("hero_badan_belakang.png", 320, 340, heroBadanBelakang);
for (const m of ["senyum", "kaget", "panik", "mikir", "senang", "kedip"]) {
  await renderSvg(`hero_kepala_${m}.png`, 360, 320, kepalaHeroDepan(m));
}
for (const m of ["senyum", "panik", "senang"]) {
  await renderSvg(`hero_kepala_samping_${m}.png`, 360, 320, kepalaHeroSamping(m));
}
await renderSvg("hero_kepala_belakang.png", 360, 320, kepalaHeroBelakang);
await renderSvg("hero_lengan_atas.png", 96, 156, lenganAtasSvg("#1F7A8C"));
await renderSvg("hero_lengan_bawah.png", 96, 168, lenganBawahSvg());
await renderSvg("hero_kaki_sepatu.png", 150, 416, kakiSvg("sepatu", false));
await renderSvg("hero_kaki_sandal.png", 150, 416, kakiSvg("sandal", false));
await renderSvg("hero_kaki_belakang_sepatu.png", 150, 416, kakiSvg("sepatu", true));
await renderSvg("hero_kaki_belakang_sandal.png", 150, 416, kakiSvg("sandal", true));

for (const w of ["warga1", "warga2", "warga3"]) {
  await renderSvg(`${w}_badan.png`, 320, 340, wargaBadanSvg(w));
  await renderSvg(`${w}_kepala_senang.png`, 360, 320, kepalaWargaSvg(w, "senang"));
  await renderSvg(`${w}_kepala_kedip.png`, 360, 320, kepalaWargaSvg(w, "kedip"));
}
await renderSvg("warga1_lengan_atas.png", 96, 156, lenganAtasSvg("#6E202C"));
await renderSvg("warga2_lengan_atas.png", 96, 156, lenganAtasSvg("#D96B2B"));
await renderSvg("warga3_lengan_atas.png", 96, 156, lenganAtasSvg("#A62626"));
await renderSvg("warga_lengan_bawah.png", 96, 168, lenganBawahSvg());
await renderSvg("warga_kaki.png", 150, 416, kakiSvg("warga", false));

for (let i = 1; i <= 4; i++) {
  await renderSvg(`crowd_bakso_${i}.png`, 380, 720, crowdSvg({ variant: i, bakso: true }));
  await renderSvg(`crowd_cheer_${i}.png`, 380, 720, crowdSvg({ variant: i, bakso: false }));
}

await renderSvg("warung_spanduk.png", 1024, 240, warungSpanduk, "#1F7A4C");
await renderSvg("rencengan.png", 240, 480, rencengan);
await renderSvg("prop_surat.png", 240, 170, propSurat);
await renderSvg("prop_hp.png", 130, 220, propHp);
await renderSvg("prop_bakso.png", 220, 170, propBakso);
await renderSvg("surat_zoom.png", 768, 1024, suratZoom, "#FAF0D7");
await renderSvg("berita_hp.png", 540, 900, beritaHp, "#171E29");
await renderSvg("papan_bakso.png", 1024, 240, papanBakso, "#FFF2CE");
await renderSvg("rambu_jalan.png", 640, 320, rambuJalan, "#1A7A4C");

// Bagian 2 & 3 sprites
await renderSvg("kakek_badan.png", 320, 340, kakekBadan);
await renderSvg("kakek_kepala_senang.png", 360, 320, kepalaKakekSvg("senang"));
await renderSvg("kakek_kepala_kedip.png", 360, 320, kepalaKakekSvg("kedip"));
await renderSvg("kakek_lengan_atas.png", 96, 156, lenganAtasSvg("#8A532A"));
await renderSvg("prop_uang20k.png", 240, 124, propUang20k);
await renderSvg("prop_kopi.png", 160, 180, propKopi);
await renderSvg("prop_surat_robek.png", 240, 170, propSuratRobek);
await renderSvg("papan_plts.png", 1024, 240, papanPlts, "#133A63");
await renderSvg("papan_stadion.png", 1024, 240, papanStadion, "#132D4F");
await renderSvg("papan_rs.png", 1024, 240, papanRs, "#FFFFFF");
await renderSvg("papan_sekolah.png", 1024, 240, papanSekolah, "#1E5EA8");
await renderSvg("papan_sembako.png", 1024, 240, papanSembako, "#1E7D4A");
await renderSvg("papan_hari29.png", 1024, 240, papanHari29, "#C92A22");
await renderSvg("jam_2340_on.png", 640, 240, jam2340On, "#12141A");
await renderSvg("jam_2340_off.png", 640, 240, jam2340Off, "#12141A");
await renderSvg("jam_0000.png", 640, 240, jam0000, "#0F1F18");
await renderSvg("angkringan_spanduk.png", 1024, 240, angkringanSpanduk, "#FFF3D6");

await browser.close();
console.log("RIG_SPRITES_V2_OK:", fs.readdirSync(OUT).length, "berkas ->", OUT);