/* Clay props & vehicles — injected into [data-clay] slots by app.js */
window.CLAY = window.CLAY || {};

Object.assign(window.CLAY, {
  car(d = {}) {
    const P = {
      amber: ["#ffb61f", "#e08a00", "#ffe08a"],
      coral: ["#ff6f61", "#d0463b", "#ffb0a6"],
      sky: ["#5aa9f5", "#3479cf", "#b9ddff"],
      teal: ["#2fc9a7", "#15977c", "#9df2df"],
      cream: ["#fff3df", "#dcc09a", "#ffffff"],
    };
    const [body, shade, glass] = P[d.palette || "amber"] || P.amber;
    return `
<svg class="clay-svg car" viewBox="0 0 360 210">
  <ellipse cx="180" cy="190" rx="150" ry="15" fill="#6b3f27" opacity=".2"/>
  <g class="car-body">
    <path d="M40 118 C40 94 58 84 88 80 L120 44 C128 34 140 30 154 30 H222 C238 30 250 36 260 48 L292 80 C320 84 332 98 332 124 V142 C332 154 322 160 308 160 H52 C36 160 28 152 28 138 Z" fill="${body}"/>
    <path d="M36 134 C60 146 300 146 326 132 V144 C326 154 316 160 306 160 H54 C42 160 34 154 34 146 Z" fill="${shade}" opacity=".55"/>
    <path d="M56 106 C62 94 74 90 92 88 L122 54 C128 46 138 44 148 44 H216 C228 44 238 48 246 58 L274 90 C292 92 302 98 306 110" fill="none" stroke="#fff" stroke-opacity=".42" stroke-width="8" stroke-linecap="round"/>
    <path d="M128 88 L150 56 C154 50 160 48 166 48 H190 V88 Z" fill="${glass}"/>
    <path d="M204 48 H218 C226 48 234 52 240 60 L258 88 H204 Z" fill="${glass}"/>
    <path d="M198 88 V152" stroke="${shade}" stroke-width="6" stroke-linecap="round" opacity=".5"/>
    <rect x="190" y="112" width="18" height="8" rx="4" fill="${shade}" opacity=".65"/>
    <circle cx="50" cy="124" r="12" fill="#fff3c4"/>
    <circle cx="50" cy="124" r="6" fill="#ffb703"/>
    <circle cx="314" cy="124" r="10" fill="#ffd0c8"/>
    <circle cx="314" cy="124" r="5" fill="#ff6b5e"/>
    <rect x="34" y="146" width="50" height="12" rx="6" fill="#fff" opacity=".35"/>
    <rect x="280" y="146" width="44" height="12" rx="6" fill="#fff" opacity=".25"/>
  </g>
  <g class="wheel w-l">
    <circle cx="100" cy="158" r="38" fill="#3b3540"/>
    <circle cx="100" cy="158" r="22" fill="url(#g-cream)"/>
    <circle cx="100" cy="158" r="8" fill="#3b3540"/>
    <circle cx="100" cy="158" r="34" fill="none" stroke="#fff" stroke-opacity=".12" stroke-width="4"/>
  </g>
  <g class="wheel w-r">
    <circle cx="260" cy="158" r="38" fill="#3b3540"/>
    <circle cx="260" cy="158" r="22" fill="url(#g-cream)"/>
    <circle cx="260" cy="158" r="8" fill="#3b3540"/>
    <circle cx="260" cy="158" r="34" fill="none" stroke="#fff" stroke-opacity=".12" stroke-width="4"/>
  </g>
</svg>`;
  },

  truck() {
    return `
<svg class="clay-svg truck" viewBox="0 0 400 230">
  <ellipse cx="200" cy="210" rx="170" ry="14" fill="#6b3f27" opacity=".18"/>
  <g class="truck-body">
    <rect x="22" y="48" width="226" height="128" rx="26" fill="url(#g-teal)"/>
    <rect x="36" y="62" width="198" height="98" rx="18" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="6"/>
    <path d="M58 92 H210 M58 120 H180" stroke="#fff" stroke-opacity=".28" stroke-width="8" stroke-linecap="round"/>
    <path d="M250 176 V100 C250 86 260 78 274 78 H318 L360 122 V176 Z" fill="url(#g-coral)"/>
    <path d="M270 100 H304 L334 128 H270 Z" fill="#c9efff"/>
    <path d="M258 112 C262 104 268 100 276 98" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="7" stroke-linecap="round"/>
    <circle cx="352" cy="142" r="10" fill="#fff3c4"/><circle cx="352" cy="142" r="5" fill="#ffb703"/>
    <rect x="250" y="166" width="112" height="14" rx="7" fill="#3b3540" opacity=".35"/>
  </g>
  <g class="wheel w-l">
    <circle cx="96" cy="176" r="38" fill="#3b3540"/><circle cx="96" cy="176" r="21" fill="url(#g-cream)"/><circle cx="96" cy="176" r="8" fill="#3b3540"/>
  </g>
  <g class="wheel w-r">
    <circle cx="196" cy="176" r="38" fill="#3b3540"/><circle cx="196" cy="176" r="21" fill="url(#g-cream)"/><circle cx="196" cy="176" r="8" fill="#3b3540"/>
  </g>
  <g class="wheel w-f">
    <circle cx="316" cy="176" r="38" fill="#3b3540"/><circle cx="316" cy="176" r="21" fill="url(#g-cream)"/><circle cx="316" cy="176" r="8" fill="#3b3540"/>
  </g>
</svg>`;
  },

  cone() {
    return `
<svg class="clay-svg cone" viewBox="0 0 170 200">
  <ellipse cx="85" cy="184" rx="64" ry="12" fill="#6b3f27" opacity=".2"/>
  <rect x="14" y="152" width="142" height="32" rx="16" fill="url(#g-orange)"/>
  <path d="M85 18 C100 18 110 30 116 48 L142 144 C144 154 136 160 126 160 H44 C34 160 26 154 28 144 L54 48 C60 30 70 18 85 18Z" fill="url(#g-orange)"/>
  <path d="M47 104 H123 L133 136 H37 Z" fill="url(#g-cream)"/>
  <path d="M56 54 C64 40 74 32 86 32" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="8" stroke-linecap="round"/>
  <g class="ch-eyes">
    <ellipse cx="68" cy="76" rx="10" ry="12" fill="#fff"/>
    <ellipse cx="102" cy="76" rx="10" ry="12" fill="#fff"/>
    <g class="ch-pupil"><circle cx="70" cy="78" r="5.8" fill="#3b2a24"/><circle cx="104" cy="78" r="5.8" fill="#3b2a24"/></g>
  </g>
  <path class="ch-mouth" d="M76 92 C82 99 90 99 96 92" fill="none" stroke="#8a3a14" stroke-width="5" stroke-linecap="round"/>
</svg>`;
  },

  triangle() {
    return `
<svg class="clay-svg triangle" viewBox="0 0 240 210">
  <ellipse cx="120" cy="192" rx="96" ry="12" fill="#6b3f27" opacity=".18"/>
  <path d="M120 22 L220 178 C226 188 220 192 208 192 H32 C20 192 14 188 20 178 Z" fill="url(#g-red)" stroke="#c9322b" stroke-width="10" stroke-linejoin="round"/>
  <path d="M120 58 L188 168 H52 Z" fill="url(#g-cream)"/>
  <rect x="112" y="92" width="16" height="42" rx="8" fill="#3b2a24"/>
  <circle cx="120" cy="150" r="9" fill="#3b2a24"/>
</svg>`;
  },

  vest() {
    return `
<svg class="clay-svg vest" viewBox="0 0 220 230">
  <ellipse cx="110" cy="214" rx="78" ry="11" fill="#6b3f27" opacity=".16"/>
  <path d="M64 24 H156 L196 54 L170 92 L152 78 V200 C152 208 146 212 138 212 H82 C74 212 68 208 68 200 V78 L50 92 L24 54 Z" fill="url(#g-lime)"/>
  <path d="M82 26 H138 L128 64 H92 Z" fill="#3b2a24" opacity=".55"/>
  <path d="M110 64 V210" stroke="#3b2a24" stroke-width="7" stroke-opacity=".5"/>
  <rect x="70" y="122" width="80" height="16" fill="#fff" opacity=".92"/>
  <rect x="70" y="166" width="80" height="16" fill="#fff" opacity=".92"/>
  <rect x="70" y="122" width="80" height="5" fill="#cfd6dd" opacity=".8"/>
  <path d="M84 38 C92 48 100 54 110 58" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="7" stroke-linecap="round"/>
</svg>`;
  },

  phone() {
    return `
<svg class="clay-svg phone" viewBox="0 0 190 230">
  <ellipse cx="95" cy="216" rx="64" ry="10" fill="#6b3f27" opacity=".16"/>
  <g class="phone-body">
    <rect x="42" y="26" width="106" height="176" rx="28" fill="url(#g-blue)"/>
    <rect x="52" y="40" width="86" height="140" rx="20" fill="#e9f8ff"/>
    <circle cx="122" cy="52" r="8" fill="url(#g-amber)"/>
    <path d="M66 62 C78 66 90 66 102 62" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8"/>
    <g class="phone-msg">
      <rect x="64" y="82" width="62" height="42" rx="14" fill="url(#g-teal)"/>
      <circle cx="80" cy="103" r="6" fill="#fff"/><circle cx="96" cy="103" r="6" fill="#fff"/><circle cx="112" cy="103" r="6" fill="#fff"/>
    </g>
    <path d="M66 148 H116" stroke="#9fc4d8" stroke-width="7" stroke-linecap="round"/>
    <rect x="74" y="194" width="42" height="7" rx="3.5" fill="#fff" opacity=".5"/>
  </g>
  <g class="phone-wave" fill="none" stroke="#ff8a3d" stroke-width="8" stroke-linecap="round">
    <path d="M160 58 C174 72 174 96 160 110"/>
    <path d="M174 42 C196 66 196 102 174 126"/>
  </g>
</svg>`;
  },

  sign80() {
    return `
<svg class="clay-svg sign80" viewBox="0 0 220 220">
  <ellipse cx="110" cy="204" rx="82" ry="11" fill="#6b3f27" opacity=".16"/>
  <circle cx="110" cy="104" r="92" fill="url(#g-red)"/>
  <circle cx="110" cy="104" r="68" fill="url(#g-cream)"/>
  <path d="M48 70 C62 42 92 28 124 30" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="10" stroke-linecap="round"/>
  <text x="110" y="128" text-anchor="middle" font-family="Fredoka, Segoe UI, sans-serif" font-weight="700" font-size="70" fill="#3b2a24">80</text>
</svg>`;
  },

  signP() {
    return `
<svg class="clay-svg signP" viewBox="0 0 220 220">
  <ellipse cx="110" cy="204" rx="80" ry="11" fill="#6b3f27" opacity=".16"/>
  <circle cx="110" cy="104" r="90" fill="url(#g-blue)"/>
  <circle cx="110" cy="104" r="66" fill="url(#g-cream)"/>
  <text x="110" y="132" text-anchor="middle" font-family="Fredoka, Segoe UI, sans-serif" font-weight="700" font-size="84" fill="#2f6fd0">P</text>
  <path class="sign-slash" d="M48 48 L172 160" stroke="#e23d37" stroke-width="18" stroke-linecap="round"/>
  <path d="M48 62 C62 38 90 26 120 26" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="9" stroke-linecap="round"/>
</svg>`;
  },

  restHouse() {
    return `
<svg class="clay-svg rest-house" viewBox="0 0 470 310">
  <ellipse cx="235" cy="286" rx="200" ry="16" fill="#6b3f27" opacity=".16"/>
  <rect x="40" y="276" width="390" height="16" rx="8" fill="#e7c9a4"/>
  <rect x="86" y="128" width="220" height="146" rx="22" fill="url(#g-cream)"/>
  <path d="M62 136 C86 100 120 74 156 62 H240 C276 74 310 100 334 136 Z" fill="url(#g-coral)"/>
  <path d="M94 120 C116 96 142 80 168 72" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="9" stroke-linecap="round"/>
  <rect x="130" y="168" width="128" height="42" rx="14" fill="url(#g-teal)"/>
  <text x="194" y="197" text-anchor="middle" font-family="Fredoka, Segoe UI, sans-serif" font-weight="700" font-size="21" fill="#fff">REST AREA</text>
  <rect x="152" y="224" width="84" height="50" rx="14" fill="url(#g-amber)"/>
  <rect x="194" y="224" width="6" height="50" fill="#c97a00" opacity=".5"/>
  <circle cx="194" cy="249" r="6" fill="#fff8ec"/>
  <rect x="326" y="190" width="82" height="84" rx="18" fill="url(#g-sky)"/>
  <path d="M342 202 H392 V224 H342 Z" fill="#e9f8ff"/>
  <rect x="336" y="178" width="62" height="20" rx="10" fill="url(#g-amber)"/>
  <path d="M404 226 C420 226 426 238 424 250 C420 252 414 248 410 240" fill="none" stroke="#3b6fae" stroke-width="9" stroke-linecap="round"/>
  <g class="rest-tree">
    <rect x="432" y="186" width="16" height="86" rx="8" fill="#9a6a43"/>
    <circle cx="440" cy="166" r="40" fill="url(#g-green)"/>
    <circle cx="418" cy="184" r="26" fill="url(#g-green)"/>
    <circle cx="460" cy="190" r="24" fill="url(#g-green)"/>
    <path d="M424 146 C432 136 444 132 454 134" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="7" stroke-linecap="round"/>
  </g>
  <g class="rest-badge">
    <circle cx="70" cy="72" r="46" fill="url(#g-amber)"/>
    <circle cx="70" cy="72" r="34" fill="url(#g-cream)"/>
    <text x="70" y="90" text-anchor="middle" font-family="Fredoka, Segoe UI, sans-serif" font-weight="700" font-size="46" fill="#2f6fd0">P</text>
  </g>
</svg>`;
  },

  trashBin() {
    return `
<svg class="clay-svg trash-bin" viewBox="0 0 230 260">
  <ellipse cx="106" cy="240" rx="82" ry="12" fill="#6b3f27" opacity=".18"/>
  <g class="bin-body">
    <path d="M52 86 H164 L152 224 C151 234 142 240 132 240 H84 C74 240 65 234 64 224 Z" fill="url(#g-teal)"/>
    <path d="M68 100 L76 222" stroke="#fff" stroke-opacity=".35" stroke-width="9" stroke-linecap="round"/>
    <path d="M94 112 V220 M122 112 V220 M148 112 V214" stroke="#127a66" stroke-opacity=".35" stroke-width="7" stroke-linecap="round"/>
    <rect x="36" y="58" width="144" height="34" rx="17" fill="url(#g-teal)"/>
    <rect x="88" y="42" width="40" height="22" rx="11" fill="#127a66"/>
    <path d="M50 68 C74 62 140 62 166 68" stroke="#fff" stroke-opacity=".35" stroke-width="6" stroke-linecap="round" fill="none"/>
  </g>
  <g class="paper-ball">
    <path d="M182 24 C198 18 214 30 216 46 C222 60 210 74 194 78 C178 84 162 72 160 56 C156 42 166 30 182 24Z" fill="url(#g-cream)"/>
    <path d="M174 40 C184 34 196 38 198 48 M172 58 C182 64 194 62 200 54 M186 28 L190 40 L180 48" fill="none" stroke="#b89b78" stroke-width="4" stroke-linecap="round"/>
  </g>
</svg>`;
  },

  barrier() {
    return `
<svg class="clay-svg barrier" viewBox="0 0 280 170">
  <ellipse cx="140" cy="156" rx="126" ry="11" fill="#6b3f27" opacity=".18"/>
  <rect x="24" y="102" width="18" height="52" rx="9" fill="#8a6a52" transform="rotate(-10 33 128)"/>
  <rect x="238" y="102" width="18" height="52" rx="9" fill="#8a6a52" transform="rotate(10 247 128)"/>
  <rect x="20" y="44" width="240" height="62" rx="24" fill="url(#g-coral)"/>
  <path d="M72 46 L42 102 H84 L114 46 Z" fill="#fff7ea"/>
  <path d="M152 46 L122 102 H164 L194 46 Z" fill="#fff7ea"/>
  <path d="M226 46 L204 88 L232 96 L250 50 Z" fill="#fff7ea"/>
  <path d="M40 56 C76 48 160 48 232 56" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="7" stroke-linecap="round"/>
</svg>`;
  },

  hazardBtn() {
    return `
<svg class="clay-svg" viewBox="0 0 140 124">
  <ellipse cx="70" cy="114" rx="52" ry="8" fill="#6b3f27" opacity=".16"/>
  <rect x="16" y="10" width="108" height="96" rx="28" fill="url(#g-red)"/>
  <rect x="24" y="16" width="92" height="26" rx="13" fill="#fff" opacity=".22"/>
  <path d="M70 34 L100 82 H40 Z" fill="url(#g-amber)" stroke="#fff3c4" stroke-width="5" stroke-linejoin="round"/>
  <rect x="65" y="50" width="10" height="16" rx="5" fill="#7a3400"/>
  <circle cx="70" cy="74" r="5.2" fill="#7a3400"/>
</svg>`;
  },

  bottle() {
    return `
<svg class="clay-svg bottle" viewBox="0 0 140 220">
  <ellipse cx="70" cy="206" rx="58" ry="10" fill="#6b3f27" opacity=".16"/>
  <g class="bottle-body">
    <rect x="54" y="8" width="32" height="18" rx="7" fill="url(#g-amber)"/>
    <path d="M56 26 H84 V50 C84 62 112 74 112 100 V182 C112 196 100 204 86 204 H54 C40 204 28 196 28 182 V100 C28 74 56 62 56 50 Z" fill="url(#g-green)"/>
    <path d="M44 92 C46 82 54 76 62 72" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="9" stroke-linecap="round"/>
    <rect x="32" y="118" width="76" height="58" rx="14" fill="url(#g-cream)"/>
    <rect x="46" y="132" width="48" height="8" rx="4" fill="#d0463b" opacity=".75"/>
    <rect x="52" y="148" width="36" height="7" rx="3.5" fill="#b89b78" opacity=".7"/>
  </g>
</svg>`;
  },

  arrowBack() {
    return `
<svg class="clay-svg arrow-icon" viewBox="0 0 230 220">
  <ellipse cx="120" cy="200" rx="88" ry="11" fill="#6b3f27" opacity=".14"/>
  <g transform="translate(0 10)">
    <path d="M184 42 C184 108 150 142 96 142 H78" fill="none" stroke="#2a5cae" stroke-width="40" stroke-linecap="round"/>
    <path d="M102 84 L44 142 L102 198" fill="none" stroke="#2a5cae" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <path d="M184 36 C184 102 150 136 96 136 H78" fill="none" stroke="url(#g-blue)" stroke-width="38" stroke-linecap="round"/>
  <path d="M102 78 L46 136 L102 192" fill="none" stroke="url(#g-blue)" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M172 52 C166 96 140 118 104 120" fill="none" stroke="#fff" stroke-opacity=".38" stroke-width="8" stroke-linecap="round"/>
</svg>`;
  },

  arrowUturn() {
    return `
<svg class="clay-svg arrow-icon" viewBox="0 0 230 220">
  <ellipse cx="116" cy="202" rx="88" ry="11" fill="#6b3f27" opacity=".14"/>
  <g transform="translate(0 10)">
    <path d="M182 186 V118 C182 74 154 48 120 46 C86 44 62 68 62 108 V128" fill="none" stroke="#c97f00" stroke-width="40" stroke-linecap="round"/>
    <path d="M22 98 L62 142 L102 98" fill="none" stroke="#c97f00" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <path d="M182 180 V118 C182 74 154 48 120 46 C86 44 62 68 62 108 V128" fill="none" stroke="url(#g-amber)" stroke-width="38" stroke-linecap="round"/>
  <path d="M22 92 L62 136 L102 92" fill="none" stroke="url(#g-amber)" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M170 178 V120 C170 86 150 64 122 60" fill="none" stroke="#fff" stroke-opacity=".38" stroke-width="8" stroke-linecap="round"/>
</svg>`;
  },

  arrowWaves() {
    return `
<svg class="clay-svg arrow-icon" viewBox="0 0 230 220">
  <ellipse cx="116" cy="200" rx="90" ry="11" fill="#6b3f27" opacity=".14"/>
  <g transform="translate(0 9)">
    <path d="M196 76 H76 M110 36 L64 76 L110 116" fill="none" stroke="#c94034" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M34 146 H154 M120 106 L166 146 L120 186" fill="none" stroke="#2a5cae" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <path d="M196 70 H76 M110 30 L64 70 L110 110" fill="none" stroke="url(#g-coral)" stroke-width="36" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34 140 H154 M120 100 L166 140 L120 180" fill="none" stroke="url(#g-blue)" stroke-width="36" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M182 60 H100 M164 124 H148" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="7" stroke-linecap="round"/>
</svg>`;
  },
});
