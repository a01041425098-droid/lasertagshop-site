#!/usr/bin/env python3
"""레이저태그샵 — 직접 그린 SVG 일러스트(아이콘) 생성기.
외부 이미지·타사 사진·로고 파일을 전혀 쓰지 않고, 모든 그림을 이 파일의 도형으로만 만든다.
"""
import os, html

# 카테고리별 포인트 색
ACCENT = {
    "equipment": "#5c6b3f",
    "power": "#b26a1f",
    "extension": "#3d6f8e",
    "tactical": "#6b665f",
    "protection": "#3f7a5a",
    "optics": "#a3512f",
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
# ---- 2026-12-29 2차 30종 추가 아이콘 (전부 이 파일의 도형으로만 자체 제작) ----
"radio-pouch": """
<rect x="-54" y="-58" width="108" height="144" rx="12"/>
<path d="M -54 -26 L 54 -26"/>
<path d="M 26 -58 L 26 -104 L 44 -104 L 44 -58"/>
<circle cx="35" cy="-108" r="6"/>
<rect x="-30" y="-6" width="60" height="34" rx="6"/>
<path d="M -18 6 L 18 6 M -18 16 L 18 16"/>
<path d="M -54 58 L -76 58 L -76 78 L -54 78"/>
""",
"mag-pouch": """
<rect x="-90" y="-64" width="84" height="148" rx="10"/>
<rect x="6" y="-64" width="84" height="148" rx="10"/>
<path d="M -90 -24 L -6 -24 M 6 -24 L 90 -24"/>
<path d="M -68 -64 L -68 -86 L -30 -86 L -30 -64"/>
<path d="M 30 -64 L 30 -86 L 68 -86 L 68 -64"/>
<path d="M -48 12 L -48 56 M 48 12 L 48 56"/>
""",
"chest-rig": """
<rect x="-84" y="-40" width="168" height="118" rx="12"/>
<path d="M -84 -40 Q -74 -102 -34 -98 L -26 -64"/>
<path d="M 84 -40 Q 74 -102 34 -98 L 26 -64"/>
<path d="M -84 -2 L 84 -2"/>
<rect x="-68" y="10" width="42" height="52" rx="6"/>
<rect x="-13" y="10" width="42" height="52" rx="6"/>
<rect x="42" y="10" width="26" height="52" rx="6"/>
<path d="M -84 40 L -104 40 M 84 40 L 104 40"/>
""",
"admin-pouch": """
<rect x="-100" y="-54" width="200" height="112" rx="14"/>
<path d="M -100 -24 L 100 -24"/>
<path d="M -64 -44 L 64 -44" stroke-dasharray="8 10"/>
<rect x="-76" y="4" width="62" height="32" rx="5"/>
<path d="M 12 14 L 76 14 M 12 36 L 62 36"/>
""",
"harness": """
<path d="M -56 -92 L -56 44 M 56 -92 L 56 44"/>
<path d="M -56 -92 Q 0 -76 56 -92"/>
<path d="M -56 -34 L 56 -34"/>
<rect x="-100" y="40" width="200" height="30" rx="10"/>
<rect x="-14" y="30" width="28" height="50" rx="5"/>
""",
"waist-bag": """
<rect x="-72" y="-48" width="144" height="100" rx="30"/>
<path d="M -72 -10 L 72 -10"/>
<path d="M -72 0 Q -104 4 -108 26"/>
<path d="M 72 0 Q 104 4 108 26"/>
<path d="M 26 -10 L 26 52"/>
<circle cx="26" cy="20" r="6"/>
""",
"tablet-pouch": """
<rect x="-62" y="-86" width="124" height="172" rx="14"/>
<rect x="-44" y="-66" width="88" height="118" rx="6"/>
<circle cx="0" cy="70" r="5"/>
<path d="M -62 -46 L -80 -46 L -80 30 L -62 30"/>
""",
"mesh-mask": """
<path d="M -78 -34 Q 0 -66 78 -34 L 66 14 Q 0 86 -66 14 Z"/>
<path d="M -44 -22 Q 0 -42 44 -22"/>
<path d="M -58 2 L 58 2" stroke-dasharray="4 10"/>
<path d="M -52 26 L 52 26" stroke-dasharray="4 10"/>
<path d="M -30 50 L 30 50" stroke-dasharray="4 10"/>
<path d="M -78 -34 L -104 -46 M 78 -34 L 104 -46"/>
""",
"knee-pads": """
<path d="M -96 -34 Q -96 -74 -64 -74 Q -32 -74 -32 -34 L -32 38 Q -64 76 -96 38 Z"/>
<path d="M 32 -34 Q 32 -74 64 -74 Q 96 -74 96 -34 L 96 38 Q 64 76 32 38 Z"/>
<path d="M -88 -22 Q -64 -42 -40 -22 M -88 4 Q -64 -16 -40 4"/>
<path d="M 40 -22 Q 64 -42 88 -22 M 40 4 Q 64 -16 88 4"/>
<path d="M -32 18 L 32 18"/>
""",
"elbow-pads": """
<path d="M -48 -72 Q 0 -100 48 -72 L 42 44 Q 0 86 -42 44 Z"/>
<path d="M -40 -34 Q 0 -58 40 -34"/>
<path d="M -30 6 Q 0 -12 30 6"/>
<path d="M -44 -52 L -104 -60 M 44 -52 L 104 -60"/>
<path d="M -42 22 L -104 14 M 42 22 L 104 14"/>
""",
"armband": """
<rect x="-104" y="-36" width="208" height="72" rx="16"/>
<rect x="-24" y="-18" width="48" height="36" rx="6"/>
<path d="M -76 -20 L -76 20 M 76 -20 L 76 20" stroke-dasharray="6 8"/>
""",
"bib": """
<path d="M -74 -72 L -36 -88 L -24 -56 Q 0 -42 24 -56 L 36 -88 L 74 -72 L 88 -30 L 88 82 L -88 82 L -88 -30 Z"/>
<path d="M -88 24 L 88 24 M -88 50 L 88 50" stroke-dasharray="8 12"/>
""",
"towel": """
<rect x="-76" y="-84" width="152" height="150" rx="12"/>
<path d="M -76 -54 L 76 -54 M -76 42 L 76 42"/>
<path d="M 0 -34 Q -16 -10 0 8 Q 16 -10 0 -34 Z"/>
<path d="M -50 66 L -50 92 M -25 66 L -25 92 M 0 66 L 0 92 M 25 66 L 25 92 M 50 66 L 50 92"/>
""",
"cap": """
<path d="M -86 -6 Q -86 -88 0 -88 Q 86 -88 86 -6 Z"/>
<path d="M -98 8 Q 0 -20 98 8 Q 0 44 -98 8 Z"/>
<rect x="-28" y="-60" width="56" height="28" rx="5"/>
""",
"gaiter": """
<path d="M -72 -66 Q 0 -92 72 -66 L 78 58 Q 0 92 -78 58 Z"/>
<path d="M -72 -66 Q 0 -40 72 -66"/>
<path d="M -74 -26 Q 0 -2 74 -26"/>
<path d="M -76 6 Q 0 30 76 6"/>
<path d="M -78 40 Q 0 64 78 40"/>
""",
"hard-case": """
<rect x="-104" y="-52" width="208" height="108" rx="12"/>
<path d="M -104 -18 L 104 -18"/>
<path d="M -30 -52 L -30 -78 L 30 -78 L 30 -52"/>
<rect x="-56" y="-28" width="26" height="20" rx="4"/>
<rect x="30" y="-28" width="26" height="20" rx="4"/>
<path d="M -78 0 L -78 36 M -48 0 L -48 36 M -18 0 L -18 36 M 12 0 L 12 36 M 42 0 L 42 36 M 72 0 L 72 36"/>
""",
"waterproof-case": """
<rect x="-76" y="-72" width="152" height="150" rx="18"/>
<path d="M -76 -32 L 76 -32"/>
<rect x="-22" y="-46" width="44" height="26" rx="6"/>
<path d="M 0 -18 Q -12 0 0 12 Q 12 0 0 -18 Z"/>
<path d="M -56 34 Q -38 16 -20 34 Q -2 52 16 34 Q 34 16 52 34"/>
<path d="M -56 60 Q -38 42 -20 60 Q -2 78 16 60 Q 34 42 52 60"/>
""",
"cone": """
<path d="M 0 -94 L 46 70 L -46 70 Z"/>
<path d="M -27 8 L 27 8 M -36 38 L 36 38"/>
<rect x="-74" y="70" width="148" height="24" rx="6"/>
""",
"line-tape": """
<circle cx="-60" cy="0" r="46"/>
<circle cx="-60" cy="0" r="16"/>
<path d="M -16 -42 L 106 -42 L 106 -4 L -16 -4"/>
<path d="M -6 -23 L 96 -23" stroke-dasharray="8 12"/>
""",
"flag": """
<path d="M -50 92 L -50 -92"/>
<path d="M -50 -90 Q -10 -110 22 -82 Q 54 -56 98 -76 L 98 -16 Q 54 4 22 -20 Q -10 -46 -50 -30 Z"/>
<path d="M -76 92 L -24 92"/>
<circle cx="-50" cy="-96" r="6"/>
""",
"target-stand": """
<circle cx="0" cy="-32" r="52"/>
<circle cx="0" cy="-32" r="30"/>
<circle cx="0" cy="-32" r="8" fill="currentColor"/>
<path d="M 0 20 L 0 64"/>
<path d="M -54 92 L 0 60 L 54 92"/>
""",
"chair": """
<path d="M -46 -90 L -18 0"/>
<path d="M -18 0 L 78 0"/>
<path d="M 78 0 L -34 88"/>
<path d="M -18 0 L 60 88"/>
<path d="M -52 -60 L -32 -64"/>
<path d="M -30 -54 L 46 -44"/>
""",
"cable": """
<rect x="-108" y="-58" width="46" height="30" rx="8"/>
<rect x="62" y="26" width="46" height="30" rx="8"/>
<path d="M -62 -43 C -20 -43 20 41 62 41"/>
<path d="M -88 -50 L -88 -36 M 74 34 L 96 34" stroke-dasharray="3 7"/>
""",
"power-bank": """
<rect x="-62" y="-92" width="124" height="184" rx="22"/>
<path d="M 8 -34 L -14 8 L 6 8 L -6 44 L 22 -2 L 2 -2 Z"/>
<circle cx="-30" cy="66" r="5"/>
<circle cx="-10" cy="66" r="5"/>
<circle cx="10" cy="66" r="5"/>
<circle cx="30" cy="66" r="5"/>
<rect x="-16" y="76" width="32" height="14" rx="5"/>
""",
"charging-dock": """
<rect x="-100" y="26" width="200" height="50" rx="12"/>
<rect x="-92" y="-72" width="40" height="98" rx="7"/>
<rect x="-46" y="-72" width="40" height="98" rx="7"/>
<rect x="0" y="-72" width="40" height="98" rx="7"/>
<rect x="46" y="-72" width="40" height="98" rx="7"/>
<path d="M 20 -32 L 10 -8 L 22 -8 L 14 20 L 34 -12 L 22 -12 Z"/>
<circle cx="-76" cy="51" r="5"/>
<circle cx="-52" cy="51" r="5"/>
<circle cx="-28" cy="51" r="5"/>
""",
"battery-bag": """
<rect x="-72" y="-66" width="144" height="150" rx="18"/>
<path d="M -72 -32 L 72 -32"/>
<rect x="-18" y="-50" width="36" height="14" rx="4"/>
<path d="M 6 -8 L -12 24 L 2 24 L -8 52 L 18 14 L 4 14 Z"/>
<path d="M -72 58 L 72 58" stroke-dasharray="6 10"/>
""",
"power-strip": """
<rect x="-104" y="-36" width="208" height="72" rx="14"/>
<circle cx="-58" cy="0" r="15"/>
<circle cx="0" cy="0" r="15"/>
<circle cx="58" cy="0" r="15"/>
<path d="M -58 -8 L -58 8 M 0 -8 L 0 8 M 58 -8 L 58 8"/>
<path d="M -104 8 C -126 12 -128 58 -96 68"/>
""",
"headlamp": """
<path d="M -106 30 A 106 92 0 0 1 106 30"/>
<path d="M -106 30 L -106 42 M 106 30 L 106 42"/>
<rect x="-40" y="-34" width="80" height="64" rx="12"/>
<circle cx="0" cy="-2" r="16"/>
<path d="M -40 -2 L -74 -2 M -34 -26 L -62 -50 M -34 22 L -62 44"/>
""",
"radio": """
<rect x="-44" y="-44" width="88" height="140" rx="14"/>
<path d="M 10 -44 L 10 -106 L 28 -106 L 28 -44"/>
<circle cx="19" cy="-110" r="5"/>
<rect x="-34" y="-60" width="18" height="16" rx="4"/>
<rect x="-26" y="-20" width="52" height="34" rx="6"/>
<path d="M -14 -8 L 14 -8 M -14 4 L 14 4"/>
<rect x="44" y="-20" width="14" height="36" rx="4"/>
<circle cx="-16" cy="46" r="6"/>
<circle cx="0" cy="46" r="6"/>
<circle cx="16" cy="46" r="6"/>
""",
}

CORNER = 'M 22 46 L 22 22 L 46 22 M 434 22 L 458 22 L 458 46 M 458 314 L 458 338 L 434 338 M 46 338 L 22 338 L 22 314'


def frame(icon: str, accent: str, label: str, seed: int = 0) -> str:
    """480x360 일러스트 한 장(문자열) — 2026-12-29 사람 손질: 종이색 바탕 + 먹색 선, 스탬프·격자·글로우 없음."""
    inner = ICONS[icon]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 360" width="480" height="360" role="img" aria-label="{html.escape(label)} — 연출용 일러스트">
<rect width="480" height="360" fill="#f3f1ec"/>
<rect x="28" y="28" width="34" height="4" fill="{accent}"/>
<g transform="translate(240 180)" fill="none" stroke="#1f1f1f" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round" color="#1f1f1f">{inner}</g>
</svg>'''


def hero_svg() -> str:
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 520" width="560" height="520" role="img" aria-label="레이저태그 조준 표적 연출 일러스트">
<rect width="560" height="520" fill="#efece2"/>
<g fill="none" stroke="#1c1c1c" stroke-linecap="round">
<circle cx="280" cy="260" r="190" stroke-opacity=".18" stroke-width="1.5" stroke-dasharray="4 10"/>
<circle cx="280" cy="260" r="140" stroke-opacity=".45" stroke-width="2"/>
<circle cx="280" cy="260" r="96" stroke-opacity=".7" stroke-width="2.5"/>
<circle cx="280" cy="260" r="52" stroke-width="3"/>
<path d="M 280 40 L 280 112 M 280 408 L 280 480 M 60 260 L 132 260 M 428 260 L 500 260" stroke-width="3"/>
</g>
<circle cx="280" cy="260" r="10" fill="#c2410c"/>
<path d="M 40 470 L 280 260" stroke="#1c1c1c" stroke-width="2" stroke-opacity=".35" stroke-dasharray="2 12" fill="none"/>
<path d="M 520 60 L 280 260" stroke="#c2410c" stroke-width="2.5" stroke-opacity=".8" stroke-dasharray="12 8" fill="none"/>
<circle cx="520" cy="60" r="8" fill="#c2410c"/>
<circle cx="40" cy="470" r="6" fill="none" stroke="#1c1c1c" stroke-width="2" stroke-opacity=".6"/>
</svg>'''


def favicon_svg() -> str:
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="12" fill="#1a1a1a"/>
<circle cx="32" cy="32" r="17" fill="none" stroke="#f4efe6" stroke-width="3"/>
<circle cx="32" cy="32" r="7" fill="none" stroke="#f4efe6" stroke-width="3"/>
<circle cx="32" cy="32" r="2.6" fill="#e8590c"/>
<path d="M 32 6 L 32 16 M 32 48 L 32 58 M 6 32 L 16 32 M 48 32 L 58 32" stroke="#f4efe6" stroke-width="3" stroke-linecap="round"/>
</svg>'''


def write_all(site_root: str, products: list, categories: list) -> None:
    img = os.path.join(site_root, "assets", "img")
    os.makedirs(os.path.join(img, "p"), exist_ok=True)
    os.makedirs(os.path.join(img, "cat"), exist_ok=True)
    cat_acc = {c["slug"]: ACCENT[c["slug"]] for c in categories}
    for i, p in enumerate(products):
        if p.get("art") not in ICONS:
            continue  # 흰 배경 실사풍 대표 사진(webp)만 있는 품목은 SVG 대체본을 만들지 않는다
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
