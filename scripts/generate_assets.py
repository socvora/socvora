#!/usr/bin/env python3
"""Generate bold, cyber-ops themed SVG assets for SOCVORA's GitHub Profile README.

Edit `profile.config.json` (and optionally replace `assets/socvora-dossier.jpg`),
then run:
    python scripts/generate_assets.py
"""

from __future__ import annotations

import base64
import html
import io
import json
from pathlib import Path
from typing import Any

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "profile.config.json"
SVG_DIR = ROOT / "svg"


def esc(text: Any) -> str:
    return html.escape(str(text), quote=True)


def color(theme: dict[str, str], key: str) -> str:
    return theme.get(key, key)


def load_portrait_data_uri(image_path: Path, target_w: int = 500, target_h: int = 664, quality: int = 84) -> str:
    with Image.open(image_path) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        # Keep the full top (CVE-2026-147144) and subject portrait sharply framed
        fitted = ImageOps.fit(im, (target_w, target_h), method=Image.Resampling.LANCZOS, centering=(0.5, 0.35))
        buf = io.BytesIO()
        fitted.save(buf, format="JPEG", quality=quality, optimize=True, progressive=True)
        encoded = base64.b64encode(buf.getvalue()).decode("ascii")
        return f"data:image/jpeg;base64,{encoded}"


def build_hero_banner(cfg: dict[str, Any]) -> str:
    t = cfg["theme"]
    ident = cfg["identity"]
    kpis = cfg["hero_kpis"]
    portrait_path = ROOT / ident["dossier_image"]
    portrait_uri = load_portrait_data_uri(portrait_path, target_w=492, target_h=652, quality=84)

    kpi_svgs = []
    card_w = 186
    gap = 12
    start_x = 396
    kpi_y = 330
    for idx, kpi in enumerate(kpis[:4]):
        cx = start_x + idx * (card_w + gap)
        accent = color(t, kpi["color"])
        kpi_svgs.append(f"""
  <g transform="translate({cx},{kpi_y})">
    <rect width="{card_w}" height="68" rx="8" fill="{t['bg_panel']}" fill-opacity="0.92" stroke="{accent}" stroke-opacity="0.55" stroke-width="1.2"/>
    <rect x="0" y="0" width="4" height="68" rx="2" fill="{accent}"/>
    <text x="14" y="24" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="10" font-weight="700" letter-spacing="0.9" fill="{t['text_muted']}">{esc(kpi['label'])}</text>
    <text x="14" y="50" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="14.5" font-weight="800" fill="{t['text_primary']}">{esc(kpi['value'])}</text>
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="496" viewBox="0 0 1200 496" role="img" aria-label="{esc(ident['handle'])} - {esc(ident['role'])}">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_dark']}"/>
      <stop offset="52%" stop-color="{t['bg_mid']}"/>
      <stop offset="100%" stop-color="#050b18"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="48%" stop-color="{t['accent_cyan']}"/>
      <stop offset="100%" stop-color="{t['accent_blue']}"/>
    </linearGradient>
    <linearGradient id="frameGlow" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['accent_cyan']}"/>
      <stop offset="50%" stop-color="{t['accent_blue']}"/>
      <stop offset="100%" stop-color="{t['accent_red']}"/>
    </linearGradient>
    <linearGradient id="scanGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['accent_cyan']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['accent_cyan']}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="{t['accent_cyan']}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="orbCyan" cx="84%" cy="18%" r="36%">
      <stop offset="0%" stop-color="{t['accent_cyan']}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{t['accent_cyan']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orbRed" cx="22%" cy="82%" r="34%">
      <stop offset="0%" stop-color="{t['accent_red']}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{t['accent_red']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#1e3a5f" stroke-opacity="0.25" stroke-width="0.8"/>
    </pattern>
    <clipPath id="cardClip">
      <rect x="0" y="0" width="1200" height="496" rx="16"/>
    </clipPath>
    <clipPath id="portraitClip">
      <rect x="34" y="34" width="324" height="428" rx="12"/>
    </clipPath>
    <linearGradient id="portVig" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="68%" stop-color="#020611" stop-opacity="0"/>
      <stop offset="100%" stop-color="#020611" stop-opacity="0.88"/>
    </linearGradient>
    <style>
      .pulse {{ animation: pulseDot 2.1s ease-in-out infinite; }}
      .blink {{ animation: blinkCur 1.1s steps(1,end) infinite; }}
      .scanline {{ animation: scanMove 5.5s linear infinite; }}
      .dashFlow {{ stroke-dasharray: 10 8; animation: dashMove 12s linear infinite; }}
      @keyframes pulseDot {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes blinkCur {{ 0%,49% {{ opacity: 1; }} 50%,100% {{ opacity: 0; }} }}
      @keyframes scanMove {{ 0% {{ transform: translateY(-60px); }} 100% {{ transform: translateY(490px); }} }}
      @keyframes dashMove {{ to {{ stroke-dashoffset: -180; }} }}
    </style>
  </defs>

  <g clip-path="url(#cardClip)">
    <!-- Base obsidian cyber background -->
    <rect width="1200" height="496" fill="url(#bgGrad)"/>
    <rect width="1200" height="496" fill="url(#grid)"/>
    <rect width="1200" height="496" fill="url(#orbCyan)"/>
    <rect width="1200" height="496" fill="url(#orbRed)"/>

    <!-- Decorative circuit traces -->
    <path d="M 360 72 L 1168 72" stroke="{t['accent_cyan']}" stroke-opacity="0.16" stroke-width="1"/>
    <path d="M 920 0 L 920 40 L 960 72 L 1200 72" fill="none" stroke="{t['accent_cyan']}" stroke-opacity="0.22" stroke-width="1.2"/>
    <path d="M 1030 496 L 1030 456 L 1066 426 L 1200 426" fill="none" stroke="{t['accent_blue']}" stroke-opacity="0.25" stroke-width="1.2" class="dashFlow"/>
    <circle cx="960" cy="72" r="3" fill="{t['accent_cyan']}" opacity="0.7"/>
    <circle cx="1066" cy="426" r="3" fill="{t['accent_blue']}" opacity="0.75"/>

    <!-- Subtle animated scan sweep -->
    <rect x="0" y="0" width="1200" height="58" fill="url(#scanGrad)" class="scanline" opacity="0.45"/>

    <!-- Outer HUD border -->
    <rect x="1" y="1" width="1198" height="494" rx="15" fill="none" stroke="url(#frameGlow)" stroke-opacity="0.55" stroke-width="1.6"/>

    <!-- Left Dossier Frame -->
    <g>
      <rect x="28" y="28" width="336" height="440" rx="15" fill="#03070f" stroke="url(#frameGlow)" stroke-width="2"/>
      <image clip-path="url(#portraitClip)" x="34" y="34" width="324" height="428" preserveAspectRatio="xMidYMin slice" href="{portrait_uri}" xlink:href="{portrait_uri}"/>
      <!-- Subtle dark bottom vignette inside portrait for crisp label legibility -->
      <rect x="34" y="34" width="324" height="428" rx="12" fill="url(#portVig)"/>

      <!-- HUD corner brackets -->
      <path d="M 34 62 L 34 34 L 62 34" fill="none" stroke="{t['accent_cyan']}" stroke-width="3"/>
      <path d="M 330 34 L 358 34 L 358 62" fill="none" stroke="{t['accent_cyan']}" stroke-width="3"/>
      <path d="M 34 434 L 34 462 L 62 462" fill="none" stroke="{t['accent_red']}" stroke-width="3"/>
      <path d="M 330 462 L 358 462 L 358 434" fill="none" stroke="{t['accent_red']}" stroke-width="3"/>

      <!-- Bottom dossier tag -->
      <rect x="48" y="424" width="296" height="28" rx="6" fill="#040914" fill-opacity="0.82" stroke="{t['accent_cyan']}" stroke-opacity="0.45" stroke-width="1"/>
      <circle cx="63" cy="438" r="4" fill="{t['accent_green']}" class="pulse"/>
      <text x="74" y="442" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="10.5" font-weight="700" letter-spacing="1.1" fill="{t['text_primary']}">OPERATIVE DOSSIER  //  {esc(ident['clearance'])}</text>
    </g>

    <!-- Right Identity Panel -->
    <!-- Top classification bar -->
    <g transform="translate(396,34)">
      <rect width="194" height="26" rx="13" fill="{t['accent_green']}" fill-opacity="0.14" stroke="{t['accent_green']}" stroke-opacity="0.6" stroke-width="1"/>
      <circle cx="14" cy="13" r="4" fill="{t['accent_green']}" class="pulse"/>
      <text x="26" y="17" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="10.5" font-weight="700" letter-spacing="1.1" fill="#6ee7b7">{esc(ident['status'])}</text>

      <rect x="206" y="0" width="256" height="26" rx="13" fill="{t['accent_cyan']}" fill-opacity="0.10" stroke="{t['accent_cyan']}" stroke-opacity="0.42" stroke-width="1"/>
      <text x="220" y="17" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="10.5" font-weight="700" letter-spacing="1.0" fill="{t['accent_cyan']}">{esc(ident['org'])}</text>

      <text x="772" y="17" text-anchor="end" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="10.5" font-weight="600" fill="{t['text_muted']}">CLASS: BLUE-TEAM // SEC-OPS</text>
    </g>

    <!-- Hero Handle -->
    <text x="396" y="156" font-family="'Inter','Segoe UI','DejaVu Sans',Arial,sans-serif" font-size="82" font-weight="900" letter-spacing="6" fill="{t['accent_cyan']}" opacity="0.16">{esc(ident['handle'])}</text>
    <text x="394" y="153" font-family="'Inter','Segoe UI','DejaVu Sans',Arial,sans-serif" font-size="82" font-weight="900" letter-spacing="6" fill="url(#titleGrad)">{esc(ident['handle'])}</text>

    <!-- Name + Education line -->
    <text x="396" y="188" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="15.5" font-weight="700" letter-spacing="2" fill="{t['text_primary']}">{esc(ident['full_name'].upper())}  <tspan fill="{t['accent_cyan']}">|</tspan>  <tspan fill="{t['text_secondary']}" font-size="13.5">{esc(ident['education']['short'])}</tspan></text>

    <!-- Role badges -->
    <g transform="translate(396,208)">
      <rect x="0" y="0" width="234" height="30" rx="6" fill="{t['accent_cyan']}" fill-opacity="0.13" stroke="{t['accent_cyan']}" stroke-opacity="0.65" stroke-width="1"/>
      <text x="117" y="19" text-anchor="middle" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="11.5" font-weight="700" letter-spacing="0.8" fill="{t['accent_cyan']}">{esc(ident['role'].upper())}</text>

      <rect x="246" y="0" width="206" height="30" rx="6" fill="{t['accent_red']}" fill-opacity="0.13" stroke="{t['accent_red']}" stroke-opacity="0.65" stroke-width="1"/>
      <text x="349" y="19" text-anchor="middle" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="11.5" font-weight="700" letter-spacing="0.8" fill="#fda4af">{esc(ident['secondary_roles'][0].upper())}</text>

      <rect x="464" y="0" width="166" height="30" rx="6" fill="{t['accent_purple']}" fill-opacity="0.14" stroke="{t['accent_purple']}" stroke-opacity="0.65" stroke-width="1"/>
      <text x="547" y="19" text-anchor="middle" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="11.5" font-weight="700" letter-spacing="0.8" fill="#c4b5fd">{esc(ident['secondary_roles'][1].upper())}</text>
    </g>

    <!-- Quote block -->
    <g transform="translate(396,258)">
      <rect width="780" height="54" rx="8" fill="#060d1b" fill-opacity="0.85" stroke="{t['border']}" stroke-width="1"/>
      <rect x="0" y="0" width="4" height="54" rx="2" fill="{t['accent_cyan']}"/>
      <text x="18" y="24" font-family="'Inter','Segoe UI','DejaVu Sans',Arial,sans-serif" font-size="14.5" font-style="italic" font-weight="600" fill="{t['text_primary']}">“{esc(ident['tagline'])}”</text>
      <text x="18" y="43" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="10.5" fill="{t['text_muted']}">{esc(ident['focus'])}</text>
    </g>

    <!-- KPI Cards -->
    {''.join(kpi_svgs)}

    <!-- Bottom Terminal Readout -->
    <g transform="translate(396,418)">
      <rect width="780" height="44" rx="8" fill="#030712" stroke="{t['border']}" stroke-width="1.1"/>
      <circle cx="18" cy="22" r="5" fill="#f43f5e"/>
      <circle cx="34" cy="22" r="5" fill="#f59e0b"/>
      <circle cx="50" cy="22" r="5" fill="#10b981"/>
      <text x="72" y="27" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="12.5" font-weight="600" fill="{t['accent_green']}">socvora@nullserse</text>
      <text x="206" y="27" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="12.5" fill="{t['text_secondary']}">:~$</text>
      <text x="236" y="27" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="12.5" font-weight="600" fill="{t['text_primary']}">./hunt_threats.sh --mode blue-team --team VKU.Null4ce</text>
      <rect x="634" y="14" width="9" height="17" fill="{t['accent_cyan']}" class="blink"/>
      <text x="764" y="27" text-anchor="end" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="10.5" font-weight="700" fill="{t['accent_cyan']}">[OK]</text>
    </g>
  </g>
</svg>
"""


def build_divider(cfg: dict[str, Any]) -> str:
    t = cfg["theme"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="18" viewBox="0 0 1200 18">
  <defs>
    <linearGradient id="divGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent_cyan']}" stop-opacity="0"/>
      <stop offset="25%" stop-color="{t['accent_cyan']}" stop-opacity="0.7"/>
      <stop offset="50%" stop-color="{t['accent_blue']}" stop-opacity="1"/>
      <stop offset="75%" stop-color="{t['accent_red']}" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="{t['accent_red']}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <line x1="0" y1="9" x2="1200" y2="9" stroke="url(#divGrad)" stroke-width="1.6"/>
  <polygon points="600,3 608,9 600,15 592,9" fill="{t['accent_cyan']}"/>
  <circle cx="576" cy="9" r="2.2" fill="{t['accent_cyan']}" opacity="0.75"/>
  <circle cx="624" cy="9" r="2.2" fill="{t['accent_red']}" opacity="0.75"/>
</svg>
"""


def build_terminal_whoami(cfg: dict[str, Any]) -> str:
    t = cfg["theme"]
    ident = cfg["identity"]
    teams = ", ".join(ident["teams"])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="310" viewBox="0 0 1200 310" role="img" aria-label="SOCVORA Terminal Dossier">
  <defs>
    <linearGradient id="termBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050914"/>
      <stop offset="100%" stop-color="#0a1326"/>
    </linearGradient>
    <style>
      .blink {{ animation: blinkCur 1.1s steps(1,end) infinite; }}
      @keyframes blinkCur {{ 0%,49% {{ opacity: 1; }} 50%,100% {{ opacity: 0; }} }}
    </style>
  </defs>
  <rect x="1" y="1" width="1198" height="308" rx="14" fill="url(#termBg)" stroke="{t['border']}" stroke-width="1.5"/>
  <!-- Window chrome -->
  <rect x="1" y="1" width="1198" height="38" rx="14" fill="#0d182d"/>
  <rect x="1" y="25" width="1198" height="14" fill="#0d182d"/>
  <line x1="1" y1="39" x2="1199" y2="39" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="26" cy="20" r="6" fill="#f43f5e"/>
  <circle cx="46" cy="20" r="6" fill="#f59e0b"/>
  <circle cx="66" cy="20" r="6" fill="#10b981"/>
  <text x="600" y="25" text-anchor="middle" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="12.5" font-weight="700" fill="{t['text_secondary']}">socvora@nullserse — zsh — operative_dossier.json</text>
  <text x="1174" y="25" text-anchor="end" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="11" font-weight="700" fill="{t['accent_cyan']}">AES-256-GCM</text>

  <!-- Terminal body -->
  <g font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="13.8">
    <text x="28" y="72" fill="{t['accent_green']}" font-weight="700">socvora@nullserse</text>
    <text x="174" y="72" fill="{t['text_secondary']}">:~/dossier$</text>
    <text x="274" y="72" fill="{t['text_primary']}" font-weight="600">cat operative_profile.json</text>

    <text x="28" y="102" fill="{t['text_muted']}">{{</text>
    <text x="52" y="128"><tspan fill="{t['accent_cyan']}">"operator"</tspan><tspan fill="{t['text_muted']}">:</tspan> <tspan fill="#fde68a">"{esc(ident['handle'])} ({esc(ident['full_name'])})"</tspan><tspan fill="{t['text_muted']}">,</tspan></text>
    <text x="52" y="154"><tspan fill="{t['accent_cyan']}">"role"</tspan><tspan fill="{t['text_muted']}">:</tspan> <tspan fill="#fde68a">"{esc(ident['role'])} · Security Researcher"</tspan><tspan fill="{t['text_muted']}">,</tspan></text>
    <text x="52" y="180"><tspan fill="{t['accent_cyan']}">"education"</tspan><tspan fill="{t['text_muted']}">:</tspan> <tspan fill="#fde68a">"{esc(ident['education']['school'])} ({esc(ident['education']['period'])})"</tspan><tspan fill="{t['text_muted']}">,</tspan></text>
    <text x="52" y="206"><tspan fill="{t['accent_cyan']}">"major"</tspan><tspan fill="{t['text_muted']}">:</tspan> <tspan fill="#fde68a">"{esc(ident['education']['degree'])}"</tspan><tspan fill="{t['text_muted']}">,</tspan></text>
    <text x="52" y="232"><tspan fill="{t['accent_cyan']}">"teams"</tspan><tspan fill="{t['text_muted']}">:</tspan> <tspan fill="#a7f3d0">"{esc(teams)}"</tspan><tspan fill="{t['text_muted']}">,</tspan></text>
    <text x="52" y="258"><tspan fill="{t['accent_cyan']}">"mission"</tspan><tspan fill="{t['text_muted']}">:</tspan> <tspan fill="#f8fafc">"{esc(ident['focus'])}"</tspan></text>
    <text x="28" y="284" fill="{t['text_muted']}">}}</text>

    <text x="868" y="284" fill="{t['accent_green']}" font-weight="700">STATUS:</text>
    <text x="932" y="284" fill="{t['text_primary']}" font-weight="700">READY FOR OPS</text>
    <rect x="1050" y="271" width="9" height="16" fill="{t['accent_cyan']}" class="blink"/>
  </g>
</svg>
"""


def build_cve_spotlight(cfg: dict[str, Any]) -> str:
    t = cfg["theme"]
    cve = cfg["cve_spotlight"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="224" viewBox="0 0 1200 224" role="img" aria-label="{esc(cve['id'])} Vulnerability Advisory">
  <defs>
    <linearGradient id="cveBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#170812"/>
      <stop offset="48%" stop-color="#0b1324"/>
      <stop offset="100%" stop-color="#061221"/>
    </linearGradient>
    <linearGradient id="cveEdge" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent_red']}"/>
      <stop offset="50%" stop-color="{t['accent_amber']}"/>
      <stop offset="100%" stop-color="{t['accent_cyan']}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="222" rx="14" fill="url(#cveBg)" stroke="url(#cveEdge)" stroke-opacity="0.7" stroke-width="1.6"/>
  <rect x="1" y="1" width="8" height="222" rx="4" fill="{t['accent_red']}"/>

  <!-- Left Alert Pill -->
  <g transform="translate(30,26)">
    <rect width="194" height="28" rx="6" fill="{t['accent_red']}" fill-opacity="0.18" stroke="{t['accent_red']}" stroke-opacity="0.75" stroke-width="1"/>
    <text x="97" y="18" text-anchor="middle" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="11" font-weight="800" letter-spacing="1.1" fill="#fda4af">RESPONSIBLE DISCLOSURE</text>

    <rect x="206" y="0" width="138" height="28" rx="6" fill="{t['accent_amber']}" fill-opacity="0.16" stroke="{t['accent_amber']}" stroke-opacity="0.75" stroke-width="1"/>
    <text x="275" y="18" text-anchor="middle" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="11" font-weight="800" letter-spacing="0.8" fill="#fcd34d">CVSS {esc(cve['cvss'])} · {esc(cve['severity'])}</text>

    <rect x="356" y="0" width="148" height="28" rx="6" fill="{t['accent_green']}" fill-opacity="0.14" stroke="{t['accent_green']}" stroke-opacity="0.7" stroke-width="1"/>
    <text x="430" y="18" text-anchor="middle" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="11" font-weight="800" letter-spacing="0.8" fill="#6ee7b7">FIXED IN v{esc(cve['fixed_in'])}</text>
  </g>

  <!-- Right Submission Tag -->
  <g transform="translate(950,26)">
    <rect width="220" height="58" rx="10" fill="#050b18" stroke="{t['border']}" stroke-width="1.2"/>
    <text x="110" y="24" text-anchor="middle" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="10.5" font-weight="700" letter-spacing="1" fill="{t['text_muted']}">VERIFIED BY WPSCAN</text>
    <text x="110" y="45" text-anchor="middle" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="14" font-weight="800" fill="{t['accent_cyan']}">{esc(cve['submission'])}</text>
  </g>

  <!-- Title -->
  <text x="30" y="96" font-family="'Inter','Segoe UI','DejaVu Sans',Arial,sans-serif" font-size="34" font-weight="900" letter-spacing="1.6" fill="#ffffff">{esc(cve['id'])}  <tspan font-size="22" font-weight="700" fill="{t['accent_cyan']}">—  {esc(cve['type'])}</tspan></text>

  <!-- Target -->
  <text x="30" y="128" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="13.5" font-weight="700" fill="#fcd34d">TARGET:</text>
  <text x="104" y="128" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="13.5" fill="{t['text_primary']}">{esc(cve['target'])}</text>

  <!-- Summary -->
  <text x="30" y="164" font-family="'Inter','Segoe UI','DejaVu Sans',Arial,sans-serif" font-size="14" fill="{t['text_secondary']}">{esc(cve['summary_line_1'])}</text>
  <text x="30" y="186" font-family="'Inter','Segoe UI','DejaVu Sans',Arial,sans-serif" font-size="14" fill="{t['text_secondary']}">{esc(cve['summary_line_2'])}</text>

  <!-- CVSS visual meter -->
  <g transform="translate(950,118)">
    <text x="0" y="14" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="11" font-weight="700" fill="{t['text_muted']}">SEVERITY SCORE</text>
    <text x="220" y="14" text-anchor="end" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="13" font-weight="800" fill="{t['accent_amber']}">{esc(cve['cvss'])} / 10</text>
    <rect x="0" y="24" width="220" height="12" rx="6" fill="#17243b"/>
    <rect x="0" y="24" width="150" height="12" rx="6" fill="url(#cveEdge)"/>
    <text x="0" y="58" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="10.5" fill="{t['accent_cyan']}">DISCOVERED BY: SOCVORA</text>
    <text x="0" y="75" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="10.5" fill="{t['text_muted']}">CLICK LINKS BELOW FOR WRITEUP</text>
  </g>
</svg>
"""


def build_skills_matrix(cfg: dict[str, Any]) -> str:
    t = cfg["theme"]
    groups = cfg["skills_groups"]
    col_w = 278
    gap = 16
    start_x = 20
    start_y = 66
    row_h = 46

    panel_svgs = []
    for gi, group in enumerate(groups):
        gx = start_x + gi * (col_w + gap)
        accent = color(t, group["color"])
        items_svg = []
        for ii, item in enumerate(group["items"]):
            iy = 52 + ii * row_h
            bar_w = 242
            fill_w = max(8, int(bar_w * item["level"] / 100))
            items_svg.append(f"""
    <g transform="translate(18,{iy})">
      <text x="0" y="12" font-family="'Inter','Segoe UI','DejaVu Sans',Arial,sans-serif" font-size="12" font-weight="600" fill="{t['text_primary']}">{esc(item['name'])}</text>
      <text x="{bar_w}" y="12" text-anchor="end" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="11.5" font-weight="700" fill="{accent}">{item['level']}%</text>
      <rect x="0" y="20" width="{bar_w}" height="8" rx="4" fill="#15233a"/>
      <rect x="0" y="20" width="{fill_w}" height="8" rx="4" fill="{accent}"/>
    </g>""")

        panel_svgs.append(f"""
  <g transform="translate({gx},{start_y})">
    <rect width="{col_w}" height="332" rx="12" fill="{t['bg_panel']}" stroke="{t['border']}" stroke-width="1.2"/>
    <rect x="0" y="0" width="{col_w}" height="4" rx="2" fill="{accent}"/>
    <text x="18" y="31" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="12" font-weight="800" letter-spacing="1" fill="{accent}">{esc(group['title'])}</text>
    <line x1="18" y1="42" x2="{col_w - 18}" y2="42" stroke="{t['border']}" stroke-width="1"/>
    {''.join(items_svg)}
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="422" viewBox="0 0 1200 422" role="img" aria-label="SOCVORA Technical Capability Matrix">
  <defs>
    <linearGradient id="skBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_dark']}"/>
      <stop offset="100%" stop-color="#081427"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="420" rx="14" fill="url(#skBg)" stroke="{t['border']}" stroke-width="1.4"/>
  <text x="24" y="38" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="15" font-weight="800" letter-spacing="1.6" fill="{t['text_primary']}">CAPABILITY MATRIX  <tspan fill="{t['accent_cyan']}">//  20 VERIFIED TECH STACK SKILLS</tspan></text>
  <text x="1176" y="38" text-anchor="end" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="11" font-weight="600" fill="{t['text_muted']}">SOURCE: NULLSERSE DOSSIER</text>
  {''.join(panel_svgs)}
</svg>
"""


def build_ctf_scoreboard(cfg: dict[str, Any]) -> str:
    t = cfg["theme"]
    records = cfg["ctf_records"]
    tier_colors = {
        "gold": "#fbbf24",
        "silver": "#cbd5e1",
        "bronze": "#f97316",
        "cyan": t["accent_cyan"],
        "slate": t["text_secondary"],
    }
    rows_svg = []
    for i, rec in enumerate(records):
        ry = 82 + i * 36
        accent = tier_colors.get(rec["tier"], t["accent_cyan"])
        row_bg = "#0c182c" if i % 2 == 0 else "#091323"
        rows_svg.append(f"""
  <g transform="translate(22,{ry})">
    <rect width="1156" height="31" rx="6" fill="{row_bg}" stroke="{accent}" stroke-opacity="0.22" stroke-width="1"/>
    <rect x="0" y="0" width="4" height="31" rx="2" fill="{accent}"/>
    <text x="18" y="20" font-family="'Inter','Segoe UI','DejaVu Sans',Arial,sans-serif" font-size="12.8" font-weight="700" fill="{t['text_primary']}">{esc(rec['event'])}</text>
    <text x="348" y="20" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="12" fill="{t['text_secondary']}">{esc(rec['team'])}</text>
    <text x="560" y="20" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="12.2" font-weight="800" fill="{accent}">{esc(rec['rank'])}</text>
    <text x="860" y="20" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="11.5" fill="{t['text_primary']}">{esc(rec['meta'])}</text>
    <text x="1136" y="20" text-anchor="end" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="11.5" fill="{t['text_muted']}">{esc(rec['date'])}</text>
  </g>""")

    height = 96 + len(records) * 36
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{height}" viewBox="0 0 1200 {height}" role="img" aria-label="SOCVORA CTF Combat Record">
  <defs>
    <linearGradient id="ctfBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_dark']}"/>
      <stop offset="100%" stop-color="#071226"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="{height - 2}" rx="14" fill="url(#ctfBg)" stroke="{t['border']}" stroke-width="1.4"/>
  <text x="24" y="38" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="15" font-weight="800" letter-spacing="1.6" fill="{t['text_primary']}">CTF COMBAT RECORD  <tspan fill="{t['accent_amber']}">//  {len(records)} INTERNATIONAL COMPETITIONS</tspan></text>
  <text x="1176" y="38" text-anchor="end" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="11" font-weight="700" fill="{t['accent_cyan']}">3 PODIUM FINISHES</text>

  <!-- Table headers -->
  <g font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="10.5" font-weight="700" letter-spacing="1" fill="{t['text_muted']}">
    <text x="40" y="68">COMPETITION</text>
    <text x="370" y="68">TEAM</text>
    <text x="582" y="68">STANDING</text>
    <text x="882" y="68">DETAILS / SCORE</text>
    <text x="1158" y="68" text-anchor="end">DATE</text>
  </g>
  <line x1="22" y1="75" x2="1178" y2="75" stroke="{t['border']}" stroke-width="1"/>
  {''.join(rows_svg)}
</svg>
"""


def build_quote_footer(cfg: dict[str, Any]) -> str:
    t = cfg["theme"]
    qf = cfg["quote_footer"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="146" viewBox="0 0 1200 146" role="img" aria-label="SOCVORA Motto">
  <defs>
    <linearGradient id="qfBg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#050a16"/>
      <stop offset="50%" stop-color="#0b172c"/>
      <stop offset="100%" stop-color="#050a16"/>
    </linearGradient>
    <linearGradient id="qfLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent_cyan']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['accent_cyan']}" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{t['accent_red']}" stop-opacity="0"/>
    </linearGradient>
    <style>
      .pulse {{ animation: pulseDot 2.2s ease-in-out infinite; }}
      @keyframes pulseDot {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    </style>
  </defs>
  <rect x="1" y="1" width="1198" height="144" rx="14" fill="url(#qfBg)" stroke="{t['border']}" stroke-width="1.4"/>
  <path d="M 22 40 L 22 18 L 44 18" fill="none" stroke="{t['accent_cyan']}" stroke-width="2.5"/>
  <path d="M 1156 18 L 1178 18 L 1178 40" fill="none" stroke="{t['accent_cyan']}" stroke-width="2.5"/>
  <path d="M 22 106 L 22 128 L 44 128" fill="none" stroke="{t['accent_red']}" stroke-width="2.5"/>
  <path d="M 1156 128 L 1178 128 L 1178 106" fill="none" stroke="{t['accent_red']}" stroke-width="2.5"/>

  <text x="600" y="64" text-anchor="middle" font-family="'Inter','Segoe UI','DejaVu Sans',Arial,sans-serif" font-size="22" font-style="italic" font-weight="700" fill="{t['text_primary']}">“{esc(qf['quote'])}”</text>
  <line x1="220" y1="84" x2="980" y2="84" stroke="url(#qfLine)" stroke-width="1.2"/>
  <text x="600" y="110" text-anchor="middle" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="11.5" font-weight="700" letter-spacing="1.4" fill="{t['accent_cyan']}">{esc(qf['subtext'])}</text>
  <circle cx="480" cy="128" r="3.2" fill="{t['accent_green']}" class="pulse"/>
  <text x="492" y="132" font-family="'JetBrains Mono','Cascadia Code','Consolas',monospace" font-size="10" font-weight="700" letter-spacing="1.2" fill="#6ee7b7">{esc(qf['status'])}</text>
</svg>
"""


def main() -> None:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    SVG_DIR.mkdir(parents=True, exist_ok=True)

    outputs = {
        "hero-banner.svg": build_hero_banner(cfg),
        "divider.svg": build_divider(cfg),
        "terminal-whoami.svg": build_terminal_whoami(cfg),
        "cve-spotlight.svg": build_cve_spotlight(cfg),
        "skills-matrix.svg": build_skills_matrix(cfg),
        "ctf-scoreboard.svg": build_ctf_scoreboard(cfg),
        "quote-footer.svg": build_quote_footer(cfg),
    }

    for filename, content in outputs.items():
        out_path = SVG_DIR / filename
        out_path.write_text(content, encoding="utf-8")
        print(f"[OK] {out_path.relative_to(ROOT)} ({len(content.encode('utf-8')) / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
