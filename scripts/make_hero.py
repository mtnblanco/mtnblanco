# Genera assets/hero-dark.svg y assets/hero-light.svg (banner del README). Uso: python3 scripts/make_hero.py
import sys
THEMES = {
  "dark":  dict(bg="#0f1215", border="#232a31", text="#e9edf1", sub="#9aa6b2", mono="#7d8a96", accent="#f2b84b", card="#f3e9d6", cardline="#c9b99b", grid="#1a2026"),
  "light": dict(bg="#f7f4ee", border="#e4ddd0", text="#1d1c19", sub="#57524a", mono="#7a7368", accent="#b7791f", card="#fffaf0", cardline="#d8cbb2", grid="#ece6da"),
}
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

def hero(name):
    t = THEMES[name]
    grid = "".join(f'<path d="M{x} 0V340" />' for x in range(0, 1200, 40)) + "".join(f'<path d="M0 {y}H1200" />' for y in range(0, 340, 40))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="340" viewBox="0 0 1200 340" role="img" aria-labelledby="t d">
  <title id="t">Martín Blanco</title>
  <desc id="d">Full-stack software engineer, .NET and TypeScript, from La Plata, Argentina. Founder of Chanta, Forestfy and Chivilcoy Solutions.</desc>
  <style>
    .cursor {{ animation: blink 1.1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .cursor {{ animation: none; }} }}
  </style>
  <rect x="1" y="1" width="1198" height="338" rx="18" fill="{t['bg']}" stroke="{t['border']}" stroke-width="2"/>
  <g stroke="{t['grid']}" stroke-width="1" opacity=".9">{grid}</g>
  <rect x="1" y="1" width="1198" height="338" rx="18" fill="none" stroke="{t['border']}" stroke-width="2"/>

  <text x="64" y="92" font-family="{MONO}" font-size="20" fill="{t['mono']}">~/la-plata <tspan fill="{t['accent']}">$</tspan> whoami<tspan class="cursor" fill="{t['accent']}"> ▍</tspan></text>
  <text x="62" y="170" font-family="{SANS}" font-weight="800" font-size="72" letter-spacing="-2.5" fill="{t['text']}">Martín Blanco</text>
  <text x="64" y="216" font-family="{SANS}" font-weight="600" font-size="26" fill="{t['sub']}">Full-stack software engineer, backend-first</text>
  <text x="64" y="262" font-family="{MONO}" font-size="19" fill="{t['mono']}">.NET · TypeScript · Supabase · Solidity</text>
  <text x="64" y="296" font-family="{MONO}" font-size="16" fill="{t['mono']}" opacity=".85">La Plata, Argentina</text>

  <g font-family="{MONO}" font-size="19">
    <text x="820" y="128" fill="{t['mono']}"><tspan fill="{t['accent']}">$</tspan> ls ~/building</text>
    <text x="820" y="170" fill="{t['text']}">chanta/</text>
    <text x="820" y="204" fill="{t['text']}">forestfy/</text>
    <text x="820" y="238" fill="{t['text']}">chivilcoy-solutions/</text>
  </g>
</svg>
'''
import os
os.makedirs("assets", exist_ok=True)
for n in THEMES:
    open(f"assets/hero-{n}.svg", "w", encoding="utf-8").write(hero(n))
print("ok")
