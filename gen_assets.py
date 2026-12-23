#!/usr/bin/env python3
"""Generate the custom SVG assets for the GitHub profile README."""
import html
from pathlib import Path

OUT = Path(__file__).parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)

FONT = "'JetBrains Mono','SFMono-Regular',ui-monospace,Menlo,Consolas,monospace"
SANS = "'Inter','Segoe UI',Helvetica,Arial,sans-serif"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- hero
def hero() -> str:
    w, h = 1200, 300
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="RilFinn">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#07060f"/>
      <stop offset="0.55" stop-color="#0f0c24"/>
      <stop offset="1" stop-color="#1a1040"/>
    </linearGradient>
    <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#f5f3ff"/>
      <stop offset="0.5" stop-color="#c4b5fd"/>
      <stop offset="1" stop-color="#67e8f9"/>
    </linearGradient>
    <radialGradient id="glow1" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#7c3aed" stop-opacity="0.55"/>
      <stop offset="1" stop-color="#7c3aed" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#22d3ee" stop-opacity="0.35"/>
      <stop offset="1" stop-color="#22d3ee" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity="0.045" stroke-width="1"/>
    </pattern>
    <filter id="soft" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="6"/>
    </filter>
  </defs>

  <rect width="{w}" height="{h}" rx="18" fill="url(#bg)"/>
  <rect width="{w}" height="{h}" rx="18" fill="url(#grid)"/>
  <ellipse cx="980" cy="40" rx="330" ry="220" fill="url(#glow1)"/>
  <ellipse cx="140" cy="300" rx="280" ry="200" fill="url(#glow2)"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="17.5" fill="none" stroke="#a78bfa" stroke-opacity="0.28"/>

  <!-- small stars -->
  <g fill="#e9d5ff">
    <circle cx="150" cy="70" r="1.6" opacity="0.8"/>
    <circle cx="305" cy="48" r="1.2" opacity="0.5"/>
    <circle cx="1080" cy="196" r="1.5" opacity="0.7"/>
    <circle cx="905" cy="60" r="1.1" opacity="0.6"/>
    <circle cx="720" cy="40" r="1.3" opacity="0.4"/>
    <circle cx="200" cy="232" r="1.1" opacity="0.5"/>
  </g>

  <!-- crescent -->
  <g transform="translate(1064 62) rotate(-18)">
    <circle r="26" fill="#fde68a" opacity="0.92"/>
    <circle cx="11" cy="-8" r="23" fill="#0f0c24"/>
  </g>

  <text x="80" y="86" font-family="{FONT}" font-size="15" letter-spacing="4" fill="#a78bfa" opacity="0.9">// HELLO, I AM</text>

  <text x="76" y="178" font-family="{SANS}" font-size="92" font-weight="800" fill="url(#name)" letter-spacing="-2">RilFinn</text>
  <text x="78" y="186" font-family="{SANS}" font-size="92" font-weight="800" fill="#7c3aed" opacity="0.35" filter="url(#soft)" letter-spacing="-2">RilFinn</text>

  <text x="80" y="232" font-family="{SANS}" font-size="21" fill="#e2e8f0" opacity="0.92">I ask nicely. Things appear.</text>
  <text x="80" y="264" font-family="{FONT}" font-size="14" fill="#94a3b8">no code was written by these hands — and yet, here we are</text>
</svg>
'''


# ---------------------------------------------------------------- project cards
CARD_W, CARD_H = 1200, 176


def card(idx: str, title: str, desc: str, chips: list[str], accent: str, accent2: str, icon: str) -> str:
    chip_w = [26 + int(len(c) * 8.2) + 16 for c in chips]
    cx = 260
    chips_svg = []
    for c, cw in zip(chips, chip_w):
        chips_svg.append(
            f'<rect x="{cx}" y="114" width="{cw}" height="28" rx="14" fill="#ffffff" fill-opacity="0.05" stroke="#ffffff" stroke-opacity="0.12"/>'
            f'<text x="{cx + cw/2}" y="133" text-anchor="middle" font-family="{FONT}" font-size="12.5" fill="#cbd5e1">{esc(c)}</text>'
        )
        cx += cw + 10

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{CARD_W}" height="{CARD_H}" viewBox="0 0 {CARD_W} {CARD_H}" role="img" aria-label="{esc(title)}">
  <defs>
    <linearGradient id="cardbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b0a18"/>
      <stop offset="1" stop-color="#12102a"/>
    </linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{accent}"/>
      <stop offset="1" stop-color="{accent2}"/>
    </linearGradient>
    <radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{accent}" stop-opacity="0.28"/>
      <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect x="1" y="1" width="{CARD_W-2}" height="{CARD_H-2}" rx="18" fill="url(#cardbg)"/>
  <ellipse cx="1050" cy="20" rx="260" ry="140" fill="url(#halo)"/>
  <rect x="1" y="1" width="{CARD_W-2}" height="{CARD_H-2}" rx="18" fill="none" stroke="#ffffff" stroke-opacity="0.09"/>
  <rect x="1" y="18" width="5" height="{CARD_H-36}" rx="2.5" fill="url(#edge)"/>

  <!-- index -->
  <text x="44" y="92" font-family="{FONT}" font-size="38" font-weight="700" fill="{accent}" opacity="0.72">{idx}</text>
  <text x="44" y="118" font-family="{FONT}" font-size="11" letter-spacing="2" fill="#64748b">PROJECT</text>

  <!-- icon -->
  <g transform="translate(150 112)">
    <rect x="-30" y="-30" width="60" height="60" rx="16" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-opacity="0.45"/>
    <g transform="translate(0 0)" fill="none" stroke="{accent2}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
      {icon}
    </g>
  </g>

  <text x="260" y="72" font-family="{SANS}" font-size="30" font-weight="700" fill="#f8fafc">{esc(title)}</text>
  <text x="260" y="99" font-family="{SANS}" font-size="15.5" fill="#94a3b8">{esc(desc)}</text>
  {''.join(chips_svg)}

  <rect x="{CARD_W - 152}" y="104" width="112" height="36" rx="18" fill="{accent}" fill-opacity="0.13" stroke="{accent}" stroke-opacity="0.55"/>
  <text x="{CARD_W - 70}" y="127" text-anchor="end" font-family="{FONT}" font-size="14" fill="#e2e8f0">open</text>
  <text x="{CARD_W - 46}" y="127" text-anchor="end" font-family="{FONT}" font-size="14" fill="{accent2}">→</text>
</svg>
'''


CARDS = {
    "project-warehouse.svg": dict(
        idx="01",
        title="Warehouse SN Scanner",
        desc="Scanner for warehouse serial numbers — Android app + PWA. I wanted it, so I asked.",
        chips=["Java", "Android", "PWA", "in use"],
        href="https://github.com/arilcihuyy/warehouse-sn-scanner",
        accent="#a78bfa", accent2="#67e8f9",
        # barcode / scan glyph
        icon='<path d="M-16 -14v-6h7"/><path d="M16 -14v-6h-7"/><path d="M-16 14v6h7"/><path d="M16 14v6h-7"/><path d="M-6 -12v10"/><path d="M-2 -12v10"/><path d="M2 -12v10"/><path d="M6 -12v10"/><path d="M-9 10h18"/>',
    ),
    "project-columbina.svg": dict(
        idx="02",
        title="Columbina Bot",
        desc="A quiet WhatsApp bot that makes stickers, keeps me company, and never complains.",
        chips=["JavaScript", "Baileys", "stickers", "always on"],
        href="https://github.com/arilcihuyy/columbina-bot",
        accent="#c084fc", accent2="#f0abfc",
        # chat bubble glyph
        icon='<path d="M-15 -11h30a4 4 0 0 1 4 4v13a4 4 0 0 1-4 4h-15l-9 7v-7h-6a4 4 0 0 1-4-4v-13a4 4 0 0 1 4-4z"/><path d="M-8 -2h16"/><path d="M-8 5h10"/>',
    ),
    "project-site.svg": dict(
        idx="03",
        title="arilcihuyy.github.io",
        desc="A small landing page for the things above. Quiet, dark, nothing extra.",
        chips=["HTML", "landing page", "asset links"],
        href="https://github.com/arilcihuyy/arilcihuyy.github.io",
        accent="#22d3ee", accent2="#a5f3fc",
        # globe glyph
        icon='<circle cx="0" cy="0" r="17"/><path d="M-17 0h34"/><path d="M0 -17c6 5 6 29 0 34"/><path d="M0 17c-6 -5 -6 -29 0 -34"/><path d="M-14 -8h28"/><path d="M-14 8h28"/>',
    ),
}

if __name__ == "__main__":
    (OUT / "hero.svg").write_text(hero())
    for name, kw in CARDS.items():
        kw = {k: v for k, v in kw.items() if k != "href"}
        (OUT / name).write_text(card(**kw))
    print("written:", sorted(p.name for p in OUT.glob("*.svg")))
