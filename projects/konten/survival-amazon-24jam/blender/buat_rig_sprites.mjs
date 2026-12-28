// Generator sprite modular untuk Terdampar 24 Jam di Hutan Amazon (Bagian 1).
// Hero laki muda 3-sudut (depan, samping, belakang), Profesor Gila modular (4 ekspresi),
// warga/penonton bermotif, prop remote & tongkat, serta layar/label tajam.
// Skala seragam dewasa: 0.001875 m/px (~1,65 m).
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
  </pattern>`;
const tunikBungaDefs = `
  <pattern id="tunikO" width="42" height="42" patternUnits="userSpaceOnUse">
    <rect width="42" height="42" fill="#D96B2B"/>
    <circle cx="14" cy="14" r="5" fill="#FFE8C2" opacity="0.82"/>
    <circle cx="14" cy="14" r="2.2" fill="#9E3B16"/>
    <circle cx="34" cy="30" r="4.5" fill="#FFE8C2" opacity="0.75"/>
  </pattern>`;

// -------------------- HERO LAKI MUDA (3 SUDUT) --------------------
const heroBadanDepan = `<svg width="320" height="340" viewBox="0 0 320 340" xmlns="http://www.w3.org/2000/svg">
  <defs>${flanelTealDefs}</defs>
  <rect x="138" y="14" width="44" height="50" rx="14" fill="#E8B486" stroke="${OUTL}" stroke-width="11"/>
  <rect x="86" y="232" width="148" height="72" rx="22" fill="#2A303C" stroke="${OUTL}" stroke-width="12"/>
  <rect x="82" y="232" width="156" height="22" rx="5" fill="#5A3921" stroke="${OUTL}" stroke-width="6"/>
  <rect x="142" y="229" width="36" height="28" rx="4" fill="#F2C14E" stroke="${OUTL}" stroke-width="5"/>
  <rect x="150" y="236" width="20" height="14" rx="2" fill="#5A3921"/>
  <path d="M72 104 Q76 48 160 44 Q244 48 248 104 L252 226 Q252 242 232 242 L88 242 Q68 242 68 226 Z" fill="url(#flTeal)" stroke="${OUTL}" stroke-width="13" stroke-linejoin="round"/>
  <path d="M124 48 Q160 66 196 48 L194 238 L126 238 Z" fill="#F7F5F0" stroke="${OUTL}" stroke-width="6" stroke-linejoin="round"/>
  <path d="M120 48 L134 94 L106 86 Z" fill="#134C5C" stroke="${OUTL}" stroke-width="5" stroke-linejoin="round"/>
  <path d="M200 48 L186 94 L214 86 Z" fill="#134C5C" stroke="${OUTL}" stroke-width="5" stroke-linejoin="round"/>
  <rect x="200" y="132" width="34" height="36" rx="4" fill="#196678" stroke="${OUTL}" stroke-width="5"/>
  <circle cx="217" cy="148" r="3" fill="#FFD23F"/>
</svg>`;
const heroBadanSamping = `<svg width="300" height="340" viewBox="0 0 300 340" xmlns="http://www.w3.org/2000/svg">
  <defs>${flanelTealDefs}</defs>
  <rect x="128" y="14" width="44" height="50" rx="14" fill="#E8B486" stroke="${OUTL}" stroke-width="11"/>
  <rect x="92" y="232" width="116" height="72" rx="22" fill="#2A303C" stroke="${OUTL}" stroke-width="12"/>
  <rect x="88" y="232" width="124" height="22" rx="5" fill="#5A3921" stroke="${OUTL}" stroke-width="6"/>
  <rect x="164" y="229" width="30" height="28" rx="4" fill="#F2C14E" stroke="${OUTL}" stroke-width="5"/>
  <path d="M84 104 Q88 48 150 44 Q212 48 216 104 L218 226 Q218 242 198 242 L102 242 Q82 242 82 226 Z" fill="url(#flTeal)" stroke="${OUTL}" stroke-width="13" stroke-linejoin="round"/>
  <path d="M168 50 L198 54 L208 236 L170 236 Z" fill="#F7F5F0" stroke="${OUTL}" stroke-width="6" stroke-linejoin="round"/>
</svg>`;
const heroBadanBelakang = `<svg width="320" height="340" viewBox="0 0 320 340" xmlns="http://www.w3.org/2000/svg">
  <defs>${flanelTealDefs}</defs>
  <rect x="138" y="14" width="44" height="50" rx="14" fill="#D5A072" stroke="${OUTL}" stroke-width="11"/>
  <rect x="86" y="232" width="148" height="72" rx="22" fill="#232833" stroke="${OUTL}" stroke-width="12"/>
  <rect x="82" y="232" width="156" height="20" rx="4" fill="#4A2E1A" stroke="${OUTL}" stroke-width="6"/>
  <line x1="160" y1="252" x2="160" y2="300" stroke="#181C24" stroke-width="6"/>
  <path d="M72 104 Q76 48 160 44 Q244 48 248 104 L252 226 Q252 242 232 242 L88 242 Q68 242 68 226 Z" fill="url(#flTeal)" stroke="${OUTL}" stroke-width="13" stroke-linejoin="round"/>
  <path d="M76 106 Q160 116 244 106" fill="none" stroke="#103E4A" stroke-width="6"/>
</svg>`;

function kepalaHeroDepan(mode = "senyum") {
  let brows = `<path d="M120 130 L164 126" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>
               <path d="M196 126 L240 130" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>`;
  let eyes = `<ellipse cx="144" cy="166" rx="13" ry="18" fill="${OUTL}"/><ellipse cx="149" cy="159" rx="4.5" ry="5.5" fill="#FFF"/>
              <ellipse cx="216" cy="166" rx="13" ry="18" fill="${OUTL}"/><ellipse cx="221" cy="159" rx="4.5" ry="5.5" fill="#FFF"/>`;
  let mouth = `<path d="M146 218 Q182 242 214 216" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>`;
  let sweat = "";
  if (mode === "kedip") {
    eyes = `<path d="M128 168 Q144 177 160 168" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>
            <path d="M200 168 Q216 177 232 168" stroke="${OUTL}" stroke-width="10" stroke-linecap="round" fill="none"/>`;
  } else if (mode === "kaget") {
    brows = `<path d="M118 118 Q142 104 164 114" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>
             <path d="M196 114 Q218 104 242 118" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>`;
    eyes = `<ellipse cx="144" cy="164" rx="15" ry="20" fill="#FFF" stroke="${OUTL}" stroke-width="6"/><circle cx="144" cy="165" r="8" fill="${OUTL}"/><circle cx="147" cy="161" r="3" fill="#FFF"/>
            <ellipse cx="216" cy="164" rx="15" ry="20" fill="#FFF" stroke="${OUTL}" stroke-width="6"/><circle cx="216" cy="165" r="8" fill="${OUTL}"/><circle cx="219" cy="161" r="3" fill="#FFF"/>`;
    mouth = `<ellipse cx="180" cy="222" rx="18" ry="21" fill="#6F2323" stroke="${OUTL}" stroke-width="9"/>`;
  } else if (mode === "panik") {
    brows = `<path d="M118 114 L162 128" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>
             <path d="M242 114 L198 128" stroke="${OUTL}" stroke-width="11" stroke-linecap="round" fill="none"/>`;
    eyes = `<ellipse cx="144" cy="165" rx="16" ry="21" fill="#FFF" stroke="${OUTL}" stroke-width="6"/><circle cx="144" cy="166" r="6" fill="${OUTL}"/>
            <ellipse cx="216" cy="165" rx="16" ry="21" fill="#FFF" stroke="${OUTL}" stroke-width="6"/><circle cx="216" cy="166" r="6" fill="${OUTL}"/>`;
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
    mouth = `<path d="M140 208 Q180 256 220 208 Z" fill="#FFF" stroke="${OUTL}" stroke-width="9" stroke-linejoin="round"/>`;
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
    <rect x="88" y="48" width="188" height="226" rx="76" fill="url(#sks)" stroke="${OUTL}" stroke-width="13"/>
    <ellipse cx="94" cy="176" rx="22" ry="28" fill="#EBB98B" stroke="${OUTL}" stroke-width="11"/>
    <path d="M88 188 Q74 114 96 68 Q138 22 222 26 Q278 36 286 92 L262 84 Q276 112 246 106 L256 122 Q208 88 162 114 L152 198 L128 190 Q122 142 100 186 Z" fill="#1E1916" stroke="#1E1916" stroke-width="10" stroke-linejoin="round"/>
    ${brows}${eyes}${mouth}${sweat}
  </svg>`;
}

const kepalaHeroBelakang = `<svg width="360" height="320" viewBox="0 0 360 320" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="76" cy="176" rx="22" ry="28" fill="#D5A072" stroke="${OUTL}" stroke-width="11"/>
  <ellipse cx="284" cy="176" rx="22" ry="28" fill="#D5A072" stroke="${OUTL}" stroke-width="11"/>
  <rect x="84" y="48" width="192" height="226" rx="76" fill="#E6B284" stroke="${OUTL}" stroke-width="13"/>
  <path d="M86 202 Q74 116 96 66 Q128 24 180 22 Q232 24 264 66 Q286 116 274 202 Q234 226 180 228 Q126 226 86 202 Z" fill="#1E1916" stroke="#1E1916" stroke-width="11" stroke-linejoin="round"/>
  <path d="M132 62 Q180 42 228 62" stroke="#47413D" stroke-width="8" stroke-linecap="round" fill="none" opacity="0.55"/>
</svg>`;

// -------------------- PROFESOR GILA (TOKOH BARU MODULAR) --------------------
const profesorBadan = `<svg width="320" height="340" viewBox="0 0 320 340" xmlns="http://www.w3.org/2000/svg">
  <rect x="138" y="14" width="44" height="50" rx="14" fill="#EAB98E" stroke="${OUTL}" stroke-width="11"/>
  <!-- Celana gelap -->
  <rect x="86" y="232" width="148" height="72" rx="22" fill="#222833" stroke="${OUTL}" stroke-width="12"/>
  <!-- Jas lab putih panjang terbuka -->
  <path d="M68 104 Q74 48 160 44 Q246 48 252 104 L262 252 Q262 268 238 268 L82 268 Q58 268 58 252 Z" fill="#F3F6FA" stroke="${OUTL}" stroke-width="13" stroke-linejoin="round"/>
  <!-- Rompi biru-ungu gelap di tengah -->
  <path d="M116 48 L204 48 L198 242 L122 242 Z" fill="#2B3A67" stroke="${OUTL}" stroke-width="6" stroke-linejoin="round"/>
  <!-- Kerah putih kemeja & dasi kupu-kupu merah -->
  <path d="M128 48 L160 92 L192 48 Z" fill="#FFFFFF" stroke="${OUTL}" stroke-width="5" stroke-linejoin="round"/>
  <polygon points="160,72 138,60 138,84" fill="#D93025" stroke="${OUTL}" stroke-width="4" stroke-linejoin="round"/>
  <polygon points="160,72 182,60 182,84" fill="#D93025" stroke="${OUTL}" stroke-width="4" stroke-linejoin="round"/>
  <circle cx="160" cy="72" r="7" fill="#FF5A4E" stroke="${OUTL}" stroke-width="3"/>
  <!-- Kancing emas rompi -->
  <circle cx="160" cy="126" r="5" fill="#F2C14E"/><circle cx="160" cy="166" r="5" fill="#F2C14E"/><circle cx="160" cy="206" r="5" fill="#F2C14E"/>
  <!-- Lapel jas lab putih -->
  <path d="M116 48 L128 118 L92 98 Z" fill="#E3EAF2" stroke="${OUTL}" stroke-width="5" stroke-linejoin="round"/>
  <path d="M204 48 L192 118 L228 98 Z" fill="#E3EAF2" stroke="${OUTL}" stroke-width="5" stroke-linejoin="round"/>
  <!-- Saku dada jas + pulpen sian menyala & merah -->
  <rect x="206" y="138" width="34" height="36" rx="4" fill="#DCE5F0" stroke="${OUTL}" stroke-width="5"/>
  <rect x="213" y="114" width="8" height="28" rx="3" fill="#00D4FF" stroke="${OUTL}" stroke-width="3"/>
  <rect x="225" y="120" width="8" height="22" rx="3" fill="#E5382C" stroke="${OUTL}" stroke-width="3"/>
</svg>`;

function kepalaProfesorSvg(mode = "senang") {
  let brows = `<path d="M110 118 Q138 100 166 116" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round" fill="none"/>
               <path d="M194 116 Q222 100 250 118" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round" fill="none"/>`;
  let glassesY = 166;
  let eyes = `<circle cx="142" cy="166" r="10" fill="${OUTL}"/><circle cx="146" cy="161" r="3.5" fill="#FFF"/>
              <circle cx="218" cy="166" r="10" fill="${OUTL}"/><circle cx="222" cy="161" r="3.5" fill="#FFF"/>`;
  let mouth = `<path d="M148 228 Q180 252 212 228" stroke="${OUTL}" stroke-width="9" stroke-linecap="round" fill="none"/>`;
  if (mode === "kedip") {
    eyes = `<path d="M126 168 Q142 178 158 168" stroke="${OUTL}" stroke-width="9" stroke-linecap="round" fill="none"/>
            <path d="M202 168 Q218 178 234 168" stroke="${OUTL}" stroke-width="9" stroke-linecap="round" fill="none"/>`;
  } else if (mode === "licik") {
    brows = `<path d="M108 122 L164 112" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round" fill="none"/>
             <path d="M196 106 Q226 88 254 110" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round" fill="none"/>`;
    mouth = `<path d="M144 226 Q184 256 224 218 Z" fill="#FFF" stroke="${OUTL}" stroke-width="8" stroke-linejoin="round"/>`;
  } else if (mode === "kaget") {
    glassesY = 152;
    brows = `<path d="M110 100 Q138 82 166 96" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round" fill="none"/>
             <path d="M194 96 Q222 82 250 100" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round" fill="none"/>`;
    eyes = `<circle cx="142" cy="172" r="16" fill="#FFF" stroke="${OUTL}" stroke-width="5"/><circle cx="142" cy="172" r="6" fill="${OUTL}"/>
            <circle cx="218" cy="172" r="16" fill="#FFF" stroke="${OUTL}" stroke-width="5"/><circle cx="218" cy="172" r="6" fill="${OUTL}"/>`;
    mouth = `<ellipse cx="180" cy="236" rx="18" ry="22" fill="#6F2323" stroke="${OUTL}" stroke-width="9"/>`;
  }
  return `<svg width="360" height="320" viewBox="0 0 360 320" xmlns="http://www.w3.org/2000/svg">
    <defs><radialGradient id="skp" cx="44%" cy="32%" r="65%"><stop offset="0%" stop-color="#FFE1C2"/><stop offset="75%" stop-color="#F0BC8E"/><stop offset="100%" stop-color="#D49768"/></radialGradient></defs>
    <!-- Rambut putih jabrik gila di belakang kepala -->
    <path d="M52 166 L20 132 L64 118 L34 74 L88 82 L82 26 L132 58 L162 10 L188 52 L228 12 L236 62 L292 32 L274 86 L328 76 L296 122 L340 138 L302 168 Z" fill="#EEF3F8" stroke="${OUTL}" stroke-width="11" stroke-linejoin="round"/>
    <ellipse cx="76" cy="182" rx="22" ry="28" fill="#E6B284" stroke="${OUTL}" stroke-width="11"/>
    <ellipse cx="284" cy="182" rx="22" ry="28" fill="#E6B284" stroke="${OUTL}" stroke-width="11"/>
    <rect x="84" y="64" width="192" height="218" rx="74" fill="url(#skp)" stroke="${OUTL}" stroke-width="13"/>
    <!-- Poni jabrik putih bagian atas -->
    <path d="M90 120 Q116 58 180 56 Q244 58 270 120 Q232 94 180 96 Q128 94 90 120 Z" fill="#F4F8FC" stroke="${OUTL}" stroke-width="9" stroke-linejoin="round"/>
    <!-- Kacamata bulat besar sian -->
    <circle cx="142" cy="${glassesY}" r="34" fill="#9AF0FF" fill-opacity="0.58" stroke="#303B4A" stroke-width="10"/>
    <circle cx="218" cy="${glassesY}" r="34" fill="#9AF0FF" fill-opacity="0.58" stroke="#303B4A" stroke-width="10"/>
    <line x1="176" y1="${glassesY}" x2="184" y2="${glassesY}" stroke="#303B4A" stroke-width="10"/>
    <line x1="90" y1="${glassesY}" x2="108" y2="${glassesY}" stroke="#303B4A" stroke-width="9"/>
    <line x1="252" y1="${glassesY}" x2="270" y2="${glassesY}" stroke="#303B4A" stroke-width="9"/>
    ${eyes}
    <path d="M126 ${glassesY - 18} Q138 ${glassesY - 24} 148 ${glassesY - 16}" stroke="#FFF" stroke-width="5" stroke-linecap="round" fill="none" opacity="0.75"/>
    <path d="M202 ${glassesY - 18} Q214 ${glassesY - 24} 224 ${glassesY - 16}" stroke="#FFF" stroke-width="5" stroke-linecap="round" fill="none" opacity="0.75"/>
    ${brows}
    <!-- Kumis putih lebat khas profesor -->
    <path d="M122 212 Q152 184 180 206 Q208 184 238 212 Q212 226 180 214 Q148 226 122 212 Z" fill="#FFFFFF" stroke="${OUTL}" stroke-width="7" stroke-linejoin="round"/>
    ${mouth}
  </svg>`;
}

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
  if (alas === "warga") {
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

// -------------------- CROWD BILLBOARD (PENONTON PANGGUNG 2100) --------------------
function crowdSvg({ variant = 1, kaget = false }) {
  const defs = `${batikMaroonDefs}${tunikBungaDefs}${flanelRedDefs}${flanelTealDefs}`;
  let body, head;
  if (variant === 1) {
    body = `<path d="M110 300 Q114 252 190 248 Q266 252 270 300 L274 432 Q274 450 252 450 L128 450 Q106 450 106 432 Z" fill="url(#batikM)" stroke="${OUTL}" stroke-width="12"/>`;
    head = `<rect x="122" y="84" width="136" height="160" rx="58" fill="#EBB98B" stroke="${OUTL}" stroke-width="12"/>
            <path d="M120 132 L128 70 Q190 56 252 70 L260 132 Q190 116 120 132 Z" fill="#1D1C22" stroke="${OUTL}" stroke-width="10"/>`;
  } else if (variant === 2) {
    body = `<path d="M108 300 Q114 252 190 248 Q266 252 272 300 L282 466 L98 466 Z" fill="url(#tunikO)" stroke="${OUTL}" stroke-width="12"/>`;
    head = `<path d="M104 256 Q96 142 122 100 Q150 62 190 60 Q230 62 258 100 Q284 142 276 256 Z" fill="#EFE0C6" stroke="${OUTL}" stroke-width="12"/>
            <rect x="134" y="102" width="112" height="136" rx="52" fill="#F2C69B" stroke="${OUTL}" stroke-width="8"/>`;
  } else if (variant === 3) {
    body = `<path d="M110 300 Q114 252 190 248 Q266 252 270 300 L274 432 Q274 450 252 450 L128 450 Q106 450 106 432 Z" fill="url(#flRed)" stroke="${OUTL}" stroke-width="12"/>`;
    head = `<rect x="122" y="84" width="136" height="160" rx="58" fill="#EBB98B" stroke="${OUTL}" stroke-width="12"/>
            <path d="M122 150 Q122 72 190 68 Q258 72 258 150 Q232 108 190 112 Q148 108 122 150 Z" fill="#2A211C" stroke="${OUTL}" stroke-width="10"/>`;
  } else {
    body = `<path d="M110 300 Q114 252 190 248 Q266 252 270 300 L274 432 Q274 450 252 450 L128 450 Q106 450 106 432 Z" fill="url(#flTeal)" stroke="${OUTL}" stroke-width="12"/>`;
    head = `<rect x="122" y="84" width="136" height="160" rx="58" fill="#E2AE80" stroke="${OUTL}" stroke-width="12"/>
            <path d="M120 144 Q134 62 190 64 Q246 62 260 144 Q236 106 190 106 Q144 106 120 144 Z" fill="#1E1916" stroke="${OUTL}" stroke-width="10"/>`;
  }
  const face = kaget
    ? `<circle cx="168" cy="160" r="10" fill="${OUTL}"/><circle cx="212" cy="160" r="10" fill="${OUTL}"/><ellipse cx="190" cy="204" rx="14" ry="18" fill="#6F2323" stroke="${OUTL}" stroke-width="6"/>`
    : `<path d="M156 164 Q168 148 180 164" stroke="${OUTL}" stroke-width="8" stroke-linecap="round" fill="none"/>
       <path d="M200 164 Q212 148 224 164" stroke="${OUTL}" stroke-width="8" stroke-linecap="round" fill="none"/>
       <path d="M164 196 Q190 226 216 196 Z" fill="#FFF" stroke="${OUTL}" stroke-width="7"/>`;
  return `<svg width="380" height="720" viewBox="0 0 380 720" xmlns="http://www.w3.org/2000/svg">
    <defs>${defs}</defs>
    <line x1="158" y1="456" x2="152" y2="672" stroke="${OUTL}" stroke-width="20" stroke-linecap="round"/>
    <line x1="222" y1="456" x2="228" y2="672" stroke="${OUTL}" stroke-width="20" stroke-linecap="round"/>
    <rect x="114" y="666" width="60" height="28" rx="10" fill="#3B424D" stroke="${OUTL}" stroke-width="8"/>
    <rect x="206" y="666" width="60" height="28" rx="10" fill="#3B424D" stroke="${OUTL}" stroke-width="8"/>
    <path d="M114 294 Q68 274 72 208" stroke="${OUTL}" stroke-width="18" stroke-linecap="round" fill="none"/><circle cx="72" cy="204" r="18" fill="#F2C8A0" stroke="${OUTL}" stroke-width="8"/>
    <path d="M266 294 Q312 272 308 198" stroke="${OUTL}" stroke-width="18" stroke-linecap="round" fill="none"/><circle cx="308" cy="194" r="18" fill="#F2C8A0" stroke="${OUTL}" stroke-width="8"/>
    ${body}${head}${face}
  </svg>`;
}

// -------------------- PROP & LAYAR / LABEL TAJAM --------------------
const propRemote = `<svg width="140" height="200" viewBox="0 0 140 200" xmlns="http://www.w3.org/2000/svg">
  <line x1="70" y1="12" x2="70" y2="48" stroke="#94A3B8" stroke-width="10" stroke-linecap="round"/>
  <circle cx="70" cy="16" r="11" fill="#00E5FF" stroke="${OUTL}" stroke-width="5"/>
  <rect x="26" y="48" width="88" height="138" rx="18" fill="#334155" stroke="${OUTL}" stroke-width="10"/>
  <circle cx="70" cy="108" r="28" fill="#FF3B30" stroke="#7A1812" stroke-width="6"/>
  <circle cx="62" cy="100" r="7" fill="#FF9A94"/>
  <rect x="48" y="152" width="44" height="14" rx="5" fill="#00E5FF"/>
</svg>`;

const propTongkat = `<svg width="90" height="240" viewBox="0 0 90 240" xmlns="http://www.w3.org/2000/svg">
  <path d="M40 16 Q56 110 38 226" stroke="#6D482A" stroke-width="20" stroke-linecap="round" fill="none"/>
  <path d="M40 16 Q56 110 38 226" stroke="${OUTL}" stroke-width="6" stroke-linecap="round" fill="none" opacity="0.45"/>
  <path d="M46 66 Q72 48 80 28 Q54 34 46 66 Z" fill="#4D8F32" stroke="${OUTL}" stroke-width="4"/>
</svg>`;

const layarSiap = `<svg width="640" height="320" viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="620" height="300" rx="26" fill="#0A2547" stroke="#00E5FF" stroke-width="14"/>
  <text x="320" y="122" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="60" fill="#00E5FF" letter-spacing="3">MESIN WAKTU</text>
  <line x1="80" y1="158" x2="560" y2="158" stroke="#00E5FF" stroke-width="4" opacity="0.5"/>
  <text x="320" y="236" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="54" fill="#FFF">SIAP UJI • 05:00</text>
</svg>`;

const spandukPanggung = `<svg width="960" height="220" viewBox="0 0 960 220" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="spGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0C2D57"/>
      <stop offset="50%" stop-color="#134E7C"/>
      <stop offset="100%" stop-color="#0C2D57"/>
    </linearGradient>
  </defs>
  <rect x="8" y="8" width="944" height="204" rx="22" fill="url(#spGrad)" stroke="#FFD23F" stroke-width="12"/>
  <rect x="24" y="24" width="912" height="172" rx="14" fill="none" stroke="#00E5FF" stroke-width="4" opacity="0.85"/>
  <text x="480" y="108" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="52" fill="#FFD23F" letter-spacing="2">UJI COBA MESIN WAKTU</text>
  <text x="480" y="164" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="32" fill="#FFFFFF" letter-spacing="5">EKSPERIMEN TERBUKA • GRATIS</text>
</svg>`;

// -------------------- TEKSTUR BOTANI & LANTAI HUTAN TAJAM (SOLID ALPHA 0/1) --------------------
function buatRng(seed) {
  let s = seed >>> 0;
  return () => { s = (Math.imul(1664525, s) + 1013904223) >>> 0; return s / 4294967296; };
}

function buildDaunMonsteraSvg() {
  const leaves = [
    { cx: 140, cy: 310, rx: 86, ry: 118, rot: -48, c0: "#173D1B", c1: "#2F6C2B", v: "#5F9C42" },
    { cx: 372, cy: 300, rx: 84, ry: 115, rot: 46, c0: "#1A471E", c1: "#36782E", v: "#6AA849" },
    { cx: 185, cy: 215, rx: 92, ry: 128, rot: -22, c0: "#245C25", c1: "#4C8F35", v: "#85C45A" },
    { cx: 332, cy: 210, rx: 88, ry: 124, rot: 24, c0: "#205322", c1: "#458430", v: "#7BB950" },
    { cx: 256, cy: 175, rx: 98, ry: 138, rot: -2, c0: "#2D6D29", c1: "#64A83F", v: "#9BD468" },
    { cx: 258, cy: 318, rx: 74, ry: 100, rot: 6, c0: "#35782C", c1: "#72B548", v: "#A6DB74" },
  ];
  const defs = leaves.map((l, i) => `<linearGradient id="mg${i}" x1="0" y1="1" x2="0.4" y2="0"><stop offset="0%" stop-color="${l.c0}"/><stop offset="100%" stop-color="${l.c1}"/></linearGradient>`).join("");
  let stems = leaves.map(l => `<path d="M256 500 Q${(256 + l.cx) * 0.5} ${(500 + l.cy) * 0.52} ${l.cx} ${l.cy + 40}" stroke="#234F20" stroke-width="14" stroke-linecap="round" fill="none"/>`).join("");
  let body = leaves.map((l, i) => `<g transform="translate(${l.cx},${l.cy}) rotate(${l.rot})">
      <path d="M0 ${l.ry} C ${-l.rx * 1.15} ${l.ry * 0.55}, ${-l.rx * 1.1} ${-l.ry * 0.35}, 0 ${-l.ry} C ${l.rx * 1.1} ${-l.ry * 0.35}, ${l.rx * 1.15} ${l.ry * 0.55}, 0 ${l.ry} Z" fill="url(#mg${i})"/>
      <path d="M0 ${l.ry * 0.92} L0 ${-l.ry * 0.88}" stroke="${l.v}" stroke-width="4.5" stroke-linecap="round" opacity="0.72"/>
      <path d="M0 ${l.ry * 0.35} Q${-l.rx * 0.45} ${l.ry * 0.15} ${-l.rx * 0.72} ${-l.ry * 0.05} M0 ${l.ry * 0.35} Q${l.rx * 0.45} ${l.ry * 0.15} ${l.rx * 0.72} ${-l.ry * 0.05}" stroke="${l.v}" stroke-width="2.6" fill="none" opacity="0.52" stroke-linecap="round"/>
      <path d="M0 0 Q${-l.rx * 0.48} ${-l.ry * 0.22} ${-l.rx * 0.74} ${-l.ry * 0.42} M0 0 Q${l.rx * 0.48} ${-l.ry * 0.22} ${l.rx * 0.74} ${-l.ry * 0.42}" stroke="${l.v}" stroke-width="2.4" fill="none" opacity="0.48" stroke-linecap="round"/>
      <ellipse cx="${l.rx * 0.18}" cy="${-l.ry * 0.16}" rx="${l.rx * 0.24}" ry="${l.ry * 0.38}" fill="#C8F088" opacity="0.14"/>
    </g>`).join("");
  return `<svg width="512" height="512" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg"><defs>${defs}</defs>${stems}${body}</svg>`;
}

function buildDaunPakisSvg() {
  const fronds = [
    { ang: -56, len: 390, w: 62, c: "#1A441C", h: "#367329" },
    { ang: -28, len: 435, w: 68, c: "#245923", h: "#4B8C31" },
    { ang: 0, len: 455, w: 72, c: "#2F6E2A", h: "#67B03E" },
    { ang: 30, len: 430, w: 66, c: "#215321", h: "#43852E" },
    { ang: 58, len: 385, w: 60, c: "#183E1B", h: "#316926" },
  ];
  let out = "";
  for (const f of fronds) {
    let pinnae = "";
    const n = 16;
    for (let i = 1; i <= n; i++) {
      const t = i / (n + 1);
      const y = -t * f.len;
      const pw = f.w * Math.sin(Math.pow(t, 0.72) * Math.PI) * 1.15;
      const col = i % 3 === 0 ? f.h : f.c;
      pinnae += `<path d="M0 ${y + 6} Q${-pw * 0.55} ${y - 10} ${-pw} ${y - 16} Q${-pw * 0.52} ${y + 5} 0 ${y + 12} Z" fill="${col}"/>`;
      pinnae += `<path d="M0 ${y + 6} Q${pw * 0.55} ${y - 10} ${pw} ${y - 16} Q${pw * 0.52} ${y + 5} 0 ${y + 12} Z" fill="${col}"/>`;
    }
    out += `<g transform="translate(256,496) rotate(${f.ang})">
      <line x1="0" y1="0" x2="0" y2="${-f.len}" stroke="#234F1E" stroke-width="7.5" stroke-linecap="round"/>
      ${pinnae}
    </g>`;
  }
  return `<svg width="512" height="512" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg">${out}</svg>`;
}

function buildDaunSemakSvg() {
  const rng = buatRng(901);
  const cols = ["#153618", "#1E4A1E", "#285D24", "#34722A", "#468932", "#5DA039", "#74B844", "#8EC950"];
  const defs = cols.map((c, i) => `<linearGradient id="sg${i}" x1="0" y1="1" x2="0" y2="0"><stop offset="0%" stop-color="${cols[Math.max(0, i - 1)]}"/><stop offset="100%" stop-color="${c}"/></linearGradient>`).join("");
  let items = "";
  for (let i = 0; i < 72; i++) {
    const cx = 64 + rng() * 384;
    const cy = 92 + rng() * 372;
    const rot = -78 + rng() * 156;
    const len = 56 + rng() * 94;
    const wid = 17 + rng() * 28;
    const bias = (490 - cy) / 420;
    const ci = Math.min(cols.length - 1, Math.max(0, Math.floor((rng() * 0.55 + bias * 0.55) * cols.length)));
    items += `<g transform="translate(${cx.toFixed(1)},${cy.toFixed(1)}) rotate(${rot.toFixed(1)})">
      <path d="M0 ${len * 0.45} C ${-wid} ${len * 0.1}, ${-wid * 0.85} ${-len * 0.35}, 0 ${-len * 0.58} C ${wid * 0.85} ${-len * 0.35}, ${wid} ${len * 0.1}, 0 ${len * 0.45} Z" fill="url(#sg${ci})"/>
      <line x1="0" y1="${len * 0.38}" x2="0" y2="${-len * 0.44}" stroke="#A4DC64" stroke-width="1.6" opacity="0.45"/>
    </g>`;
  }
  return `<svg width="512" height="512" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg"><defs>${defs}</defs>${items}</svg>`;
}

function buildDaunKanopiSvg() {
  const rng = buatRng(777);
  const cols = ["#133216", "#1B431B", "#255722", "#316D28", "#43842F", "#5BA038", "#7BC046"];
  const defs = cols.map((c, i) => `<linearGradient id="kg${i}" x1="0" y1="1" x2="0" y2="0"><stop offset="0%" stop-color="${cols[Math.max(0, i - 1)]}"/><stop offset="100%" stop-color="${c}"/></linearGradient>`).join("");
  let twigs = `
    <path d="M256 12 Q242 140 165 260 Q118 330 78 392" stroke="#3B2B1B" stroke-width="15" fill="none" stroke-linecap="round"/>
    <path d="M256 12 Q278 135 346 250 Q392 325 436 390" stroke="#3B2B1B" stroke-width="13" fill="none" stroke-linecap="round"/>
    <path d="M256 45 Q250 185 260 365" stroke="#332417" stroke-width="11" fill="none" stroke-linecap="round"/>`;
  let leaves = "";
  for (let i = 0; i < 76; i++) {
    const cx = 42 + rng() * 428;
    const cy = 28 + rng() * 412;
    const dx = cx - 256, dy = cy - 190;
    if (dx * dx + dy * dy > 228 * 228) continue;
    const rot = -180 + rng() * 360;
    const len = 46 + rng() * 80;
    const wid = 16 + rng() * 24;
    const ci = Math.min(cols.length - 1, Math.floor((rng() * 0.72 + (1 - cy / 480) * 0.28) * cols.length));
    leaves += `<g transform="translate(${cx.toFixed(1)},${cy.toFixed(1)}) rotate(${rot.toFixed(1)})">
      <path d="M0 ${len * 0.45} C ${-wid} ${len * 0.1}, ${-wid * 0.8} ${-len * 0.35}, 0 ${-len * 0.56} C ${wid * 0.8} ${-len * 0.35}, ${wid} ${len * 0.1}, 0 ${len * 0.45} Z" fill="url(#kg${ci})"/>
      <line x1="0" y1="${len * 0.34}" x2="0" y2="${-len * 0.40}" stroke="#9ED862" stroke-width="1.3" opacity="0.35"/>
    </g>`;
  }
  return `<svg width="512" height="512" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg"><defs>${defs}</defs>${twigs}${leaves}</svg>`;
}

function buildDaunSulurSvg() {
  const rng = buatRng(555);
  const cols = ["#1E5422", "#2D712A", "#448E34", "#63B042"];
  let vine = `<path d="M128 0 Q92 95 142 185 Q176 268 118 355 Q86 440 136 535 Q154 585 126 640" stroke="#3F2F1D" stroke-width="10" fill="none" stroke-linecap="round"/>`;
  let leaves = "";
  for (let i = 0; i < 32; i++) {
    const y = 16 + i * 19.5;
    const vx = 128 + Math.sin(y * 0.022) * 28;
    const side = i % 2 === 0 ? -1 : 1;
    const lx = vx + side * (22 + rng() * 24);
    const ly = y + (rng() - 0.5) * 10;
    const rot = side * (48 + rng() * 34);
    const sc = 0.72 + rng() * 0.54;
    const col = cols[Math.floor(rng() * cols.length)];
    leaves += `<g transform="translate(${lx.toFixed(1)},${ly.toFixed(1)}) rotate(${rot.toFixed(1)}) scale(${sc.toFixed(2)})">
      <path d="M0 18 C -22 6, -24 -18, 0 -30 C 24 -18, 22 6, 0 18 Z" fill="${col}"/>
      <line x1="0" y1="14" x2="0" y2="-22" stroke="#92D160" stroke-width="1.8" opacity="0.6"/>
    </g>`;
  }
  return `<svg width="256" height="640" viewBox="0 0 256 640" xmlns="http://www.w3.org/2000/svg">${vine}${leaves}</svg>`;
}

function buildDaunHeliconiaSvg() {
  const blades = [
    { x: 146, y: 248, rot: -38, w: 66, h: 175, c0: "#17481C", c1: "#2A722A" },
    { x: 368, y: 252, rot: 38, w: 64, h: 172, c0: "#1A4F20", c1: "#2F7B2E" },
    { x: 196, y: 185, rot: -18, w: 72, h: 195, c0: "#246425", c1: "#429136" },
    { x: 322, y: 190, rot: 20, w: 70, h: 190, c0: "#215D23", c1: "#3B8832" },
    { x: 256, y: 168, rot: -2, w: 76, h: 210, c0: "#2A6F28", c1: "#50A63B" },
  ];
  const defs = blades.map((b, i) => `<linearGradient id="hg${i}" x1="0" y1="1" x2="0.2" y2="0"><stop offset="0%" stop-color="${b.c0}"/><stop offset="100%" stop-color="${b.c1}"/></linearGradient>`).join("");
  let out = "";
  for (let i = 0; i < blades.length; i++) {
    const b = blades[i];
    out += `<path d="M256 502 Q${(256 + b.x) * 0.5} 375 ${b.x} ${b.y + 80}" stroke="#2F6120" stroke-width="14" fill="none" stroke-linecap="round"/>`;
    out += `<g transform="translate(${b.x},${b.y}) rotate(${b.rot})">
      <path d="M0 ${b.h * 0.55} C ${-b.w} ${b.h * 0.25}, ${-b.w * 0.9} ${-b.h * 0.35}, 0 ${-b.h * 0.62} C ${b.w * 0.9} ${-b.h * 0.35}, ${b.w} ${b.h * 0.25}, 0 ${b.h * 0.55} Z" fill="url(#hg${i})"/>
      <line x1="0" y1="${b.h * 0.52}" x2="0" y2="${-b.h * 0.54}" stroke="#AEDB6A" stroke-width="5.5" stroke-linecap="round" opacity="0.8"/>
      <path d="M0 10 L${-b.w * 0.68} -10 M0 10 L${b.w * 0.68} -10 M0 -30 L${-b.w * 0.6} -50 M0 -30 L${b.w * 0.6} -50 M0 50 L${-b.w * 0.62} 32 M0 50 L${b.w * 0.62} 32" stroke="#90C752" stroke-width="1.8" opacity="0.45"/>
      <ellipse cx="${b.w * 0.2}" cy="${-b.h * 0.08}" rx="${b.w * 0.22}" ry="${b.h * 0.32}" fill="#E0FFA8" opacity="0.14"/>
    </g>`;
  }
  const drawFlower = (fx, fy, sc = 1) => {
    let br = `<path d="M256 502 Q${fx} ${fy + 110} ${fx} ${fy - 55}" stroke="#3B7024" stroke-width="10" fill="none"/>`;
    for (let i = 0; i < 6; i++) {
      const side = i % 2 === 0 ? -1 : 1;
      const by = fy + 62 - i * 24;
      const tx = fx + side * (58 * sc);
      br += `<path d="M${fx} ${by} Q${fx + side * 34 * sc} ${by - 20 * sc} ${tx} ${by - 8 * sc} Q${fx + side * 38 * sc} ${by + 20 * sc} ${fx} ${by + 16} Z" fill="#D9231E"/>`;
      br += `<path d="M${fx + side * 34 * sc} ${by - 12 * sc} Q${fx + side * 52 * sc} ${by - 10 * sc} ${tx} ${by - 8 * sc} Q${fx + side * 46 * sc} ${by + 8 * sc} ${fx + side * 26 * sc} ${by + 8 * sc} Z" fill="#FFD23F"/>`;
    }
    return br;
  };
  out += drawFlower(174, 290, 0.92) + drawFlower(334, 272, 1.0);
  return `<svg width="512" height="512" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg"><defs>${defs}</defs>${out}</svg>`;
}

function buildTanahSerasahSvg() {
  const rng = buatRng(2026);
  let moss = "";
  for (let i = 0; i < 70; i++) {
    const cx = rng() * 1024, cy = rng() * 1024;
    const r = 52 + rng() * 98;
    const c = i % 3 === 0 ? "#385220" : (i % 3 === 1 ? "#2B4018" : "#3E2D1B");
    moss += `<circle cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="${r.toFixed(1)}" fill="${c}" opacity="${(0.30 + rng() * 0.28).toFixed(2)}"/>`;
  }
  const lcols = ["#6E4F28", "#8B6735", "#4C5926", "#3D2B18", "#7A582C", "#5E6B2B", "#4F381E", "#9C7138"];
  let litter = "";
  for (let i = 0; i < 680; i++) {
    const cx = rng() * 1024, cy = rng() * 1024;
    const rot = rng() * 360;
    const len = 18 + rng() * 44;
    const wid = 6 + rng() * 15;
    const col = lcols[Math.floor(rng() * lcols.length)];
    litter += `<g transform="translate(${cx.toFixed(1)},${cy.toFixed(1)}) rotate(${rot.toFixed(1)})">
      <path d="M${-len / 2} 0 Q0 ${-wid} ${len / 2} 0 Q0 ${wid} ${-len / 2} 0 Z" fill="${col}"/>
    </g>`;
  }
  let twigs = "";
  for (let i = 0; i < 78; i++) {
    const x1 = rng() * 1024, y1 = rng() * 1024;
    const a = rng() * Math.PI * 2;
    const d = 28 + rng() * 76;
    twigs += `<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${(x1 + Math.cos(a) * d).toFixed(1)}" y2="${(y1 + Math.sin(a) * d).toFixed(1)}" stroke="#261A0E" stroke-width="${(2.0 + rng() * 2.4).toFixed(1)}" stroke-linecap="round"/>`;
  }
  return `<svg width="1024" height="1024" viewBox="0 0 1024 1024" xmlns="http://www.w3.org/2000/svg">
    <defs><filter id="softMoss" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="28"/></filter></defs>
    <rect width="1024" height="1024" fill="#2A2016"/><g filter="url(#softMoss)">${moss}</g>${twigs}${litter}</svg>`;
}

const layar5Menit = `<svg width="640" height="260" viewBox="0 0 640 260" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="620" height="240" rx="28" fill="#0A2547" stroke="#00E5FF" stroke-width="14"/>
  <text x="320" y="108" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="42" fill="#9AF0FF" letter-spacing="3">KEMBALI DALAM</text>
  <text x="320" y="196" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="68" fill="#FFD23F" letter-spacing="2">5 MENIT LAGI!</text>
</svg>`;

const layarMerah24 = `<svg width="640" height="320" viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="620" height="300" rx="26" fill="#2A090C" stroke="#FF2A2A" stroke-width="16"/>
  <text x="320" y="96" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="50" fill="#FF5C5C" letter-spacing="3">PENDINGINAN!</text>
  <rect x="52" y="122" width="536" height="96" rx="16" fill="#FF2A2A"/>
  <text x="320" y="190" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="54" fill="#FFF" letter-spacing="2">TUNGGU 24 JAM</text>
  <text x="320" y="274" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="38" fill="#FFD23F" letter-spacing="4">PINTU TERKUNCI</text>
</svg>`;

const tandaStop = `<svg width="540" height="540" viewBox="0 0 540 540" xmlns="http://www.w3.org/2000/svg">
  <polygon points="164,22 376,22 518,164 518,376 376,518 164,518 22,376 22,164" fill="#E02424" stroke="#FFF" stroke-width="24" stroke-linejoin="round"/>
  <text x="270" y="294" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="136" fill="#FFF" letter-spacing="4">STOP!</text>
  <text x="270" y="366" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="34" fill="#FFD23F" letter-spacing="2">DIAM DEKAT KAPSUL</text>
</svg>`;

const labelAmazonUkur = `<svg width="920" height="260" viewBox="0 0 920 260" xmlns="http://www.w3.org/2000/svg">
  <rect x="12" y="12" width="896" height="236" rx="28" fill="#0B1912" stroke="#FFD23F" stroke-width="14"/>
  <text x="460" y="96" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="56" fill="#FFD23F" letter-spacing="4">HUTAN AMAZON</text>
  <text x="460" y="168" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="68" fill="#FFF">±5,5–6 JUTA KM²</text>
  <text x="460" y="218" text-anchor="middle" font-family="Arial, sans-serif" font-weight="800" font-size="26" fill="#A8E6B4" letter-spacing="2">PERKIRAAN LUAS (WWF / BRITANNICA)</text>
</svg>`;

const labelKamuSini = `<svg width="520" height="160" viewBox="0 0 520 160" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="500" height="140" rx="28" fill="#E02424" stroke="#FFF" stroke-width="14"/>
  <text x="260" y="102" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="54" fill="#FFD23F" letter-spacing="2">KAMU DI SINI</text>
</svg>`;

const tandaNoBuru = `<svg width="760" height="240" viewBox="0 0 760 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="740" height="220" rx="24" fill="#172A1E" stroke="#4ADE80" stroke-width="14"/>
  <text x="380" y="110" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="56" fill="#FFF" letter-spacing="2">TAK PERLU BERBURU</text>
  <text x="380" y="176" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="38" fill="#FFD23F" letter-spacing="2">TAHAN BERMINGGU-MINGGU</text>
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
await renderSvg("hero_kaki_belakang_sepatu.png", 150, 416, kakiSvg("sepatu", true));

await renderSvg("profesor_badan.png", 320, 340, profesorBadan);
for (const m of ["senang", "licik", "kaget", "kedip"]) {
  await renderSvg(`profesor_kepala_${m}.png`, 360, 320, kepalaProfesorSvg(m));
}
await renderSvg("profesor_lengan_atas.png", 96, 156, lenganAtasSvg("#F3F6FA"));
await renderSvg("warga_lengan_bawah.png", 96, 168, lenganBawahSvg());
await renderSvg("warga_kaki.png", 150, 416, kakiSvg("warga", false));

for (let i = 1; i <= 4; i++) {
  await renderSvg(`crowd_cheer_${i}.png`, 380, 720, crowdSvg({ variant: i, kaget: false }));
  await renderSvg(`crowd_kaget_${i}.png`, 380, 720, crowdSvg({ variant: i, kaget: true }));
}

await renderSvg("prop_remote.png", 140, 200, propRemote);
await renderSvg("prop_tongkat.png", 90, 240, propTongkat);
await renderSvg("layar_siap.png", 640, 320, layarSiap, "#0A2547");
await renderSvg("spanduk_panggung.png", 960, 220, spandukPanggung, "#0C2D57");
await renderSvg("daun_monstera.png", 512, 512, buildDaunMonsteraSvg());
await renderSvg("daun_pakis.png", 512, 512, buildDaunPakisSvg());
await renderSvg("daun_semak.png", 512, 512, buildDaunSemakSvg());
await renderSvg("daun_kanopi.png", 512, 512, buildDaunKanopiSvg());
await renderSvg("daun_sulur.png", 256, 640, buildDaunSulurSvg());
await renderSvg("daun_heliconia.png", 512, 512, buildDaunHeliconiaSvg());
await renderSvg("tanah_serasah.png", 1024, 1024, buildTanahSerasahSvg(), "#2C2217");
await renderSvg("layar_5menit.png", 640, 260, layar5Menit, "#0A2547");
await renderSvg("layar_merah_24jam.png", 640, 320, layarMerah24, "#2A090C");
await renderSvg("tanda_stop.png", 540, 540, tandaStop);
await renderSvg("label_amazon_ukur.png", 920, 260, labelAmazonUkur, "#0B1912");
await renderSvg("label_kamu_sini.png", 520, 160, labelKamuSini, "#E02424");
await renderSvg("tanda_no_buru.png", 760, 240, tandaNoBuru, "#172A1E");

// -------------------- HERO KOTOR & COMPANG-CAMPING (AKHIR DI PANGGUNG) --------------------
const heroBadanKotor = `<svg width="320" height="340" viewBox="0 0 320 340" xmlns="http://www.w3.org/2000/svg">
  <defs>${flanelTealDefs}</defs>
  <rect x="138" y="14" width="44" height="50" rx="14" fill="#C99669" stroke="${OUTL}" stroke-width="11"/>
  <rect x="86" y="232" width="148" height="72" rx="22" fill="#232833" stroke="${OUTL}" stroke-width="12"/>
  <rect x="82" y="232" width="156" height="22" rx="5" fill="#4A2E1A" stroke="${OUTL}" stroke-width="6"/>
  <rect x="142" y="229" width="36" height="28" rx="4" fill="#C99C3B" stroke="${OUTL}" stroke-width="5"/>
  <path d="M72 104 Q76 48 160 44 Q244 48 248 104 L250 185 L236 208 L248 228 L226 244 L214 226 L194 242 L172 228 L146 242 L124 224 L98 244 L76 226 L88 202 L68 182 Z" fill="url(#flTeal)" stroke="${OUTL}" stroke-width="13" stroke-linejoin="round"/>
  <path d="M124 48 Q160 66 196 48 L194 226 L176 214 L154 234 L126 224 Z" fill="#D9D2C2" stroke="${OUTL}" stroke-width="6" stroke-linejoin="round"/>
  <path d="M120 48 L134 94 L106 86 Z" fill="#103D4A" stroke="${OUTL}" stroke-width="5" stroke-linejoin="round"/>
  <path d="M200 48 L186 94 L214 86 Z" fill="#103D4A" stroke="${OUTL}" stroke-width="5" stroke-linejoin="round"/>
  <!-- Bercak lumpur & robekan -->
  <ellipse cx="110" cy="148" rx="34" ry="24" fill="#5A3C22" opacity="0.82"/>
  <ellipse cx="206" cy="188" rx="38" ry="26" fill="#4E331B" opacity="0.85"/>
  <ellipse cx="152" cy="126" rx="22" ry="15" fill="#634224" opacity="0.72"/>
  <ellipse cx="168" cy="216" rx="44" ry="20" fill="#462C17" opacity="0.84"/>
  <path d="M84 116 L108 134 L94 140 L118 158" stroke="#1A1410" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M222 92 L202 114 L216 118 L194 136" stroke="#1A1410" stroke-width="5" fill="none" stroke-linecap="round"/>
  <!-- Daun nempel -->
  <path d="M126 78 Q106 58 92 78 Q108 92 126 78 Z" fill="#3B7A2C" stroke="${OUTL}" stroke-width="4"/>
  <path d="M236 164 Q256 144 246 128 Q224 142 236 164 Z" fill="#4A8F32" stroke="${OUTL}" stroke-width="4"/>
  <path d="M136 266 Q162 252 178 274 Q158 292 136 266 Z" fill="#52361D" opacity="0.78"/>
</svg>`;

const heroBadanSampingKotor = `<svg width="300" height="340" viewBox="0 0 300 340" xmlns="http://www.w3.org/2000/svg">
  <defs>${flanelTealDefs}</defs>
  <rect x="128" y="14" width="44" height="50" rx="14" fill="#C99669" stroke="${OUTL}" stroke-width="11"/>
  <rect x="92" y="232" width="116" height="72" rx="22" fill="#232833" stroke="${OUTL}" stroke-width="12"/>
  <path d="M84 104 Q88 48 150 44 Q212 48 216 104 L218 206 L204 238 L178 226 L146 244 L112 228 L84 240 Z" fill="url(#flTeal)" stroke="${OUTL}" stroke-width="13" stroke-linejoin="round"/>
  <path d="M168 50 L198 54 L206 226 L170 226 Z" fill="#D5CEC0" stroke="${OUTL}" stroke-width="6" stroke-linejoin="round"/>
  <ellipse cx="144" cy="176" rx="40" ry="26" fill="#53371E" opacity="0.82"/>
  <ellipse cx="182" cy="126" rx="20" ry="14" fill="#634224" opacity="0.72"/>
  <path d="M108 118 L138 142" stroke="#1A1410" stroke-width="5" stroke-linecap="round"/>
</svg>`;

const heroBadanBelakangKotor = `<svg width="320" height="340" viewBox="0 0 320 340" xmlns="http://www.w3.org/2000/svg">
  <defs>${flanelTealDefs}</defs>
  <rect x="138" y="14" width="44" height="50" rx="14" fill="#BA885C" stroke="${OUTL}" stroke-width="11"/>
  <rect x="86" y="232" width="148" height="72" rx="22" fill="#1F242D" stroke="${OUTL}" stroke-width="12"/>
  <path d="M72 104 Q76 48 160 44 Q244 48 248 104 L250 224 L224 242 L192 226 L160 242 L124 226 L88 244 L68 224 Z" fill="url(#flTeal)" stroke="${OUTL}" stroke-width="13" stroke-linejoin="round"/>
  <ellipse cx="152" cy="166" rx="58" ry="36" fill="#50351D" opacity="0.84"/>
  <ellipse cx="122" cy="112" rx="26" ry="18" fill="#614023" opacity="0.75"/>
  <path d="M214 114 Q236 96 226 80 Q206 94 214 114 Z" fill="#478B30" stroke="${OUTL}" stroke-width="4"/>
</svg>`;

function kepalaHeroKotor(mode = "senyum") {
  let base = kepalaHeroDepan(mode);
  const mud = `
    <ellipse cx="118" cy="196" rx="24" ry="14" fill="#5C3D22" opacity="0.76"/>
    <ellipse cx="242" cy="192" rx="22" ry="13" fill="#52351C" opacity="0.78"/>
    <ellipse cx="156" cy="248" rx="18" ry="9" fill="#634224" opacity="0.68"/>
    <ellipse cx="218" cy="108" rx="16" ry="9" fill="#4F331B" opacity="0.72"/>
    <path d="M222 52 Q256 26 266 56 Q244 68 222 52 Z" fill="#4C9134" stroke="${OUTL}" stroke-width="5"/>
    <path d="M112 72 L96 42 L124 58" stroke="#1E1916" stroke-width="8" stroke-linecap="round" fill="none"/>
    <path d="M254 88 L286 68 L266 102" stroke="#1E1916" stroke-width="8" stroke-linecap="round" fill="none"/>
  </svg>`;
  return base.replace("</svg>", mud);
}

// -------------------- LAYAR HIJAU, PROP SURVIVAL, & TANDA FAKTA --------------------
const layarHijauPulang = `<svg width="640" height="320" viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="620" height="300" rx="26" fill="#0B2E1A" stroke="#22C55E" stroke-width="16"/>
  <text x="320" y="96" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="48" fill="#86EFAC" letter-spacing="3">24 JAM SELESAI!</text>
  <rect x="52" y="122" width="536" height="96" rx="16" fill="#16A34A"/>
  <text x="320" y="190" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="54" fill="#FFF" letter-spacing="2">SIAP PULANG</text>
  <text x="320" y="274" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="38" fill="#FFD23F" letter-spacing="4">PINTU TERBUKA</text>
</svg>`;

const propCorongDaun = `<svg width="200" height="220" viewBox="0 0 200 220" xmlns="http://www.w3.org/2000/svg">
  <path d="M18 52 Q100 18 182 52 L112 198 Q100 212 88 198 Z" fill="#2F7A2E" stroke="${OUTL}" stroke-width="10" stroke-linejoin="round"/>
  <path d="M36 58 Q100 92 164 58 Q100 32 36 58 Z" fill="#1B4D1C" stroke="${OUTL}" stroke-width="6"/>
  <ellipse cx="100" cy="64" rx="48" ry="14" fill="#67D4FF" opacity="0.88"/>
  <path d="M100 84 L100 192" stroke="#8AD45A" stroke-width="5" stroke-linecap="round"/>
  <circle cx="96" cy="24" r="10" fill="#7CE0FF" stroke="${OUTL}" stroke-width="4"/>
  <circle cx="118" cy="40" r="7" fill="#7CE0FF" stroke="${OUTL}" stroke-width="3"/>
</svg>`;

const propSepatuMerah = `<svg width="240" height="170" viewBox="0 0 240 170" xmlns="http://www.w3.org/2000/svg">
  <path d="M26 124 L26 68 Q26 42 58 40 L94 40 L118 82 L198 92 Q220 96 220 124 Z" fill="#DE3A2E" stroke="${OUTL}" stroke-width="10" stroke-linejoin="round"/>
  <rect x="20" y="122" width="204" height="26" rx="12" fill="#F8F5EE" stroke="${OUTL}" stroke-width="9"/>
  <line x1="104" y1="64" x2="128" y2="58" stroke="#FFF" stroke-width="7" stroke-linecap="round"/>
  <line x1="116" y1="80" x2="140" y2="74" stroke="#FFF" stroke-width="7" stroke-linecap="round"/>
  <ellipse cx="64" cy="42" rx="28" ry="10" fill="#231814"/>
</svg>`;

const propJam15 = `<svg width="200" height="200" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
  <circle cx="100" cy="100" r="84" fill="#F8FAFC" stroke="${OUTL}" stroke-width="14"/>
  <circle cx="100" cy="100" r="70" fill="none" stroke="#1E293B" stroke-width="4" stroke-dasharray="4 14"/>
  <line x1="100" y1="100" x2="100" y2="42" stroke="${OUTL}" stroke-width="10" stroke-linecap="round"/>
  <line x1="100" y1="100" x2="148" y2="100" stroke="#E02424" stroke-width="12" stroke-linecap="round"/>
  <circle cx="100" cy="100" r="10" fill="${OUTL}"/>
</svg>`;

const tandaBakteri = `<svg width="820" height="250" viewBox="0 0 820 250" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="800" height="230" rx="26" fill="#2A0B0E" stroke="#FF443A" stroke-width="14"/>
  <text x="410" y="102" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="56" fill="#FFD23F" letter-spacing="2">AIR SUNGAI ≠ AMAN</text>
  <text x="410" y="176" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="40" fill="#FFF" letter-spacing="3">PENUH BAKTERI &amp; PARASIT</text>
</svg>`;

const tandaSemut24 = `<svg width="820" height="260" viewBox="0 0 820 260" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="800" height="240" rx="26" fill="#280E0A" stroke="#FF6B35" stroke-width="14"/>
  <text x="410" y="96" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="58" fill="#FFD23F" letter-spacing="2">SEMUT PELURU</text>
  <rect x="64" y="122" width="692" height="86" rx="16" fill="#E02424"/>
  <text x="410" y="182" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="46" fill="#FFF" letter-spacing="2">NYERI ± 24 JAM PENUH!</text>
</svg>`;

const tandaNoApi = `<svg width="560" height="560" viewBox="0 0 560 560" xmlns="http://www.w3.org/2000/svg">
  <circle cx="280" cy="280" r="244" fill="#1E293B" fill-opacity="0.92" stroke="#E02424" stroke-width="26"/>
  <path d="M280 124 Q358 228 334 328 Q318 390 280 398 Q232 390 220 326 Q210 268 252 224 Q246 270 278 272 Q262 204 280 124 Z" fill="#FF7A18"/>
  <path d="M280 228 Q312 288 302 338 Q290 368 280 370 Q260 366 256 334 Q254 294 280 228 Z" fill="#FFD23F"/>
  <line x1="108" y1="108" x2="452" y2="452" stroke="#E02424" stroke-width="34" stroke-linecap="round"/>
  <text x="280" y="458" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="44" fill="#FFF" letter-spacing="2">LUPAKAN API!</text>
</svg>`;

const tandaMitosPiranha = `<svg width="860" height="250" viewBox="0 0 860 250" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="840" height="230" rx="26" fill="#0D2638" stroke="#38BDF8" stroke-width="14"/>
  <text x="430" y="102" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="56" fill="#FFD23F" letter-spacing="2">MITOS PIRANHA</text>
  <text x="430" y="176" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="29" fill="#E0F2FE" letter-spacing="1.5">JARANG MENYERANG MANUSIA SEHAT</text>
</svg>`;

const tandaNyamuk4mm = `<svg width="820" height="250" viewBox="0 0 820 250" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="800" height="230" rx="26" fill="#18122E" stroke="#F59E0B" stroke-width="14"/>
  <text x="410" y="98" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="58" fill="#FFD23F" letter-spacing="2">BELALAI ± 4 MM!</text>
  <text x="410" y="176" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="38" fill="#FFF" letter-spacing="2">TEMBUS BAJU TIPIS</text>
</svg>`;

const tandaTeleportasi = `<svg width="880" height="250" viewBox="0 0 880 250" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="860" height="230" rx="26" fill="#0B2540" stroke="#00E5FF" stroke-width="14"/>
  <text x="440" y="98" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="40" fill="#9AF0FF" letter-spacing="3">BUKAN MESIN WAKTU...</text>
  <text x="440" y="180" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="56" fill="#FFD23F" letter-spacing="2">KAPSUL TELEPORTASI!</text>
</svg>`;

await renderSvg("hero_badan_kotor.png", 320, 340, heroBadanKotor);
await renderSvg("hero_badan_samping_kotor.png", 300, 340, heroBadanSampingKotor);
await renderSvg("hero_badan_belakang_kotor.png", 320, 340, heroBadanBelakangKotor);
for (const m of ["senyum", "kaget", "panik", "senang", "kedip"]) {
  await renderSvg(`hero_kepala_kotor_${m}.png`, 360, 320, kepalaHeroKotor(m));
}
await renderSvg("layar_hijau_pulang.png", 640, 320, layarHijauPulang, "#0B2E1A");
await renderSvg("prop_corong_daun.png", 200, 220, propCorongDaun);
await renderSvg("prop_sepatu_merah.png", 240, 170, propSepatuMerah);
await renderSvg("prop_jam_15.png", 200, 200, propJam15);
await renderSvg("tanda_bakteri.png", 820, 250, tandaBakteri, "#2A0B0E");
await renderSvg("tanda_semut_24jam.png", 820, 260, tandaSemut24, "#280E0A");
await renderSvg("tanda_no_api.png", 560, 560, tandaNoApi);
await renderSvg("tanda_mitos_piranha.png", 860, 250, tandaMitosPiranha, "#0D2638");
await renderSvg("tanda_nyamuk_4mm.png", 820, 250, tandaNyamuk4mm, "#18122E");
await renderSvg("tanda_teleportasi.png", 880, 250, tandaTeleportasi, "#0B2540");

await browser.close();
console.log("AMAZON_SPRITES_OK:", fs.readdirSync(OUT).length, "berkas ->", OUT);
