#!/usr/bin/env python3
"""레이저태그샵 — 직접 그린 SVG 일러스트(아이콘) 생성기.
외부 이미지·타사 사진·로고 파일을 전혀 쓰지 않고, 모든 그림을 이 파일의 도형으로만 만든다.
"""
import os, html

# 카테고리별 포인트 색
ACCENT = {
    "equipment": "#cdf34a",
    "power": "#ffb648",
    "extension": "#5ad2ff",
    "tactical": "#a9c0d4",
    "protection": "#7bf0b9",
    "optics": "#ff8a5c",
}

# 아이콘: (0,0) 중심, 대략 ±110 x ±95 안쪽. stroke 는 상위 <g>에서 지정.
ICONS = {
"brx-rifle": """
<rect x="-106" y="-26" width="148" height="52" rx="16"/>
<rect x="42" y="-13" width="46" height="26" rx="8"/>
<circle cx="96" cy="0" r="15"/>
<circle cx="96" cy="0" r="5"/>
<path d="M -106 -12 L -130 -20 L -130 20 L -106 12"/>
<path d="M -54 26 L -46 62 L -14 62 L -18 26"/>
<path d="M 0 4 L 30 4"/>
<circle cx="24" cy="-11" r="6"/>
<path d="M -82 -26 L -82 -38 M -62 -26 L -62 -38 M -42 -26 L -42 -38"/>
""",
"vest": """
<path d="M -66 -82 L -30 -94 L -30 -58 L 30 -58 L 30 -94 L 66 -82 L 86 -44 L 86 86 L -86 86 L -86 -44 Z"/>
<path d="M -58 8 L 58 8 M -58 34 L 58 34 M -58 60 L 58 60"/>
<path d="M 0 -58 L 0 86"/>
<circle cx="0" cy="-26" r="7"/>
""",
"headband": """
<path d="M -94 34 A 94 94 0 0 1 94 34"/>
<path d="M -62 34 A 62 62 0 0 1 62 34"/>
<rect x="52" y="-18" width="42" height="34" rx="8"/>
<circle cx="73" cy="24" r="5"/>
<path d="M -94 34 L -114 34 M 94 34 L 114 34"/>
""",
"marker": """
<path d="M 0 84 L 0 12"/>
<path d="M -36 86 L 36 86"/>
<circle cx="0" cy="-26" r="36"/>
<circle cx="0" cy="-26" r="10"/>
<path d="M -60 -60 L -76 -76 M 60 -60 L 76 -76 M 0 -74 L 0 -94"/>
""",
"battery": """
<rect x="-46" y="-68" width="92" height="144" rx="16"/>
<rect x="-20" y="-88" width="40" height="20" rx="6"/>
<path d="M 4 -36 L -16 6 L 4 6 L -4 44 L 20 -2 L 0 -2 Z"/>
""",
"grip": """
<rect x="-52" y="-74" width="104" height="148" rx="34"/>
<path d="M -40 -40 L 40 -16 M -40 2 L 40 26 M -40 44 L 40 68"/>
""",
"barrel-tip": """
<rect x="-34" y="-96" width="68" height="22" rx="6"/>
<path d="M -34 -74 L 34 -74 L 52 74 L -52 74 Z"/>
<path d="M -44 16 L 44 16"/>
""",
"qr": """
<circle cx="0" cy="0" r="88" stroke-dasharray="10 10"/>
<rect x="-54" y="-54" width="40" height="40" rx="4"/>
<rect x="14" y="-54" width="40" height="40" rx="4"/>
<rect x="-54" y="14" width="40" height="40" rx="4"/>
<rect x="14" y="14" width="18" height="18" rx="3"/>
<rect x="38" y="34" width="16" height="16" rx="3"/>
<circle cx="-34" cy="-34" r="6"/>
<circle cx="34" cy="-34" r="6"/>
<circle cx="-34" cy="34" r="6"/>
""",
"smart-grenade": """
<circle cx="0" cy="12" r="68"/>
<path d="M -68 12 L 68 12 M 0 -56 L 0 80 M -48 -36 L 48 60 M 48 -36 L -48 60"/>
<rect x="-24" y="-88" width="48" height="22" rx="6"/>
<path d="M 0 -88 L 0 -102"/>
<circle cx="40" cy="-84" r="11"/>
<path d="M 48 -76 L 70 -54"/>
""",
"red-dot": """
<rect x="-98" y="-58" width="174" height="84" rx="16"/>
<circle cx="26" cy="-16" r="29"/>
<path d="M 26 -45 L 26 -16 L 46 -16"/>
<circle cx="26" cy="-16" r="4"/>
<rect x="-58" y="26" width="70" height="24" rx="6"/>
<path d="M -76 50 L -76 70 M -22 50 L -22 70"/>
<circle cx="-76" cy="-16" r="9"/>
""",
"phone-bracket": """
<rect x="-40" y="-92" width="80" height="152" rx="14"/>
<path d="M -40 -56 L -68 -56 L -68 34 L -40 34"/>
<path d="M 40 -56 L 68 -56 L 68 34 L 40 34"/>
<path d="M 0 60 L 0 74"/>
<circle cx="0" cy="86" r="13"/>
<path d="M -20 -76 L 20 -76"/>
""",
"pouch": """
<rect x="-58" y="-62" width="116" height="144" rx="14"/>
<path d="M -58 -20 L 58 -20"/>
<rect x="-14" y="-36" width="28" height="24" rx="5"/>
<path d="M -36 28 L 36 28 M -36 56 L 36 56"/>
<path d="M -26 -62 L -26 -78 L 26 -78 L 26 -62"/>
""",
"dump-pouch": """
<path d="M -70 -38 Q 0 -80 70 -38 L 60 78 L -60 78 Z"/>
<path d="M -70 -38 Q 0 -74 70 -38"/>
<path d="M -36 12 L 36 12 M -32 44 L 32 44"/>
""",
"bottle-pouch": """
<rect x="-44" y="-70" width="88" height="140" rx="20"/>
<rect x="-24" y="-94" width="48" height="24" rx="8"/>
<path d="M -44 -10 L 44 -10 M -44 32 L 44 32"/>
""",
"utility-pouch": """
<rect x="-84" y="-56" width="168" height="118" rx="14"/>
<path d="M -84 -18 L 84 -18 M -84 -24 L 84 -24"/>
<rect x="-58" y="8" width="52" height="30" rx="6"/>
<path d="M 10 12 L 58 12 M 10 34 L 58 34"/>
""",
"belt": """
<path d="M -112 -12 Q 0 22 112 -12 L 112 24 Q 0 58 -112 24 Z"/>
<rect x="-26" y="-28" width="52" height="62" rx="8"/>
<path d="M -90 -6 L -90 32 M 90 -6 L 90 32"/>
""",
"cobra-belt": """
<path d="M -112 -12 Q 0 22 112 -12 L 112 24 Q 0 58 -112 24 Z"/>
<rect x="-42" y="-30" width="84" height="66" rx="10"/>
<path d="M -28 6 L 0 -16 L 28 6 M -28 14 L 0 36 L 28 14"/>
""",
"holster": """
<path d="M -34 -72 L 44 -72 L 44 32 L 14 84 L -34 84 Z"/>
<rect x="-70" y="-68" width="34" height="54" rx="6"/>
<circle cx="8" cy="-30" r="6"/>
<path d="M -16 -2 L 28 -2"/>
""",
"leg-holster": """
<path d="M -26 -36 L 36 -36 L 36 46 L 8 84 L -26 84 Z"/>
<path d="M -92 -12 L 36 -12 M -92 56 L 30 56"/>
<path d="M -70 -92 L -70 -12 M -70 -92 L -70 56"/>
""",
"sling": """
<path d="M -96 -58 C -34 12, 34 -70, 96 22"/>
<rect x="-108" y="-72" width="26" height="26" rx="4"/>
<rect x="82" y="10" width="26" height="26" rx="4"/>
<path d="M 8 -26 L 44 -36 L 44 4 L 8 -6 Z"/>
""",
"backpack": """
<rect x="-68" y="-58" width="136" height="164" rx="30"/>
<path d="M -22 -58 Q 0 -90 22 -58"/>
<rect x="-40" y="6" width="80" height="62" rx="14"/>
<path d="M -68 -18 Q -98 12 -68 42 M 68 -18 Q 98 12 68 42"/>
""",
"goggles": """
<circle cx="-46" cy="0" r="34"/>
<circle cx="46" cy="0" r="34"/>
<path d="M -12 0 L 12 0"/>
<path d="M -80 0 L -112 0 M 80 0 L 112 0"/>
<path d="M -44 -48 L 44 -48"/>
""",
"mask": """
<path d="M -76 -28 Q 0 -78 76 -28 L 62 24 Q 0 84 -62 24 Z"/>
<path d="M -48 -10 L -30 -10 M 30 -10 L 48 -10"/>
<path d="M -28 32 L 28 32"/>
<path d="M -76 -28 L -104 -40 M 76 -28 L 104 -40"/>
""",
"gloves": """
<path d="M -40 80 L -40 -20 Q -40 -86 0 -86 Q 40 -86 40 -20 L 40 80 Z"/>
<path d="M -14 -86 L -14 -42 M 12 -86 L 12 -48"/>
<path d="M -40 12 L -74 -6 L -64 -28 L -40 -16"/>
<path d="M -40 50 L 40 50"/>
""",
"patch": """
<path d="M 0 -86 L 74 -58 L 74 16 Q 74 58 0 90 Q -74 58 -74 16 L -74 -58 Z"/>
<circle cx="0" cy="2" r="30"/>
<path d="M 0 -32 L 0 36 M -34 2 L 34 2"/>
""",
"med-pouch": """
<rect x="-62" y="-54" width="124" height="130" rx="16"/>
<path d="M -62 -14 L 62 -14"/>
<path d="M 0 12 L 0 60 M -22 36 L 22 36"/>
""",
"peq-case": """
<rect x="-100" y="-44" width="200" height="88" rx="12"/>
<circle cx="-56" cy="0" r="24"/>
<circle cx="-56" cy="0" r="7"/>
<rect x="44" y="-18" width="34" height="36" rx="6"/>
<path d="M -88 44 L -88 62 M 88 44 L 88 62"/>
<path d="M 16 -44 L 16 -66 M 36 -44 L 36 -58"/>
""",
"rail-cover": """
<rect x="-112" y="-24" width="224" height="48" rx="10"/>
<path d="M -84 -24 L -84 -36 L -64 -36 L -64 -24 M -24 -24 L -24 -36 L -4 -36 L -4 -24 M 36 -24 L 36 -36 L 56 -36 L 56 -24"/>
<path d="M -84 24 L -84 36 L -64 36 L -64 24 M -24 24 L -24 36 L -4 36 L -4 24 M 36 24 L 36 36 L 56 36 L 56 24"/>
<path d="M -94 0 L 94 0" stroke-dasharray="2 12"/>
""",
"target": """
<circle cx="0" cy="0" r="84"/>
<circle cx="0" cy="0" r="56"/>
<circle cx="0" cy="0" r="28"/>
<circle cx="0" cy="0" r="5" fill="currentColor"/>
""",
}

CORNER = 'M 22 46 L 22 22 L 46 22 M 434 22 L 458 22 L 458 46 M 458 314 L 458 338 L 434 338 M 46 338 L 22 338 L 22 314'


def frame(icon: str, accent: str, label: str, seed: int = 0) -> str:
    """480x360 일러스트 한 장(문자열)."""
    inner = ICONS[icon]
    # 장식 원 위치를 상품마다 살짝 다르게
    dx = ((seed * 37) % 60) - 30
    dy = ((seed * 53) % 40) - 20
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 360" width="480" height="360" role="img" aria-label="{html.escape(label)} — 연출용 일러스트">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#151d24"/><stop offset=".55" stop-color="#0d1318"/><stop offset="1" stop-color="#080b0e"/></linearGradient>
<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M 24 0 L 0 0 0 24" fill="none" stroke="#ffffff" stroke-opacity=".055" stroke-width="1"/></pattern>
<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{accent}" stop-opacity=".22"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
</defs>
<rect width="480" height="360" fill="url(#bg)"/>
<rect width="480" height="360" fill="url(#grid)"/>
<circle cx="{240+dx}" cy="{172+dy}" r="150" fill="url(#glow)"/>
<circle cx="240" cy="172" r="118" fill="none" stroke="{accent}" stroke-opacity=".28" stroke-width="1.5" stroke-dasharray="3 9"/>
<path d="{CORNER}" fill="none" stroke="{accent}" stroke-width="3" stroke-linecap="square"/>
<text x="34" y="44" fill="{accent}" fill-opacity=".8" font-family="ui-monospace, Menlo, Consolas, monospace" font-size="11" letter-spacing="2">LTS · ART / {label[:2].upper() if label else "LT"}</text>
<text x="446" y="44" text-anchor="end" fill="#ffffff" fill-opacity=".32" font-family="ui-monospace, Menlo, Consolas, monospace" font-size="11" letter-spacing="1.5">PREVIEW 2026.12</text>
<g transform="translate(240 172)" fill="none" stroke="{accent}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" color="{accent}">{inner}</g>
<path d="M 240 318 L 252 318 M 246 312 L 246 324" stroke="{accent}" stroke-opacity=".5" stroke-width="2"/>
</svg>'''


def hero_svg() -> str:
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 520" width="560" height="520" role="img" aria-label="레이저태그 조준 표적 연출 일러스트">
<defs>
<pattern id="hgrid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M 28 0 L 0 0 0 28" fill="none" stroke="#ffffff" stroke-opacity=".07" stroke-width="1"/></pattern>
<radialGradient id="hglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#cdf34a" stop-opacity=".28"/><stop offset="1" stop-color="#cdf34a" stop-opacity="0"/></radialGradient>
</defs>
<rect width="560" height="520" fill="url(#hgrid)"/>
<circle cx="300" cy="250" r="230" fill="url(#hglow)"/>
<g fill="none" stroke="#cdf34a" stroke-linecap="round">
<circle cx="300" cy="250" r="196" stroke-opacity=".28" stroke-width="1.5" stroke-dasharray="4 10"/>
<circle cx="300" cy="250" r="150" stroke-opacity=".5" stroke-width="2"/>
<circle cx="300" cy="250" r="104" stroke-opacity=".75" stroke-width="2.5"/>
<circle cx="300" cy="250" r="56" stroke-width="3"/>
<path d="M 300 18 L 300 98 M 300 402 L 300 482 M 68 250 L 148 250 M 452 250 L 532 250" stroke-width="3"/>
<path d="M 300 250 L 300 250" />
</g>
<circle cx="300" cy="250" r="12" fill="#cdf34a"/>
<circle cx="300" cy="250" r="26" fill="none" stroke="#cdf34a" stroke-width="2" stroke-opacity=".6"/>
<path d="M 40 470 L 300 250" stroke="#cdf34a" stroke-width="2.5" stroke-opacity=".55" stroke-dasharray="2 12" fill="none"/>
<path d="M 520 60 L 300 250" stroke="#ff5a1f" stroke-width="2.5" stroke-opacity=".7" stroke-dasharray="14 8" fill="none"/>
<circle cx="520" cy="60" r="9" fill="#ff5a1f"/>
<circle cx="40" cy="470" r="7" fill="none" stroke="#cdf34a" stroke-width="2.5"/>
<g fill="none" stroke="#ffffff" stroke-opacity=".25" stroke-width="1.5">
<path d="M 20 40 L 20 20 L 40 20 M 520 20 L 540 20 L 540 40 M 540 480 L 540 500 L 520 500 M 40 500 L 20 500 L 20 480"/>
</g>
<text x="530" y="40" text-anchor="end" fill="#cdf34a" font-family="ui-monospace, Menlo, Consolas, monospace" font-size="12" letter-spacing="2">TAG · 01</text>
</svg>'''


def favicon_svg() -> str:
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="14" fill="#101418"/>
<circle cx="32" cy="32" r="17" fill="none" stroke="#cdf34a" stroke-width="3"/>
<circle cx="32" cy="32" r="7" fill="none" stroke="#cdf34a" stroke-width="3"/>
<circle cx="32" cy="32" r="2.6" fill="#cdf34a"/>
<path d="M 32 6 L 32 16 M 32 48 L 32 58 M 6 32 L 16 32 M 48 32 L 58 32" stroke="#cdf34a" stroke-width="3" stroke-linecap="round"/>
</svg>'''


def write_all(site_root: str, products: list, categories: list) -> None:
    img = os.path.join(site_root, "assets", "img")
    os.makedirs(os.path.join(img, "p"), exist_ok=True)
    os.makedirs(os.path.join(img, "cat"), exist_ok=True)
    cat_acc = {c["slug"]: ACCENT[c["slug"]] for c in categories}
    for i, p in enumerate(products):
        accent = cat_acc[p["cat"]]
        svg = frame(p["art"], accent, p["name"], seed=i + 1)
        with open(os.path.join(img, "p", p["slug"] + ".svg"), "w", encoding="utf-8") as f:
            f.write(svg)
    for c in categories:
        svg = frame(c["art"], cat_acc[c["slug"]], c["name"], seed=7)
        with open(os.path.join(img, "cat", c["slug"] + ".svg"), "w", encoding="utf-8") as f:
            f.write(svg)
    with open(os.path.join(img, "hero.svg"), "w", encoding="utf-8") as f:
        f.write(hero_svg())
    with open(os.path.join(img, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(favicon_svg())


if __name__ == "__main__":
    import json, sys
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data = json.load(open(os.path.join(root, "data", "products.json"), encoding="utf-8"))
    write_all(root, data["products"], data["categories"])
    print("art written:", len(data["products"]), "product arts +", len(data["categories"]), "category arts")
