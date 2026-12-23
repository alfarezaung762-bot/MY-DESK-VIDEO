/* Clay characters & mascots — injected into [data-clay] slots by app.js */
window.CLAY = window.CLAY || {};

Object.assign(window.CLAY, {
  driver() {
    return `
<svg class="clay-svg char" viewBox="0 0 220 260">
  <ellipse cx="110" cy="244" rx="68" ry="12" fill="#7a4a2e" opacity=".18"/>
  <g class="ch-legs">
    <rect x="72" y="194" width="32" height="50" rx="16" fill="#3f63b8"/>
    <rect x="116" y="194" width="32" height="50" rx="16" fill="#3f63b8"/>
    <ellipse cx="86" cy="242" rx="24" ry="12" fill="#4a2f27"/>
    <ellipse cx="136" cy="242" rx="24" ry="12" fill="#4a2f27"/>
  </g>
  <g class="ch-body">
    <path d="M52 198 C52 152 76 128 110 128 C144 128 168 152 168 198 C168 208 156 214 110 214 C64 214 52 208 52 198Z" fill="url(#g-amber)"/>
    <path d="M82 146 C94 162 126 162 138 146" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="7" stroke-linecap="round"/>
    <path d="M72 206 C90 214 130 214 148 206" fill="none" stroke="#c97a00" stroke-opacity=".35" stroke-width="6" stroke-linecap="round"/>
  </g>
  <g class="ch-arm-l">
    <rect x="28" y="146" width="30" height="66" rx="15" fill="url(#g-amber)" transform="rotate(14 43 160)"/>
    <circle cx="38" cy="212" r="15" fill="url(#g-skin)"/>
  </g>
  <g class="ch-arm-r">
    <rect x="158" y="144" width="30" height="68" rx="15" fill="url(#g-amber)" transform="rotate(-20 173 158)"/>
    <circle cx="188" cy="206" r="15" fill="url(#g-skin)"/>
  </g>
  <g class="ch-head">
    <circle cx="110" cy="86" r="58" fill="url(#g-skin)"/>
    <circle cx="53" cy="94" r="11" fill="#eda268"/>
    <circle cx="167" cy="94" r="11" fill="#eda268"/>
    <path d="M53 82 C50 38 82 20 110 20 C142 20 170 40 167 82 C150 64 132 58 110 58 C88 58 70 64 53 82Z" fill="url(#g-hair)"/>
    <path d="M84 30 C98 20 126 20 140 32" fill="none" stroke="#fff" stroke-opacity=".2" stroke-width="7" stroke-linecap="round"/>
    <g class="ch-eyes">
      <ellipse cx="88" cy="88" rx="11.5" ry="13.5" fill="#fff"/>
      <ellipse cx="132" cy="88" rx="11.5" ry="13.5" fill="#fff"/>
      <g class="ch-pupil">
        <circle cx="90" cy="90" r="6.8" fill="#3b2a24"/>
        <circle cx="134" cy="90" r="6.8" fill="#3b2a24"/>
        <circle cx="87.6" cy="87" r="2.4" fill="#fff"/>
        <circle cx="131.6" cy="87" r="2.4" fill="#fff"/>
      </g>
    </g>
    <path d="M76 68 C84 62 94 62 101 66" fill="none" stroke="#4a2f27" stroke-width="5.5" stroke-linecap="round"/>
    <path d="M119 66 C126 62 136 62 144 68" fill="none" stroke="#4a2f27" stroke-width="5.5" stroke-linecap="round"/>
    <ellipse cx="72" cy="108" rx="10" ry="6" fill="#ff8f7a" opacity=".55"/>
    <ellipse cx="148" cy="108" rx="10" ry="6" fill="#ff8f7a" opacity=".55"/>
    <path class="ch-mouth" d="M93 110 C101 123 119 123 127 110" fill="none" stroke="#5b2f24" stroke-width="6.5" stroke-linecap="round"/>
  </g>
</svg>`;
  },

  officer() {
    return `
<svg class="clay-svg char" viewBox="0 0 220 260">
  <ellipse cx="110" cy="246" rx="68" ry="12" fill="#7a4a2e" opacity=".18"/>
  <g class="ch-legs">
    <rect x="74" y="196" width="32" height="50" rx="16" fill="#2f4f8f"/>
    <rect x="116" y="196" width="32" height="50" rx="16" fill="#2f4f8f"/>
    <ellipse cx="88" cy="244" rx="24" ry="12" fill="#3b2a24"/>
    <ellipse cx="136" cy="244" rx="24" ry="12" fill="#3b2a24"/>
  </g>
  <g class="ch-body">
    <path d="M52 200 C52 154 76 130 110 130 C144 130 168 154 168 200 C168 210 156 216 110 216 C64 216 52 210 52 200Z" fill="url(#g-blue)"/>
    <path d="M76 142 C74 168 76 196 82 214 L138 214 C144 196 146 168 144 142 C132 134 120 132 110 132 C100 132 88 134 76 142Z" fill="url(#g-lime)"/>
    <path d="M98 134 L110 156 L122 134" fill="none" stroke="#2f4f8f" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
    <rect x="78" y="176" width="64" height="8" rx="4" fill="#fff" opacity=".85"/>
    <rect x="80" y="196" width="60" height="8" rx="4" fill="#fff" opacity=".7"/>
  </g>
  <g class="ch-arm-l">
    <rect x="28" y="148" width="30" height="64" rx="15" fill="url(#g-blue)" transform="rotate(12 43 160)"/>
    <circle cx="38" cy="210" r="15" fill="url(#g-skin)"/>
  </g>
  <g class="ch-arm-r">
    <rect x="158" y="138" width="30" height="70" rx="15" fill="url(#g-blue)" transform="rotate(-132 174 150)"/>
    <circle cx="174" cy="86" r="16" fill="url(#g-skin)"/>
  </g>
  <g class="ch-head">
    <circle cx="110" cy="88" r="56" fill="url(#g-skin)"/>
    <circle cx="55" cy="96" r="10" fill="#eda268"/>
    <circle cx="165" cy="96" r="10" fill="#eda268"/>
    <g class="ch-eyes">
      <ellipse cx="89" cy="92" rx="11" ry="13" fill="#fff"/>
      <ellipse cx="131" cy="92" rx="11" ry="13" fill="#fff"/>
      <g class="ch-pupil">
        <circle cx="91" cy="94" r="6.5" fill="#3b2a24"/>
        <circle cx="133" cy="94" r="6.5" fill="#3b2a24"/>
        <circle cx="88.6" cy="91" r="2.3" fill="#fff"/>
        <circle cx="130.6" cy="91" r="2.3" fill="#fff"/>
      </g>
    </g>
    <path d="M78 73 C85 68 95 68 102 72" fill="none" stroke="#4a2f27" stroke-width="5" stroke-linecap="round"/>
    <path d="M118 72 C125 68 135 68 142 73" fill="none" stroke="#4a2f27" stroke-width="5" stroke-linecap="round"/>
    <ellipse cx="73" cy="112" rx="10" ry="6" fill="#ff8f7a" opacity=".5"/>
    <ellipse cx="147" cy="112" rx="10" ry="6" fill="#ff8f7a" opacity=".5"/>
    <path class="ch-mouth" d="M95 114 C102 124 118 124 125 114" fill="none" stroke="#5b2f24" stroke-width="6" stroke-linecap="round"/>
    <path d="M56 60 C58 36 82 26 110 26 C138 26 162 36 164 60 Z" fill="url(#g-blue)"/>
    <path d="M48 60 C70 52 150 52 172 60 C174 68 168 72 160 70 C136 64 84 64 60 70 C52 72 46 68 48 60Z" fill="#24417a"/>
    <circle cx="110" cy="42" r="11" fill="url(#g-amber)"/>
    <path d="M104 42 L108 46 L117 37" fill="none" stroke="#7a4a00" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
</svg>`;
  },

  passenger() {
    return `
<svg class="clay-svg char" viewBox="0 0 220 260">
  <ellipse cx="110" cy="246" rx="66" ry="12" fill="#7a4a2e" opacity=".18"/>
  <g class="ch-legs">
    <rect x="76" y="196" width="30" height="48" rx="15" fill="#6b5bd2"/>
    <rect x="114" y="196" width="30" height="48" rx="15" fill="#6b5bd2"/>
    <ellipse cx="88" cy="242" rx="22" ry="11" fill="#4a2f27"/>
    <ellipse cx="134" cy="242" rx="22" ry="11" fill="#4a2f27"/>
  </g>
  <g class="ch-body">
    <path d="M54 198 C54 154 78 132 110 132 C142 132 166 154 166 198 C166 208 154 214 110 214 C66 214 54 208 54 198Z" fill="url(#g-coral)"/>
    <path d="M86 148 C96 162 124 162 134 148" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="7" stroke-linecap="round"/>
  </g>
  <g class="ch-arm-l">
    <rect x="30" y="148" width="28" height="64" rx="14" fill="url(#g-coral)" transform="rotate(12 44 162)"/>
    <circle cx="40" cy="210" r="14" fill="url(#g-skin)"/>
  </g>
  <g class="ch-arm-r">
    <rect x="160" y="144" width="28" height="66" rx="14" fill="url(#g-coral)" transform="rotate(-34 174 158)"/>
    <circle cx="197" cy="192" r="15" fill="url(#g-skin)"/>
  </g>
  <g class="ch-head">
    <circle cx="110" cy="88" r="56" fill="url(#g-skin)"/>
    <circle cx="110" cy="26" r="22" fill="url(#g-hair)"/>
    <path d="M55 86 C50 46 78 24 110 24 C142 24 170 46 165 86 C158 64 138 52 110 52 C82 52 62 64 55 86Z" fill="url(#g-hair)"/>
    <path d="M62 62 C74 40 98 32 122 34" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="7" stroke-linecap="round"/>
    <circle cx="164" cy="74" r="10" fill="url(#g-coral)"/>
    <g class="ch-eyes">
      <ellipse cx="89" cy="92" rx="11" ry="13" fill="#fff"/>
      <ellipse cx="131" cy="92" rx="11" ry="13" fill="#fff"/>
      <g class="ch-pupil">
        <circle cx="91" cy="94" r="6.5" fill="#3b2a24"/>
        <circle cx="133" cy="94" r="6.5" fill="#3b2a24"/>
        <circle cx="88.6" cy="91" r="2.3" fill="#fff"/>
        <circle cx="130.6" cy="91" r="2.3" fill="#fff"/>
      </g>
    </g>
    <path d="M77 74 C84 69 94 69 101 73" fill="none" stroke="#4a2f27" stroke-width="5" stroke-linecap="round"/>
    <path d="M119 73 C126 69 136 69 143 74" fill="none" stroke="#4a2f27" stroke-width="5" stroke-linecap="round"/>
    <ellipse cx="72" cy="112" rx="10" ry="6" fill="#ff8f7a" opacity=".55"/>
    <ellipse cx="148" cy="112" rx="10" ry="6" fill="#ff8f7a" opacity=".55"/>
    <path class="ch-mouth" d="M95 113 C102 124 118 124 125 113" fill="none" stroke="#8a2f2f" stroke-width="6.5" stroke-linecap="round"/>
  </g>
</svg>`;
  },

  walker() {
    return `
<svg class="clay-svg char" viewBox="0 0 190 250">
  <ellipse cx="95" cy="238" rx="58" ry="10" fill="#7a4a2e" opacity=".18"/>
  <g class="leg-l">
    <rect x="64" y="168" width="28" height="62" rx="14" fill="#3f63b8" transform="rotate(14 78 178)"/>
    <ellipse cx="64" cy="230" rx="20" ry="10" fill="#3b2a24"/>
  </g>
  <g class="leg-r">
    <rect x="98" y="168" width="28" height="62" rx="14" fill="#3f63b8" transform="rotate(-16 112 178)"/>
    <ellipse cx="134" cy="228" rx="20" ry="10" fill="#3b2a24"/>
  </g>
  <g class="ch-body">
    <path d="M52 174 C52 136 72 116 96 116 C120 116 140 136 140 174 C140 184 130 190 96 190 C62 190 52 184 52 174Z" fill="url(#g-teal)"/>
    <rect x="62" y="130" width="14" height="52" rx="7" fill="#ffb703"/>
    <path d="M78 132 C88 144 106 144 116 132" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="6" stroke-linecap="round"/>
  </g>
  <g class="ch-arm-l">
    <rect x="30" y="130" width="26" height="56" rx="13" fill="url(#g-teal)" transform="rotate(34 42 142)"/>
    <circle cx="22" cy="182" r="13" fill="url(#g-skin)"/>
  </g>
  <g class="ch-arm-r">
    <rect x="134" y="130" width="26" height="56" rx="13" fill="url(#g-teal)" transform="rotate(-34 146 142)"/>
    <circle cx="168" cy="180" r="13" fill="url(#g-skin)"/>
  </g>
  <g class="ch-head">
    <circle cx="96" cy="76" r="46" fill="url(#g-skin)"/>
    <circle cx="52" cy="82" r="9" fill="#eda268"/>
    <path d="M50 64 C52 34 74 24 96 24 C120 24 142 34 144 64 C130 52 114 48 96 48 C78 48 64 52 50 64Z" fill="url(#g-teal)"/>
    <path d="M132 56 C160 56 168 62 168 68 C150 68 138 66 130 64Z" fill="#15977c"/>
    <g class="ch-eyes">
      <ellipse cx="80" cy="78" rx="9.5" ry="11.5" fill="#fff"/>
      <ellipse cx="114" cy="78" rx="9.5" ry="11.5" fill="#fff"/>
      <g class="ch-pupil">
        <circle cx="82" cy="80" r="5.6" fill="#3b2a24"/>
        <circle cx="116" cy="80" r="5.6" fill="#3b2a24"/>
        <circle cx="80" cy="77" r="2" fill="#fff"/>
        <circle cx="114" cy="77" r="2" fill="#fff"/>
      </g>
    </g>
    <ellipse cx="65" cy="95" rx="8" ry="5" fill="#ff8f7a" opacity=".55"/>
    <ellipse cx="127" cy="95" rx="8" ry="5" fill="#ff8f7a" opacity=".55"/>
    <path class="ch-mouth" d="M86 96 C92 105 102 105 108 96" fill="none" stroke="#5b2f24" stroke-width="5.5" stroke-linecap="round"/>
  </g>
</svg>`;
  },

  cyclist() {
    return `
<svg class="clay-svg cyclist" viewBox="0 0 320 250">
  <ellipse cx="160" cy="234" rx="136" ry="11" fill="#7a4a2e" opacity=".16"/>
  <g class="wheel w-l">
    <circle cx="76" cy="176" r="46" fill="none" stroke="#3b3540" stroke-width="16"/>
    <circle cx="76" cy="176" r="32" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="4"/>
    <path d="M76 144 V208 M44 176 H108 M54 154 L98 198 M98 154 L54 198" stroke="#c9c2b8" stroke-width="3" opacity=".7"/>
    <circle cx="76" cy="176" r="10" fill="url(#g-amber)"/>
  </g>
  <g class="wheel w-r">
    <circle cx="244" cy="176" r="46" fill="none" stroke="#3b3540" stroke-width="16"/>
    <circle cx="244" cy="176" r="32" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="4"/>
    <path d="M244 144 V208 M212 176 H276 M222 154 L266 198 M266 154 L222 198" stroke="#c9c2b8" stroke-width="3" opacity=".7"/>
    <circle cx="244" cy="176" r="10" fill="url(#g-amber)"/>
  </g>
  <path d="M76 176 L124 112 L196 112 L244 176 M124 112 L156 176 L76 176 M196 112 L184 88 L214 84" fill="none" stroke="#2fc9a7" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="106" y="98" width="44" height="14" rx="7" fill="#3b2a24"/>
  <g class="ch-legs">
    <rect x="142" y="132" width="26" height="56" rx="13" fill="#3f63b8" transform="rotate(24 155 140)"/>
    <ellipse cx="166" cy="184" rx="18" ry="9" fill="#3b2a24"/>
  </g>
  <path d="M138 138 C138 108 154 96 176 96 C198 96 214 112 212 142 C210 162 196 172 176 172 C154 172 138 160 138 138Z" fill="url(#g-amber)"/>
  <g class="ch-arm">
    <rect x="190" y="110" width="24" height="52" rx="12" fill="url(#g-amber)" transform="rotate(-48 202 120)"/>
    <circle cx="226" cy="92" r="12" fill="url(#g-skin)"/>
  </g>
  <g class="ch-head">
    <circle cx="182" cy="66" r="42" fill="url(#g-skin)"/>
    <path d="M140 62 C142 28 164 14 188 16 C212 18 228 38 224 64 C206 50 188 46 172 48 C158 50 148 54 140 62Z" fill="url(#g-coral)"/>
    <path d="M146 46 C160 26 190 20 214 36" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="7" stroke-linecap="round"/>
    <g class="ch-eyes">
      <ellipse cx="170" cy="68" rx="8.5" ry="10.5" fill="#fff"/>
      <ellipse cx="200" cy="68" rx="8.5" ry="10.5" fill="#fff"/>
      <g class="ch-pupil">
        <circle cx="172" cy="70" r="5" fill="#3b2a24"/>
        <circle cx="202" cy="70" r="5" fill="#3b2a24"/>
        <circle cx="170.4" cy="67.4" r="1.9" fill="#fff"/>
        <circle cx="200.4" cy="67.4" r="1.9" fill="#fff"/>
      </g>
    </g>
    <path class="ch-mouth" d="M176 86 C182 94 192 94 198 86" fill="none" stroke="#5b2f24" stroke-width="5" stroke-linecap="round"/>
  </g>
</svg>`;
  },

  shield() {
    return `
<svg class="clay-svg shield-mascot" viewBox="0 0 230 260">
  <ellipse cx="115" cy="246" rx="74" ry="12" fill="#7a4a2e" opacity=".18"/>
  <g class="shield-body">
    <path d="M115 14 C150 38 180 46 198 48 V116 C198 170 164 212 115 238 C66 212 32 170 32 116 V48 C50 46 80 38 115 14Z" fill="url(#g-teal)"/>
    <path d="M115 30 C144 50 168 56 184 58 V116 C184 160 156 194 115 218 C74 194 46 160 46 116 V58 C62 56 86 50 115 30Z" fill="none" stroke="#fff" stroke-opacity=".32" stroke-width="6"/>
    <path d="M66 70 C78 54 94 46 110 38" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="9" stroke-linecap="round"/>
    <g class="ch-eyes">
      <ellipse cx="90" cy="106" rx="11" ry="13.5" fill="#fff"/>
      <ellipse cx="140" cy="106" rx="11" ry="13.5" fill="#fff"/>
      <g class="ch-pupil">
        <circle cx="92" cy="108" r="6.6" fill="#195e4f"/>
        <circle cx="142" cy="108" r="6.6" fill="#195e4f"/>
        <circle cx="89.6" cy="105" r="2.4" fill="#fff"/>
        <circle cx="139.6" cy="105" r="2.4" fill="#fff"/>
      </g>
    </g>
    <ellipse cx="72" cy="128" rx="10" ry="6" fill="#fff" opacity=".35"/>
    <ellipse cx="158" cy="128" rx="10" ry="6" fill="#fff" opacity=".35"/>
    <path class="ch-mouth" d="M101 132 C108 143 122 143 129 132" fill="none" stroke="#195e4f" stroke-width="6.5" stroke-linecap="round"/>
    <circle cx="115" cy="180" r="32" fill="#fff8ec"/>
    <path d="M99 180 L111 192 L133 166" fill="none" stroke="#15977c" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
</svg>`;
  },
});
