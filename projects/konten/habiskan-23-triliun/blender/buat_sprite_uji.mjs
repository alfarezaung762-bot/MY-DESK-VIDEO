// Membuat sprite 2D bold-outline (gaya hybrid 2D-in-3D ala Segment Zero / Garis Pustaka)
// + tekstur spanduk & uang untuk uji animasi Blender 3.5 detik (100% karakter orisinal).
import { createRequire } from "node:module";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const P = path.dirname(fileURLToPath(import.meta.url));
const PROJ = path.resolve(P, "..");
const ROOT = path.resolve(PROJ, "../../..");
const OUT = path.join(PROJ, "blender/sprites_uji");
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
    html,body{width:${w}px;height:${h}px;background:${bg};overflow:hidden;display:flex;align-items:center;justify-content:center}
  </style></head><body>${svg}</body></html>`);
  await page.screenshot({ path: path.join(OUT, name), type: "png", omitBackground: bg === "transparent" });
  await page.close();
}

function heroSvg({ blink = false, wave = false, holdMoney = true }) {
  const eyes = blink
    ? `<path d="M214 190 Q230 199 246 190" stroke="#221914" stroke-width="10" stroke-linecap="round" fill="none"/>
       <path d="M286 190 Q302 199 318 190" stroke="#221914" stroke-width="10" stroke-linecap="round" fill="none"/>`
    : `<ellipse cx="230" cy="188" rx="13" ry="18" fill="#221914"/>
       <ellipse cx="235" cy="181" rx="4.5" ry="5.5" fill="#FFF"/>
       <ellipse cx="302" cy="188" rx="13" ry="18" fill="#221914"/>
       <ellipse cx="307" cy="181" rx="4.5" ry="5.5" fill="#FFF"/>`;

  const armR = wave
    ? `<path d="M168 380 Q106 362 100 280" stroke="#221914" stroke-width="20" stroke-linecap="round" fill="none"/>
       <circle cx="100" cy="276" r="21" fill="#F2C8A0" stroke="#221914" stroke-width="10"/>`
    : `<path d="M176 376 Q126 426 138 504" stroke="#221914" stroke-width="20" stroke-linecap="round" fill="none"/>
       <circle cx="138" cy="508" r="20" fill="#F2C8A0" stroke="#221914" stroke-width="10"/>`;

  const money = holdMoney
    ? (wave
      ? `<g transform="translate(22 230) rotate(-16)">
           <rect x="0" y="0" width="98" height="52" rx="8" fill="#2FA36B" stroke="#183A29" stroke-width="7"/>
           <rect x="9" y="8" width="80" height="36" rx="5" fill="#46BE83" opacity="0.55"/>
           <circle cx="49" cy="26" r="11" fill="#E9FFF3" opacity="0.88"/>
           <text x="49" y="32" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="18" fill="#134E32">20K</text>
         </g>`
      : `<g transform="translate(62 470) rotate(-14)">
           <rect x="0" y="0" width="92" height="48" rx="7" fill="#2FA36B" stroke="#183A29" stroke-width="7"/>
           <rect x="8" y="7" width="76" height="34" rx="4" fill="#46BE83" opacity="0.55"/>
           <circle cx="46" cy="24" r="10" fill="#E9FFF3" opacity="0.88"/>
           <text x="46" y="30" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="17" fill="#134E32">20K</text>
         </g>`)
    : "";

  return `<svg width="512" height="960" viewBox="0 0 512 960" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <radialGradient id="hskin" cx="42%" cy="32%" r="65%">
        <stop offset="0%" stop-color="#FFE0BE"/>
        <stop offset="72%" stop-color="#F2BF91"/>
        <stop offset="100%" stop-color="#D99B6B"/>
      </radialGradient>
      <linearGradient id="hshirt" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#35C6D2"/>
        <stop offset="100%" stop-color="#198E99"/>
      </linearGradient>
    </defs>
    <!-- Kaki dewasa (gaya stick-limb rapi + sepatu merah) -->
    <path d="M222 574 L198 730 L176 882" stroke="#221914" stroke-width="24" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
    <path d="M292 574 L308 730 L306 886" stroke="#221914" stroke-width="24" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
    <!-- Sepatu merah bersol putih -->
    <path d="M130 890 Q156 862 204 876 L208 906 L130 906 Z" fill="#DE3A2E" stroke="#221914" stroke-width="10" stroke-linejoin="round"/>
    <rect x="126" y="900" width="86" height="16" rx="8" fill="#F8F5EE" stroke="#221914" stroke-width="8"/>
    <path d="M272 890 Q300 864 346 878 L348 906 L272 906 Z" fill="#DE3A2E" stroke="#221914" stroke-width="10" stroke-linejoin="round"/>
    <rect x="268" y="900" width="84" height="16" rx="8" fill="#F8F5EE" stroke="#221914" stroke-width="8"/>

    <!-- Celana pendek abu gelap -->
    <rect x="184" y="510" width="144" height="72" rx="22" fill="#2E3642" stroke="#221914" stroke-width="12"/>

    <!-- Lengan kanan (selalu di belakang badan kaus agar bahu rapi) -->
    ${armR}
    <!-- Lengan kiri -->
    <path d="M336 376 Q388 430 370 508" stroke="#221914" stroke-width="20" stroke-linecap="round" fill="none"/>
    <circle cx="368" cy="512" r="20" fill="#F2C8A0" stroke="#221914" stroke-width="10"/>

    <!-- Badan kaus teal + bahu membulat + saku kecil -->
    <path d="M168 374 Q172 320 256 316 Q340 320 344 374 L348 512 Q348 532 326 532 L186 532 Q164 532 164 512 Z" fill="url(#hshirt)" stroke="#221914" stroke-width="13" stroke-linejoin="round"/>
    <path d="M196 324 Q256 366 316 324" fill="none" stroke="#136F78" stroke-width="8" opacity="0.55"/>
    <path d="M284 410 L318 410 L318 442 Q301 450 284 442 Z" fill="#1C9EA9" stroke="#221914" stroke-width="6"/>

    <!-- Leher pendek -->
    <rect x="234" y="286" width="44" height="42" rx="14" fill="#E8B486" stroke="#221914" stroke-width="11"/>

    <!-- Kepala laki muda tegas (192x226 px, rahang lebih tegas) -->
    <ellipse cx="152" cy="196" rx="22" ry="28" fill="#EBB98B" stroke="#221914" stroke-width="11"/>
    <ellipse cx="360" cy="196" rx="22" ry="28" fill="#EBB98B" stroke="#221914" stroke-width="11"/>
    <rect x="160" y="68" width="192" height="226" rx="76" fill="url(#hskin)" stroke="#221914" stroke-width="13"/>

    <!-- Rambut laki muda: undercut pendek berjambul tegas + jambang tipis -->
    <path d="M160 184 L154 130 Q154 74 214 54 L206 72 Q248 32 306 48 L292 68 Q348 58 358 118 L352 184 L340 176 L338 140 Q320 116 292 118 L302 134 Q266 108 228 122 L238 136 Q204 114 176 142 L172 176 Z" fill="#1E1916" stroke="#1E1916" stroke-width="11" stroke-linejoin="round"/>
    <path d="M222 70 Q258 56 294 66" stroke="#47413D" stroke-width="8" stroke-linecap="round" fill="none" opacity="0.65"/>

    <!-- Alis tegas laki muda, mata, senyum santai percaya diri -->
    <path d="M206 154 L250 150" stroke="#221914" stroke-width="11" stroke-linecap="round" fill="none"/>
    <path d="M282 150 L326 154" stroke="#221914" stroke-width="11" stroke-linecap="round" fill="none"/>
    ${eyes}
    <path d="M232 238 Q268 262 300 236" stroke="#221914" stroke-width="10" stroke-linecap="round" fill="none"/>
    ${money}
  </svg>`;
}

function kakekSvg({ blink = false, nod = false }) {
  const dy = nod ? 6 : 0;
  const eyes = blink
    ? `<path d="M210 ${240 + dy} Q228 ${248 + dy} 246 ${240 + dy}" stroke="#221914" stroke-width="9" stroke-linecap="round" fill="none"/>
       <path d="M284 ${240 + dy} Q302 ${248 + dy} 320 ${240 + dy}" stroke="#221914" stroke-width="9" stroke-linecap="round" fill="none"/>`
    : `<path d="M212 ${244 + dy} Q228 ${224 + dy} 244 ${244 + dy}" stroke="#221914" stroke-width="10" stroke-linecap="round" fill="none"/>
       <path d="M286 ${244 + dy} Q302 ${224 + dy} 318 ${244 + dy}" stroke="#221914" stroke-width="10" stroke-linecap="round" fill="none"/>`;

  return `<svg width="512" height="720" viewBox="0 0 512 720" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <radialGradient id="kskin" cx="42%" cy="32%" r="65%">
        <stop offset="0%" stop-color="#F6CDA0"/>
        <stop offset="72%" stop-color="#DFAC7E"/>
        <stop offset="100%" stop-color="#C08556"/>
      </radialGradient>
      <linearGradient id="kbatik" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#9E6234"/>
        <stop offset="100%" stop-color="#6E3F1E"/>
      </linearGradient>
    </defs>

    <!-- Lengan kiri & kanan kakek (santai di meja gerobak) -->
    <path d="M174 426 Q116 462 126 520" stroke="#221914" stroke-width="20" stroke-linecap="round" fill="none"/>
    <circle cx="126" cy="524" r="20" fill="#DFAC7E" stroke="#221914" stroke-width="10"/>
    <path d="M338 426 Q396 462 396 518" stroke="#221914" stroke-width="20" stroke-linecap="round" fill="none"/>
    <circle cx="396" cy="522" r="20" fill="#DFAC7E" stroke="#221914" stroke-width="10"/>

    <!-- Baju kemeja batik hangat bahu membulat -->
    <path d="M162 428 Q168 370 256 366 Q344 370 350 428 L358 574 Q358 594 334 594 L178 594 Q154 594 154 574 Z" fill="url(#kbatik)" stroke="#221914" stroke-width="13" stroke-linejoin="round"/>
    <!-- Motif batik geometris halus -->
    <g fill="#E5B976" opacity="0.45">
      <path d="M210 440 L226 456 L210 472 L194 456 Z"/>
      <path d="M300 440 L316 456 L300 472 L284 456 Z"/>
      <path d="M256 490 L272 506 L256 522 L240 506 Z"/>
      <path d="M210 538 L226 554 L210 570 L194 554 Z"/>
      <path d="M300 538 L316 554 L300 570 L284 554 Z"/>
    </g>
    <!-- Kerah & kancing kemeja -->
    <path d="M214 382 L256 424 L298 382" fill="#8C532A" stroke="#221914" stroke-width="9" stroke-linejoin="round"/>
    <line x1="256" y1="424" x2="256" y2="590" stroke="#221914" stroke-width="7"/>
    <circle cx="256" cy="456" r="5" fill="#F2E4CC"/>
    <circle cx="256" cy="498" r="5" fill="#F2E4CC"/>
    <circle cx="256" cy="540" r="5" fill="#F2E4CC"/>

    <!-- Leher -->
    <rect x="234" y="336" width="44" height="44" rx="14" fill="#D59D6F" stroke="#221914" stroke-width="11"/>

    <!-- Telinga + rambut uban samping -->
    <ellipse cx="152" cy="${246 + dy}" rx="22" ry="27" fill="#D9A375" stroke="#221914" stroke-width="11"/>
    <ellipse cx="360" cy="${246 + dy}" rx="22" ry="27" fill="#D9A375" stroke="#221914" stroke-width="11"/>
    <rect x="158" y="${120 + dy}" width="196" height="232" rx="94" fill="url(#kskin)" stroke="#221914" stroke-width="13"/>
    <path d="M162 ${224 + dy} Q156 ${186 + dy} 178 ${186 + dy} Q182 ${224 + dy} 162 ${224 + dy} Z" fill="#EFECE6" stroke="#221914" stroke-width="7"/>
    <path d="M350 ${224 + dy} Q356 ${186 + dy} 334 ${186 + dy} Q330 ${224 + dy} 350 ${224 + dy} Z" fill="#EFECE6" stroke="#221914" stroke-width="7"/>

    <!-- Peci hitam khas Indonesia -->
    <path d="M168 ${186 + dy} L176 ${108 + dy} Q256 ${94 + dy} 336 ${108 + dy} L344 ${186 + dy} Q256 ${168 + dy} 168 ${186 + dy} Z" fill="#1F1E24" stroke="#221914" stroke-width="12" stroke-linejoin="round"/>
    <path d="M188 ${124 + dy} Q256 ${114 + dy} 324 ${124 + dy}" stroke="#44424E" stroke-width="7" stroke-linecap="round" fill="none" opacity="0.65"/>

    <!-- Keriput senyum halus, alis putih, mata ramah, kumis putih -->
    <path d="M204 ${204 + dy} Q228 ${192 + dy} 248 ${206 + dy}" stroke="#F5F3EE" stroke-width="12" stroke-linecap="round" fill="none"/>
    <path d="M204 ${204 + dy} Q228 ${192 + dy} 248 ${206 + dy}" stroke="#221914" stroke-width="3" stroke-linecap="round" fill="none" opacity="0.5"/>
    <path d="M282 ${206 + dy} Q302 ${192 + dy} 326 ${204 + dy}" stroke="#F5F3EE" stroke-width="12" stroke-linecap="round" fill="none"/>
    <path d="M282 ${206 + dy} Q302 ${192 + dy} 326 ${204 + dy}" stroke="#221914" stroke-width="3" stroke-linecap="round" fill="none" opacity="0.5"/>
    ${eyes}
    <ellipse cx="196" cy="${274 + dy}" rx="18" ry="10" fill="#E37E66" opacity="0.38"/>
    <ellipse cx="322" cy="${274 + dy}" rx="18" ry="10" fill="#E37E66" opacity="0.38"/>
    <!-- Kumis putih -->
    <path d="M214 ${284 + dy} Q242 ${266 + dy} 265 ${282 + dy} Q288 ${266 + dy} 316 ${284 + dy} Q294 ${298 + dy} 265 ${290 + dy} Q236 ${298 + dy} 214 ${284 + dy} Z" fill="#F6F4EF" stroke="#221914" stroke-width="8" stroke-linejoin="round"/>
    <path d="M242 ${304 + dy} Q265 ${320 + dy} 288 ${304 + dy}" stroke="#221914" stroke-width="9" stroke-linecap="round" fill="none"/>
  </svg>`;
}

const spandukSvg = `<svg width="1024" height="220" viewBox="0 0 1024 220" xmlns="http://www.w3.org/2000/svg">
  <rect x="6" y="6" width="1012" height="208" rx="10" fill="#F4E3C1" stroke="#5A3316" stroke-width="12"/>
  <rect x="24" y="24" width="976" height="172" rx="6" fill="none" stroke="#C53827" stroke-width="8"/>
  <text x="512" y="120" text-anchor="middle" font-family="Arial Black, Impact, sans-serif" font-size="92" letter-spacing="4" fill="#BA2B1E">ANGKRINGAN</text>
  <text x="512" y="172" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="36" letter-spacing="8" fill="#4A2A14">KOPI • NASI KUCING • GORENGAN</text>
</svg>`;

function jamSvg(colon = true) {
  return `<svg width="512" height="200" viewBox="0 0 512 200" xmlns="http://www.w3.org/2000/svg">
    <rect x="8" y="8" width="496" height="184" rx="26" fill="#121720" stroke="#3D495C" stroke-width="12"/>
    <text x="256" y="138" text-anchor="middle" font-family="Consolas, Courier New, monospace" font-weight="900" font-size="118" fill="#FF6B52">${colon ? "23:40" : "23 40"}</text>
  </svg>`;
}

await renderSvg("hero_wave.png", 512, 960, heroSvg({ blink: false, wave: true, holdMoney: true }));
await renderSvg("hero_blink.png", 512, 960, heroSvg({ blink: true, wave: true, holdMoney: true }));
await renderSvg("hero_idle.png", 512, 960, heroSvg({ blink: false, wave: false, holdMoney: true }));
await renderSvg("kakek_smile.png", 512, 720, kakekSvg({ blink: false, nod: false }));
await renderSvg("kakek_blink.png", 512, 720, kakekSvg({ blink: true, nod: false }));
await renderSvg("kakek_nod.png", 512, 720, kakekSvg({ blink: false, nod: true }));
await renderSvg("spanduk.png", 1024, 220, spandukSvg, "#F4E3C1");
await renderSvg("jam_on.png", 512, 200, jamSvg(true), "#121720");
await renderSvg("jam_off.png", 512, 200, jamSvg(false), "#121720");

await browser.close();
console.log("SPRITES_OK ->", OUT, fs.readdirSync(OUT));
