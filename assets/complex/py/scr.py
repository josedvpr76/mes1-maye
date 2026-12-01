import os

defs = """  <defs>
    <linearGradient id="whiteTier" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#f3eef8" />
      <stop offset="30%" stop-color="#ffffff" />
      <stop offset="75%" stop-color="#faf7fc" />
      <stop offset="100%" stop-color="#e5dced" />
    </linearGradient>

    <linearGradient id="purpleTier" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#6b3fa0" />
      <stop offset="35%" stop-color="#8b5fbf" />
      <stop offset="75%" stop-color="#7a4eb0" />
      <stop offset="100%" stop-color="#532d80" />
    </linearGradient>

    <linearGradient id="standGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#e2dce8" />
      <stop offset="35%" stop-color="#ffffff" />
      <stop offset="70%" stop-color="#f4f0f8" />
      <stop offset="100%" stop-color="#cfc6d9" />
    </linearGradient>

    <linearGradient id="doveGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#b695db" />
      <stop offset="50%" stop-color="#7c4fb3" />
      <stop offset="100%" stop-color="#4e2a7a" />
    </linearGradient>

    <filter id="dropShadow" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="#2b1447" flood-opacity="0.18" />
    </filter>
  </defs>"""

# 1. plato.svg (Pedestal / Base)
plato_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="65 555 470 285" width="470" height="285">
{defs}
  <ellipse cx="300" cy="818" rx="125" ry="14" fill="#d8cfe3" opacity="0.7" />
  <g id="pedestal" filter="url(#dropShadow)">
    <path d="M 205,815 C 210,795 245,785 268,778 L 332,778 C 355,785 390,795 395,815 Z" fill="url(#standGrad)" stroke="#d2c7de" stroke-width="1.5"/>
    <ellipse cx="300" cy="815" rx="95" ry="7" fill="#ebe5f2" />
    <path d="M 268,778 C 282,730 284,660 250,612 L 350,612 C 316,660 318,730 332,778 Z" fill="url(#standGrad)" stroke="#d2c7de" stroke-width="1.5"/>
    <ellipse cx="300" cy="735" rx="22" ry="5" fill="#ffffff" stroke="#cfc6d9" stroke-width="1.5"/>
    <path d="M 75,585 Q 75,570 105,570 L 495,570 Q 525,570 525,585 L 525,602 
             Q 510,616 495,602 Q 480,616 465,602 Q 450,616 435,602 Q 420,616 405,602 
             Q 390,616 375,602 Q 360,616 345,602 Q 330,616 315,602 Q 300,616 285,602 
             Q 270,616 255,602 Q 240,616 225,602 Q 210,616 195,602 Q 180,616 165,602 
             Q 150,616 135,602 Q 120,616 105,602 Q 90,616 75,602 Z" 
          fill="url(#standGrad)" stroke="#cfc6d9" stroke-width="1.5"/>
    <rect x="108" y="562" width="384" height="8" rx="4" fill="#9b72cf" />
  </g>
</svg>"""

# 2. piso1.svg (Piso inferior - blanco con cascada de flores moradas y lila)
piso1_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="110 385 380 185" width="380" height="185">
{defs}
  <g id="tier-bottom">
    <path d="M 122,425 Q 122,405 142,405 L 458,405 Q 478,405 478,425 L 478,562 L 122,562 Z" 
          fill="url(#whiteTier)" stroke="#dfd6e8" stroke-width="1.5"/>
    <g fill="#ffffff" stroke="#d8cde3" stroke-width="1.2">
      <circle cx="124" cy="556" r="7"/><circle cx="137" cy="556" r="7"/><circle cx="150" cy="556" r="7"/>
      <circle cx="163" cy="556" r="7"/><circle cx="176" cy="556" r="7"/><circle cx="189" cy="556" r="7"/>
      <circle cx="202" cy="556" r="7"/><circle cx="215" cy="556" r="7"/><circle cx="228" cy="556" r="7"/>
      <circle cx="241" cy="556" r="7"/><circle cx="254" cy="556" r="7"/><circle cx="267" cy="556" r="7"/>
      <circle cx="280" cy="556" r="7"/><circle cx="293" cy="556" r="7"/><circle cx="306" cy="556" r="7"/>
      <circle cx="319" cy="556" r="7"/><circle cx="332" cy="556" r="7"/><circle cx="345" cy="556" r="7"/>
      <circle cx="358" cy="556" r="7"/><circle cx="371" cy="556" r="7"/><circle cx="384" cy="556" r="7"/>
      <circle cx="397" cy="556" r="7"/><circle cx="410" cy="556" r="7"/><circle cx="423" cy="556" r="7"/>
      <circle cx="436" cy="556" r="7"/><circle cx="449" cy="556" r="7"/><circle cx="462" cy="556" r="7"/>
      <circle cx="475" cy="556" r="7"/>
    </g>
    <g fill="#9e79c7" stroke="#6f489c" stroke-width="1">
      <path d="M 140,510 Q 120,490 130,470 Q 150,485 140,510 Z"/>
      <path d="M 245,515 Q 235,490 255,480 Q 265,500 245,515 Z"/>
      <path d="M 355,495 Q 340,470 360,455 Q 375,475 355,495 Z"/>
      <path d="M 415,435 Q 405,405 425,390 Q 440,415 415,435 Z"/>
      <path d="M 455,475 Q 475,455 470,435 Q 445,450 455,475 Z"/>
    </g>
    <g transform="translate(260,535)">
      <circle r="22" fill="#4f267a"/><circle r="16" fill="#633396" stroke="#3c1961" stroke-width="1.5"/>
      <circle r="10" fill="#7742b0" stroke="#3c1961" stroke-width="1.5"/><circle r="4" fill="#3c1961"/>
    </g>
    <g transform="translate(325,535)">
      <circle r="23" fill="#461e70"/><circle r="16" fill="#5d2d8f" stroke="#341257" stroke-width="1.5"/>
      <circle r="10" fill="#743eb0" stroke="#341257" stroke-width="1.5"/><circle r="4" fill="#341257"/>
    </g>
    <g transform="translate(445,528)">
      <circle r="21" fill="#461e70"/><circle r="15" fill="#5d2d8f" stroke="#341257" stroke-width="1.5"/>
      <circle r="9" fill="#743eb0" stroke="#341257" stroke-width="1.5"/><circle r="4" fill="#341257"/>
    </g>
    <g transform="translate(195,532)">
      <circle r="20" fill="#8c62bd"/><circle r="14" fill="#a27bd1" stroke="#683f99" stroke-width="1.5"/>
      <circle r="8" fill="#b997e3" stroke="#683f99" stroke-width="1.5"/><circle r="3" fill="#ffffff"/>
    </g>
    <g transform="translate(390,532)">
      <circle r="21" fill="#7b4eb0"/><circle r="15" fill="#9468c9" stroke="#59318a" stroke-width="1.5"/>
      <circle r="9" fill="#ad84de" stroke="#59318a" stroke-width="1.5"/><circle r="3" fill="#ffffff"/>
    </g>
    <g transform="translate(360,492)">
      <circle r="20" fill="#8c62bd"/><circle r="14" fill="#a27bd1" stroke="#683f99" stroke-width="1.5"/>
      <circle r="8" fill="#b997e3" stroke="#683f99" stroke-width="1.5"/><circle r="3" fill="#ffffff"/>
    </g>
    <g transform="translate(430,482)">
      <circle r="19" fill="#9c75c9"/><circle r="13" fill="#b592de" stroke="#71499e" stroke-width="1.5"/>
      <circle r="7" fill="#cbb0eb" stroke="#71499e" stroke-width="1.5"/><circle r="3" fill="#ffffff"/>
    </g>
    <g transform="translate(148,525)">
      <circle r="18" fill="#bfa1e0"/><circle r="12" fill="#d3bcf0" stroke="#8e69b8" stroke-width="1.2"/>
      <circle r="4" fill="#ffffff"/>
    </g>
    <g transform="translate(295,502)">
      <circle r="17" fill="#c7ace6"/><circle r="11" fill="#dbc5f5" stroke="#8e69b8" stroke-width="1.2"/>
      <circle r="4" fill="#ffffff"/>
    </g>
    <g transform="translate(405,448)">
      <circle r="18" fill="#bfa1e0"/><circle r="12" fill="#d3bcf0" stroke="#8e69b8" stroke-width="1.2"/>
      <circle r="4" fill="#ffffff"/>
    </g>
    <g transform="translate(435,418)">
      <circle r="15" fill="#cbb0eb"/><circle r="10" fill="#e0ccf7" stroke="#8e69b8" stroke-width="1.2"/>
      <circle r="3" fill="#ffffff"/>
    </g>
  </g>
</svg>"""

# 3. piso2.svg (Piso medio - morado con guirnaldas y perlas)
piso2_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="155 250 290 165" width="290" height="165">
{defs}
  <g id="tier-middle">
    <path d="M 165,275 Q 165,258 183,258 L 417,258 Q 435,258 435,275 L 435,405 L 165,405 Z" 
          fill="url(#purpleTier)" stroke="#5b328a" stroke-width="1.5"/>
    <g fill="#ffffff" stroke="#d8cde3" stroke-width="1.2">
      <circle cx="168" cy="402" r="6"/><circle cx="179" cy="402" r="6"/><circle cx="190" cy="402" r="6"/>
      <circle cx="201" cy="402" r="6"/><circle cx="212" cy="402" r="6"/><circle cx="223" cy="402" r="6"/>
      <circle cx="234" cy="402" r="6"/><circle cx="245" cy="402" r="6"/><circle cx="256" cy="402" r="6"/>
      <circle cx="267" cy="402" r="6"/><circle cx="278" cy="402" r="6"/><circle cx="289" cy="402" r="6"/>
      <circle cx="300" cy="402" r="6"/><circle cx="311" cy="402" r="6"/><circle cx="322" cy="402" r="6"/>
      <circle cx="333" cy="402" r="6"/><circle cx="344" cy="402" r="6"/><circle cx="355" cy="402" r="6"/>
      <circle cx="366" cy="402" r="6"/><circle cx="377" cy="402" r="6"/><circle cx="388" cy="402" r="6"/>
      <circle cx="399" cy="402" r="6"/><circle cx="410" cy="402" r="6"/><circle cx="421" cy="402" r="6"/>
      <circle cx="432" cy="402" r="6"/>
    </g>
    <path d="M 165,280 Q 195,330 230,280" fill="none" stroke="#9f78cf" stroke-width="12" stroke-linecap="round"/>
    <path d="M 165,280 Q 195,330 230,280" fill="none" stroke="#532b82" stroke-width="12" stroke-dasharray="3,6" opacity="0.5"/>
    <path d="M 230,280 Q 300,348 370,280" fill="none" stroke="#9f78cf" stroke-width="14" stroke-linecap="round"/>
    <path d="M 230,280 Q 300,348 370,280" fill="none" stroke="#532b82" stroke-width="14" stroke-dasharray="3,7" opacity="0.5"/>
    <path d="M 370,280 Q 405,330 435,280" fill="none" stroke="#9f78cf" stroke-width="12" stroke-linecap="round"/>
    <path d="M 370,280 Q 405,330 435,280" fill="none" stroke="#532b82" stroke-width="12" stroke-dasharray="3,6" opacity="0.5"/>
    <path d="M 165,292 Q 195,345 230,285" fill="none" stroke="#ffffff" stroke-width="4" stroke-dasharray="1,7" stroke-linecap="round"/>
    <path d="M 230,285 Q 300,362 370,285" fill="none" stroke="#ffffff" stroke-width="4.5" stroke-dasharray="1,7.5" stroke-linecap="round"/>
    <path d="M 230,288 Q 300,378 370,288" fill="none" stroke="#f0e8fa" stroke-width="3.5" stroke-dasharray="1,7" stroke-linecap="round"/>
    <path d="M 370,285 Q 405,345 435,292" fill="none" stroke="#ffffff" stroke-width="4" stroke-dasharray="1,7" stroke-linecap="round"/>
    <g fill="#ffffff" stroke="#cbbbe0" stroke-width="1">
      <circle cx="230" cy="280" r="5"/><circle cx="224" cy="276" r="4"/><circle cx="236" cy="276" r="4"/>
      <circle cx="225" cy="285" r="4"/><circle cx="235" cy="285" r="4"/>
      <circle cx="370" cy="280" r="5"/><circle cx="364" cy="276" r="4"/><circle cx="376" cy="276" r="4"/>
      <circle cx="365" cy="285" r="4"/><circle cx="375" cy="285" r="4"/>
    </g>
  </g>
</svg>"""

# 4. piso3.svg (Piso superior - blanco con encaje morado)
piso3_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="195 120 210 148" width="210" height="148">
{defs}
  <g id="tier-top">
    <path d="M 205,145 Q 205,130 220,130 L 380,130 Q 395,130 395,145 L 395,258 L 205,258 Z" 
          fill="url(#whiteTier)" stroke="#dfd6e8" stroke-width="1.5"/>
    <g fill="#ffffff" stroke="#d8cde3" stroke-width="1.2">
      <circle cx="208" cy="255" r="5.5"/><circle cx="218" cy="255" r="5.5"/><circle cx="228" cy="255" r="5.5"/>
      <circle cx="238" cy="255" r="5.5"/><circle cx="248" cy="255" r="5.5"/><circle cx="258" cy="255" r="5.5"/>
      <circle cx="268" cy="255" r="5.5"/><circle cx="278" cy="255" r="5.5"/><circle cx="288" cy="255" r="5.5"/>
      <circle cx="298" cy="255" r="5.5"/><circle cx="308" cy="255" r="5.5"/><circle cx="318" cy="255" r="5.5"/>
      <circle cx="328" cy="255" r="5.5"/><circle cx="338" cy="255" r="5.5"/><circle cx="348" cy="255" r="5.5"/>
      <circle cx="358" cy="255" r="5.5"/><circle cx="368" cy="255" r="5.5"/><circle cx="378" cy="255" r="5.5"/>
      <circle cx="388" cy="255" r="5.5"/>
    </g>
    <g fill="none" stroke="#8558ba" stroke-width="2">
      <path d="M 205,152 Q 228,185 252,152 Q 300,198 348,152 Q 372,185 395,152" stroke-width="2.5"/>
      <path d="M 205,160 Q 228,198 252,160 Q 300,215 348,160 Q 372,198 395,160" stroke-dasharray="2,3"/>
      <path d="M 252,152 L 300,222 L 348,152" stroke-width="1.5" opacity="0.8"/>
      <path d="M 272,175 Q 300,205 328,175" stroke-width="1.5"/>
      <path d="M 205,152 L 228,198 L 252,152" stroke-width="1.3" opacity="0.8"/>
      <path d="M 348,152 L 372,198 L 395,152" stroke-width="1.3" opacity="0.8"/>
    </g>
    <g fill="#8558ba">
      <circle cx="252" cy="152" r="4.5"/>
      <circle cx="300" cy="156" r="5"/>
      <circle cx="348" cy="152" r="4.5"/>
      <circle cx="300" cy="222" r="4"/>
      <circle cx="228" cy="198" r="3.5"/>
      <circle cx="372" cy="198" r="3.5"/>
      <circle cx="240" cy="215" r="4"/>
      <circle cx="360" cy="215" r="4"/>
    </g>
  </g>
</svg>"""

# 5. piso4.svg (Nivel 4 superior / Adorno de palomas y corazón)
piso4_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="190 25 220 115" width="220" height="115">
{defs}
  <g id="cake-topper" filter="url(#dropShadow)">
    <path d="M 300,130 C 282,112 268,94 282,80 C 291,72 298,78 300,85 C 302,78 309,72 318,80 C 332,94 318,112 300,130 Z" 
          fill="none" stroke="#8558ba" stroke-width="4.5" stroke-linejoin="round"/>
    <path d="M 300,130 C 282,112 268,94 282,80 C 291,72 298,78 300,85 C 302,78 309,72 318,80 C 332,94 318,112 300,130 Z" 
          fill="none" stroke="#ffffff" stroke-width="2" stroke-dasharray="2,5"/>
    <g fill="url(#doveGrad)" stroke="#44216e" stroke-width="1.2" stroke-linejoin="round">
      <path d="M 284,82 C 276,78 270,83 272,90 C 262,96 250,104 236,118 C 232,122 238,127 244,123 C 258,112 272,104 280,96 C 284,91 286,86 284,82 Z"/>
      <polygon points="284,83 291,85 284,88" fill="#cbb0eb"/>
      <path d="M 268,90 C 265,68 262,46 254,32 C 251,42 252,55 256,68 C 248,54 244,44 242,38 C 242,52 246,66 252,78 Z"/>
      <path d="M 262,94 C 242,78 220,66 202,58 C 206,68 216,76 226,82 C 214,77 206,74 202,72 C 210,82 222,88 234,92 C 222,90 214,89 210,89 C 222,97 238,101 254,101 Z"/>
      <circle cx="277" cy="84" r="1.5" fill="#ffffff" stroke="none"/>
    </g>
    <g fill="url(#doveGrad)" stroke="#44216e" stroke-width="1.2" stroke-linejoin="round">
      <path d="M 316,82 C 324,78 330,83 328,90 C 338,96 350,104 364,118 C 368,122 362,127 356,123 C 342,112 328,104 320,96 C 316,91 314,86 316,82 Z"/>
      <polygon points="316,83 309,85 316,88" fill="#cbb0eb"/>
      <path d="M 332,90 C 335,68 338,46 346,32 C 349,42 348,55 344,68 C 352,54 356,44 358,38 C 358,52 354,66 348,78 Z"/>
      <path d="M 338,94 C 358,78 380,66 398,58 C 394,68 384,76 374,82 C 386,77 394,74 398,72 C 390,82 378,88 366,92 C 378,90 386,89 390,89 C 378,97 362,101 346,101 Z"/>
      <circle cx="323" cy="84" r="1.5" fill="#ffffff" stroke="none"/>
    </g>
  </g>
</svg>"""

files = {
    "plato.svg": plato_svg,
    "piso1.svg": piso1_svg,
    "piso2.svg": piso2_svg,
    "piso3.svg": piso3_svg,
    "piso4.svg": piso4_svg,
}

for fname, content in files.items():
    with open(fname, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created {fname}: {os.path.getsize(fname)} bytes")
