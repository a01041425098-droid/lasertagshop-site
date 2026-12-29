#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""레이저태그샵 정적 사이트 빌더 — data/products.json + tools/guides_content.py → HTML·sitemap·llms."""
import json, os, html, urllib.parse, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from guides_content import GUIDES  # noqa: E402
import art  # noqa: E402

BASE = "https://a01041425098-droid.github.io/lasertagshop-site/"
DATE = "2026-12-29"
SITE_NAME = "레이저태그샵"
COMPANY = "주식회사 세보에너지"
ADDR = "대전광역시 대덕구 벚꽃길 116-1"
TEL = "1522-1506"
EMAIL = "a01041425098@gmail.com"
DESC_NOTE = "이미지는 연출용·실제 상품과 다를 수 있음"

DATA = json.load(open(os.path.join(ROOT, "data", "products.json"), encoding="utf-8"))
CATS = DATA["categories"]
CAT = {c["slug"]: c for c in CATS}
BRANDS = DATA["brands"]
PRODUCTS = DATA["products"]
BY = {p["slug"]: p for p in PRODUCTS}
GUIDE = {g["slug"]: g for g in GUIDES}
CAT_GUIDE = {
    "equipment": "daejeon-laser-tag-guide",
    "power": "laser-tag-battery-consumables",
    "extension": "laser-tag-smart-grenade-price",
    "tactical": "laser-tag-vest-pouch",
    "protection": "laser-tag-colorpart-rule",
    "optics": "laser-tag-colorpart-rule",
}

ARENAS = [
    {"name": "오월드점", "city": "대전", "en": "O-World", "bd": "야외 · 최대 60명",
     "adr": "대전 중구 사정공원로 70, 오월드 내 플라워랜드",
     "dl": [("규모", "야외 약 300~450평 · 최대 60명"), ("운영", "예약제(전일 예약) · 우천 미운영"),
            ("요금", "3시간 패스 평일 35,000원 · 주말 45,000원"), ("안내", "오월드 입장권 별도")]},
    {"name": "은행점", "city": "대전", "en": "Eunhaeng", "bd": "실내 · 최대 24명",
     "adr": "대전 중구 대종로480번길 7, 3층",
     "dl": [("규모", "실내 약 100평 · 최대 24명"), ("운영", "월~금 13:00~22:00 · 토 11:00~22:00 · 일 11:00~21:00"),
            ("요금", "2게임 15,000원 · 3게임 21,000원 · 4게임 25,000원")]},
    {"name": "광안점", "city": "부산", "en": "Gwang-an", "bd": "실내 · 최대 24명",
     "adr": "부산 수영구 광안해변로 269, 지하 1층",
     "dl": [("규모", "실내 약 100평 · 최대 24명"), ("운영", "월~금 13:00~22:00 · 토 11:00~23:00 · 일 11:00~21:00"),
            ("요금", "3시간 패스 평일 40,000원 · 주말 50,000원")]},
    {"name": "서면점", "city": "부산", "en": "Seomyeon", "bd": "실내 · 최대 36명",
     "adr": "부산 부산진구 중앙대로692번길 39, 2층",
     "dl": [("규모", "실내 · 최대 36명"), ("운영", "월~금 13:00~22:00 · 토 11:00~23:00 · 일 11:00~21:00"),
            ("요금", "2게임 15,000원 · 3게임 21,000원 · 4게임 25,000원"), ("위치", "서면역 인근 · 2025년 오픈")]},
]

BUNDLES = [
    {"k": "BUNDLE 01", "name": "첫 장비 번들", "for": "처음 경기장을 차리는 경우",
     "items": ["BRX 태그 소총", "BRX 충전 배터리", "QR 코드·리스폰 세트", "그립 커버 · 배럴팁 커버"],
     "note": "구성과 수량은 견적 시 조정합니다."},
    {"k": "BUNDLE 02", "name": "경기장 운영 번들", "for": "기존 경기장의 소모품 보충",
     "items": ["BRX 충전 배터리 (예비)", "그립 커버 · 배럴팁 커버", "QR 코드·리스폰 세트", "거점 마커 (비콘)"],
     "note": "경기장 규모(동시 수용 인원)에 맞춰 수량을 잡습니다."},
    {"k": "BUNDLE 03", "name": "단체·행사 동반 번들", "for": "출장·행사 운영",
     "items": ["출장 3시간 기본 세트 (총 20정 · 스탭 2인 · 장애물 · 음향)", "예비 배터리", "커버 여분", "스마트 수류탄 (선택)"],
     "note": "행사 장소·인원·시간에 맞춰 견적을 안내합니다."},
]

PROGRAMS = [
    {"for": "BIRTHDAY · 생일", "name": "생일·키즈 모임", "desc": "실내 경기장에서 2~4게임 코스로 진행합니다. 인원에 맞춰 팀을 나눕니다.", "meta": "은행점·광안점·서면점 (최대 24~36명)"},
    {"for": "SCHOOL · 학교·단체", "name": "학교·단체", "desc": "늘봄·방과후·체험학습·수련회. 직영 매장 또는 체육관·강당 출장, 학사 일정에 맞춘 회차형 운영.", "meta": "출장 20인 동시 · 1시간 최대 80명"},
    {"for": "WORKSHOP · 기업", "name": "기업 워크숍·팀빌딩", "desc": "20~40명 단위 팀 대항전. 장비·스탭·음향까지 갖춘 출장 세트로 진행합니다.", "meta": "출장 세트 · 스탭 2인"},
    {"for": "FESTIVAL · 지자체", "name": "지자체 축제·체험존", "desc": "하루 300명 이상 규모의 회전 운영 경험이 있습니다. 체험존 구성은 현장 조건에 맞춰 상담합니다.", "meta": "회전 운영 · 현장 상담"},
]

PHOTO_SLOTS = [
    ("gallery-01-oworld-team.webp", "대전 오월드점 · 야외 단체전"),
    ("gallery-02-eunhaeng-indoor.webp", "대전 은행점 · 실내 경기"),
    ("gallery-03-workshop.webp", "기업 워크숍 · 팀빌딩"),
    ("gallery-04-birthday.webp", "생일파티 · 키즈 모임"),
    ("gallery-05-festival.webp", "지자체 축제 체험존"),
    ("gallery-06-outreach.webp", "학교 출장 수업"),
]
HERO_SLOT = ("hero-arena.webp", "대전 오월드점 야외 경기장 단체전", "1600×900")

HOME_FAQ = [
    ("가격이 왜 ‘가격 문의’로 되어 있나요?",
     "원천사 공급 단가와 국내 관세·부가세·배송비를 확인한 뒤에만 판매가를 표시합니다. 확인 전 숫자는 적지 않습니다. 상품 페이지의 ‘이메일로 가격 문의’나 1522-1506으로 품목·수량을 보내주시면 확인 후 회신드립니다."),
    ("지금 주문할 수 있나요?",
     "이 화면은 비공개 미리보기입니다. 상품과 가격이 확정되면 주문 기능을 엽니다."),
    ("레이저태그 액세서리는 합법인가요?",
     "총포 모양·발사체가 없는 배터리·파우치·케이스·패치 등은 총포·도검·화약류에 해당하지 않습니다. 에어소프트건은 컬러파트가 있는 완구형만, 레이저 조준기는 1·2급 KC 안전확인 제품만 취급합니다. 모의총포·도검·전자충격기·분사기는 취급하지 않습니다."),
    ("레이저태그샵과 레이저태그스포츠는 어떤 관계인가요?",
     "둘 다 주식회사 세보에너지가 운영합니다. 레이저태그스포츠(lasertag.kr)는 직영 경기장 4곳과 출장·장비 상담을, 레이저태그샵은 레이저태그 전용 장비·액세서리 판매를 맡습니다."),
    ("단체·경기장 공동구매가 되나요?",
     "네. 10개 단위 공동구매와 파트너 경기장 도매, 브랜드사 입점 문의를 받습니다. 공동구매·도매·입점 문의 페이지에서 내용을 보내주세요."),
    ("배송·교환 규정은 어떻게 되나요?",
     "오픈 전 확정 예정입니다. 확정되는 대로 이 사이트에 공지합니다."),
]

SAFETY_FAQ = [
    ("레이저태그 액세서리는 온라인에서 팔아도 되나요?",
     "총포 모양·발사체가 없는 파우치·조끼·벨트·케이스·배터리·패치·커버는 총포·도검·화약류에 해당하지 않아 판매할 수 있습니다. 조끼를 방탄·방검처럼 광고·표시하면 안 됩니다."),
    ("에어소프트건은 어떤 기준을 통과해야 하나요?",
     "컬러파트가 붙은 완구형으로 발사체 지름 5.7mm 이상, 무게 0.2g 이하, 운동에너지 0.02kgf·m 이하, 앞부분 둥근 형태, 90dB 이하, 가연성 불꽃 없음을 모두 만족해야 합니다."),
    ("레이저포인터·조준기는요?",
     "전기생활용품안전법상 휴대용 레이저용품 KC 안전확인을 받은 1급 또는 2급(약 1mW 이하)만 판매할 수 있습니다. 3R·3B급은 판매하지 않습니다."),
    ("모의총포를 팔면 어떻게 되나요?",
     "총포화약법 제11조 위반으로 2년 이하의 징역 또는 500만 원 이하의 벌금에 처해질 수 있어 취급하지 않습니다."),
]

# ----------------------------------------------------------------------------- helpers
def e(s):
    return html.escape(str(s), quote=True)


def u(depth, path):
    return ("../" if depth else "") + path


def q(s):
    return urllib.parse.quote(str(s), safe="")


def mailto(subject, body):
    return "mailto:%s?subject=%s&body=%s" % (EMAIL, q(subject), q(body))


def product_inquiry(p):
    subj = "[레이저태그샵 가격 문의] " + p["name"]
    body = "\n".join([
        "[레이저태그샵 가격 문의]",
        "상품: " + p["name"],
        "카테고리: " + CAT[p["cat"]]["name"],
        "수량: ",
        "연락처: ",
        "요청사항: ",
        "",
        "상품 페이지: " + BASE + "p/" + p["slug"] + ".html",
    ])
    return subj, body


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


def org_node():
    return {
        "@type": "Organization", "@id": BASE + "#org", "name": COMPANY,
        "alternateName": SITE_NAME, "url": BASE,
        "logo": BASE + "assets/img/favicon.svg",
        "telephone": TEL, "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "벚꽃길 116-1",
                    "addressLocality": "대덕구, 대전광역시", "addressRegion": "대전광역시", "addressCountry": "KR"},
    }


def breadcrumb(items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": BASE + path}
            for i, (name, path) in enumerate(items)
        ],
    }


def faq_node(pairs):
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": qq, "acceptedAnswer": {"@type": "Answer", "text": aa}}
            for qq, aa in pairs
        ],
    }


# ----------------------------------------------------------------------------- icons (inline)
IC_GRID = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>'
IC_MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg>'
IC_SEARCH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>'
IC_TEL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
IC_CAM = '<svg class="cam" viewBox="0 0 24 24" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8h3l1.5-2h7L17 8h3v11H4z"/><circle cx="12" cy="13.5" r="3.5"/></svg>'

# ----------------------------------------------------------------------------- layout
def head(title, desc, depth, path, nodes=None, keywords=None, og_image=None, og_type="website"):
    graph = [org_node()] + (nodes or [])
    kws = ('<meta name="keywords" content="%s">' % e(keywords)) if keywords else ""
    ogi = BASE + (og_image or "assets/img/og.png")
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{kws}
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#10151a">
<link rel="canonical" href="{BASE}{path}">
<link rel="icon" href="{u(depth, "assets/img/favicon.svg")}" type="image/svg+xml">
<link rel="preload" href="{u(depth, "assets/fonts/Pretendard-Regular.woff2")}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{u(depth, "assets/fonts/Pretendard-Black.woff2")}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{u(depth, "assets/css/style.css")}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{e(SITE_NAME)}">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{ogi}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{ogi}">
{ld({"@context": "https://schema.org", "@graph": graph})}
</head>
<body>
<a class="skip" href="#main">본문으로 바로가기</a>
'''


def brand_mark(depth):
    return f'''<a class="brand" href="{u(depth, "index.html")}" aria-label="{SITE_NAME} 홈">
<span><img class="brand-img" src="{u(depth, "assets/img/favicon.svg")}" alt="" width="34" height="34"></span>
<span class="brand-txt"><span class="brand-name">{SITE_NAME}</span><span class="brand-sub">LASER TAG ACCESSORY</span></span>
</a>'''


def header(active, depth):
    def cls(k):
        return ' class="on"' if k == active else ""
    cats = "\n".join(
        f'<li><a{cls(c["slug"])} href="{u(depth, "c/" + c["slug"] + ".html")}">{e(c["name"])}</a></li>' for c in CATS
    )
    return f'''<div class="topbar"><div class="wrap"><i></i><span><b>비공개 미리보기</b> — 상품·가격 준비 중이라 검색에는 노출되지 않습니다.</span></div></div>
<header class="site-head">
  <div class="wrap head-main">
    {brand_mark(depth)}
    <form class="head-search" action="{u(depth, "shop/index.html")}" method="get" role="search">
      <input type="search" name="q" placeholder="배터리·수류탄·파우치 검색" aria-label="상품 검색">
      <button type="submit" aria-label="검색">{IC_SEARCH}<span>검색</span></button>
    </form>
    <div class="head-actions">
      <a class="head-tel" href="tel:{TEL}">{IC_TEL}<span><small>전화 문의</small>{TEL}</span></a>
      <a class="head-cta" href="{u(depth, "bulk.html")}">공동구매·도매 문의</a>
      <button class="icon-btn" type="button" data-drawer-open aria-label="메뉴 열기">{IC_MENU}</button>
    </div>
  </div>
  <nav class="catnav" aria-label="카테고리 메뉴">
    <div class="wrap">
      <ul>
        <li><a{cls("shop")} href="{u(depth, "shop/index.html")}">전체상품</a></li>
        <li class="nav-sep" aria-hidden="true"></li>
        {cats}
        <li class="nav-sep" aria-hidden="true"></li>
        <li class="nav-extra"><a{cls("arenas")} href="{u(depth, "arenas.html")}">경기장·코스</a></li>
        <li class="nav-extra"><a{cls("brands")} href="{u(depth, "brands.html")}">브랜드관</a></li>
        <li class="nav-extra"><a{cls("guides")} href="{u(depth, "guides/index.html")}">가이드</a></li>
        <li class="nav-extra"><a{cls("safety")} href="{u(depth, "safety.html")}">안전 체크</a></li>
      </ul>
    </div>
  </nav>
</header>
'''


def drawer(depth):
    cats = "\n".join(
        f'<a class="d-cat" href="{u(depth, "c/" + c["slug"] + ".html")}"><span>{e(c["name"])}</span><small>{sum(1 for p in PRODUCTS if p["cat"] == c["slug"])}</small></a>'
        for c in CATS
    )
    return f'''<aside class="drawer" id="drawer" aria-hidden="true">
  <div class="drawer-bg" data-drawer-close></div>
  <div class="drawer-panel" role="dialog" aria-label="메뉴">
    <div class="drawer-head"><strong>{SITE_NAME} 메뉴</strong><button class="drawer-close" type="button" data-drawer-close aria-label="메뉴 닫기">×</button></div>
    <form action="{u(depth, "shop/index.html")}" method="get" role="search">
      <input type="search" name="q" placeholder="배터리·수류탄·파우치 검색" aria-label="상품 검색">
      <button type="submit">검색</button>
    </form>
    <nav class="drawer-menu" aria-label="모바일 메뉴">
      <a href="{u(depth, "shop/index.html")}"><span>전체상품</span><small>{len(PRODUCTS)}</small></a>
      {cats}
      <a href="{u(depth, "arenas.html")}"><span>경기장·번들·코스</span><small>4 ARENAS</small></a>
      <a href="{u(depth, "brands.html")}"><span>브랜드관</span><small>BRANDS</small></a>
      <a href="{u(depth, "guides/index.html")}"><span>가이드</span><small>GUIDE</small></a>
      <a href="{u(depth, "safety.html")}"><span>안전 체크리스트</span><small>SAFETY</small></a>
      <a href="{u(depth, "bulk.html")}"><span>공동구매·도매·입점 문의</span><small>BULK</small></a>
    </nav>
    <div class="drawer-foot">
      <a class="btn btn-dark" href="tel:{TEL}">{IC_TEL} 전화 문의 {TEL}</a>
      <a class="btn btn-line" href="{u(depth, "bulk.html")}">공동구매·도매·입점 문의</a>
      <p style="font-size:12px;color:#5c6772;margin-top:6px;line-height:1.6">{COMPANY} · {ADDR}<br>{EMAIL}</p>
    </div>
  </div>
</aside>
'''


def footer(depth):
    cats = "\n".join(f'<li><a href="{u(depth, "c/" + c["slug"] + ".html")}">{e(c["name"])}</a></li>' for c in CATS)
    return f'''<footer class="foot" id="contact">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        {brand_mark(depth)}
        <p>레이저태그 전용 장비·충전 소모품·게임 확장 액세서리. 직영 경기장 4곳(대전 오월드·은행, 부산 광안·서면)을 직접 운영하는 {COMPANY}가 현장에서 먼저 써 보고 고릅니다.</p>
      </div>
      <div><h4>SHOP</h4><ul><li><a href="{u(depth, "shop/index.html")}">전체상품</a></li>{cats}</ul></div>
      <div><h4>MENU</h4><ul>
        <li><a href="{u(depth, "arenas.html")}">경기장·번들·코스</a></li>
        <li><a href="{u(depth, "brands.html")}">브랜드관</a></li>
        <li><a href="{u(depth, "guides/index.html")}">가이드</a></li>
        <li><a href="{u(depth, "safety.html")}">안전 체크리스트</a></li>
        <li><a href="{u(depth, "bulk.html")}">공동구매·도매·입점</a></li>
      </ul></div>
      <div class="foot-info"><h4>CONTACT</h4>
        <p><a class="foot-tel" href="tel:{TEL}">{TEL}</a></p>
        <p>{COMPANY}<br>{ADDR}<br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
    </div>
    <p class="foot-note">비공개 미리보기 — 상품·가격이 확정되기 전에는 검색 노출과 외부 홍보를 하지 않습니다. 모든 상품 이미지는 연출용 일러스트로 실제 상품과 다를 수 있습니다.</p>
    <div class="foot-bottom"><span>© 2026 {COMPANY} · {SITE_NAME}</span><span>가격 문의 · 공동구매 · 도매 · 입점</span></div>
  </div>
</footer>
'''


def mbar(active, depth):
    on = lambda k: ' class="on"' if k == active else ""
    return f'''<nav class="mbar" aria-label="빠른 메뉴">
  <a{on("shop")} href="{u(depth, "shop/index.html")}">{IC_GRID}<span>전체상품</span></a>
  <button type="button" data-drawer-open>{IC_MENU}<span>카테고리</span></button>
  <button type="button" data-drawer-open="search">{IC_SEARCH}<span>검색</span></button>
  <a class="mbar-tel" href="tel:{TEL}">{IC_TEL}<span>{TEL}</span></a>
</nav>
'''


def page(title, desc, depth, path, body, active="", nodes=None, keywords=None, og_image=None, og_type="website"):
    return (head(title, desc, depth, path, nodes, keywords, og_image, og_type)
            + header(active, depth) + drawer(depth)
            + body
            + footer(depth) + mbar(active, depth)
            + '<div class="toast" id="toast" role="status" aria-live="polite"></div>\n'
            + f'<script src="{u(depth, "assets/js/app.js")}" defer></script>\n</body>\n</html>\n')


def save(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


# ----------------------------------------------------------------------------- components
def pcard(p, depth):
    ref = ("원천사 참고 US$" + p["usd"]) if p["usd"] else "공급가 확인 중"
    hay = " ".join([p["name"], p["sub"], p["brand"], CAT[p["cat"]]["name"], " ".join(p.get("keywords", []))])
    return f'''<article class="pc" data-cat="{p["cat"]}" data-q="{e(hay)}">
  <a class="pc-art" href="{u(depth, "p/" + p["slug"] + ".html")}" aria-label="{e(p["name"])} 상세">
    <img src="{u(depth, "assets/img/p/" + p["slug"] + ".svg")}" alt="{e(p["name"])} 연출용 일러스트" width="480" height="360" loading="lazy">
    <span class="img-note">{DESC_NOTE}</span>
  </a>
  <div class="pc-body">
    <span class="pc-cat">{e(CAT[p["cat"]]["name"])}</span>
    <h3 class="pc-name"><a href="{u(depth, "p/" + p["slug"] + ".html")}">{e(p["name"])}</a></h3>
    <p class="pc-sub">{e(p["sub"])}</p>
    <div class="pc-foot">
      <div class="pc-price"><strong>{e(p["price"])}</strong><span>{e(ref)}</span></div>
      <a class="pc-go" href="{u(depth, "p/" + p["slug"] + ".html")}" aria-label="{e(p["name"])} 자세히 보기">→</a>
    </div>
  </div>
</article>'''


def cat_card(c, depth):
    n = sum(1 for p in PRODUCTS if p["cat"] == c["slug"])
    return f'''<a class="catcard" href="{u(depth, "c/" + c["slug"] + ".html")}">
  <span class="catcard-art"><img src="{u(depth, "assets/img/cat/" + c["slug"] + ".svg")}" alt="{e(c["name"])} 연출용 일러스트" width="480" height="360" loading="lazy"><span class="img-note">{DESC_NOTE}</span></span>
  <span class="catcard-body"><strong>{e(c["name"])}</strong><span>{e(c["desc"])}</span><em>품목 {n}종 보기 →</em></span>
</a>'''


def arena_cards():
    out = []
    for a in ARENAS:
        dl = "".join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in a["dl"])
        out.append(f'''<article class="acard">
  <span class="city">{e(a["city"])} · {e(a["en"])}</span>
  <h3>{e(a["name"])}</h3>
  <span class="bd">{e(a["bd"])}</span>
  <p class="adr">{e(a["adr"])}</p>
  <dl>{dl}</dl>
</article>''')
    return '<div class="arenas">' + "\n".join(out) + '</div>'


def bundle_cards(depth):
    out = []
    for b in BUNDLES:
        items = "".join(f"<li>{e(i)}</li>" for i in b["items"])
        out.append(f'''<article class="bcard2">
  <span class="k">{e(b["k"])}</span>
  <h3>{e(b["name"])}</h3>
  <span class="for">{e(b["for"])}</span>
  <ul>{items}</ul>
  <p style="font-size:12.5px;color:#5c6772">{e(b["note"])}</p>
  <div class="px"><strong>가격 문의</strong><a href="{u(depth, "bulk.html")}?type=bundle">번들 견적 문의 →</a></div>
</article>''')
    return '<div class="bundles">' + "\n".join(out) + '</div>'


def program_cards():
    out = []
    for pr in PROGRAMS:
        out.append(f'''<article class="ccard">
  <span class="for">{e(pr["for"])}</span>
  <h3>{e(pr["name"])}</h3>
  <p>{e(pr["desc"])}</p>
  <span class="mt">{e(pr["meta"])}</span>
</article>''')
    return '<div class="coursegrid">' + "\n".join(out) + '</div>'


def gallery_html(light=True):
    out = []
    for fn, cap in PHOTO_SLOTS:
        out.append(f'''<div class="photo-slot{ " light" if light else "" }">
  {IC_CAM}
  <b>{e(cap)}</b>
  <span>실제 경기장 사진 준비 중</span>
  <code>assets/img/photos/{e(fn)}</code>
  <small>1200×800 · WebP</small>
</div>''')
    return '<div class="gallery">' + "\n".join(out) + '</div>'


def safe_cards():
    return '''<div class="safe3">
  <article class="scard"><span class="lb">SAFE · 제한 없음</span><h3>총포 모양·발사체 없는 액세서리</h3><p>파우치·벨트·케이스·배터리·패치·커버·백팩. 총포·도검·화약류에 해당하지 않습니다. 조끼는 게임용·코스튬으로만 표기합니다.</p></article>
  <article class="scard cond"><span class="lb">CONDITIONAL · 조건부</span><h3>에어소프트건은 컬러파트 완구형, 레이저는 KC 1·2급</h3><p>발사체 5.7mm 이상 · 0.2g 이하 · 0.02kgf·m 이하 · 90dB 이하. 레이저 조준기는 KC 안전확인 1·2급(약 1mW 이하)만.</p></article>
  <article class="scard no"><span class="lb">NO · 취급 안 함</span><h3>모의총포·도검·전자충격기·분사기·개조</h3><p>제조·판매·소지 자체가 처벌 대상일 수 있어 등록하지 않습니다. 컬러파트 제거·성능 개조도 취급하지 않습니다.</p></article>
</div>'''


# ----------------------------------------------------------------------------- pages
def build_home():
    depth = 0
    best = [BY["brx-battery"], BY["smart-grenade"], BY["phone-pouch"], BY["peq-battery-case"]]
    new = [BY["reflex-red-dot"], BY["phone-bracket"], BY["qr-respawn-set"], BY["custom-patch"]]
    cat_cards = "\n".join(cat_card(c, depth) for c in CATS)
    best_cards = "\n".join(pcard(p, depth) for p in best)
    new_cards = "\n".join(pcard(p, depth) for p in new)
    brand_chips = "\n".join(
        f'<a class="brandchip" href="brands.html#b-{b["key"]}"><strong>{e(b["name"])}</strong><span>{e(b["ko"])} · {e(b["line"])}</span></a>'
        for b in BRANDS
    )
    guide_cards = "\n".join(
        f'''<a class="gcard" href="guides/{g["slug"]}.html"><span class="tag">{e(g["tag"])}</span><h3>{e(g["title"])}</h3><p>{e(g["dek"])}</p><em>읽어 보기 →</em></a>'''
        for g in GUIDES[:3]
    )
    faq_html = "\n".join(
        f'<details{ " open" if i == 0 else "" }><summary>{e(qq)}</summary><div class="a">{e(aa)}</div></details>'
        for i, (qq, aa) in enumerate(HOME_FAQ)
    )
    hero_slot = f'''<figure class="hero-art">
  <!-- PHOTO SLOT hero: assets/img/photos/{HERO_SLOT[0]} ({HERO_SLOT[2]}, WebP) — 실제 경기장 행사 사진 도착 시 이 img를 교체 -->
  <div class="hero-art-box">
    <img src="assets/img/hero.svg" alt="레이저태그 조준 표적 연출 일러스트" width="560" height="520">
    <span class="img-note">{DESC_NOTE}</span>
  </div>
  <figcaption class="hero-slotbar"><i></i><span>사진 자리 — 실제 경기장 행사 사진({HERO_SLOT[1]}) 준비 중</span><code>assets/img/photos/{HERO_SLOT[0]} · {HERO_SLOT[2]}</code></figcaption>
</figure>'''
    quick = [("배터리", "배터리"), ("스마트 수류탄", "스마트 수류탄"), ("QR 세트", "QR"), ("파우치", "파우치"), ("PEQ 배터리케이스", "PEQ")]
    quick_html = "".join(f'<a href="shop/index.html?q={q(t)}">{e(lbl)}</a>' for lbl, t in quick)
    body = f'''<main id="main">
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">LASER TAG ACCESSORY STORE · PREVIEW</p>
      <h1>경기장에서 먼저 써 보고<br>남긴 <em>레이저태그 전용</em> 액세서리.</h1>
      <p class="lead">직영 경기장 4곳(대전 오월드·은행, 부산 광안·서면)을 직접 운영하는 팀이 만든 레이저태그 액세서리 스토어입니다. 충전 배터리·QR 세트 같은 소모품부터 스마트 수류탄·반사경 레드닷까지 — 레이저태그에만 쓰는 것만 모았습니다.</p>
      <form class="hero-search" action="shop/index.html" method="get" role="search">
        <input type="search" name="q" placeholder="찾는 품목 — 배터리, 스마트 수류탄, 파우치" aria-label="상품 검색">
        <button type="submit">검색</button>
      </form>
      <div class="quick">{quick_html}</div>
    </div>
    {hero_slot}
  </div>
  <div class="hero-facts">
    <div class="wrap hero-facts-grid">
      <div><b>2016</b><span>레이저태그 운영 시작</span></div>
      <div><b>4곳</b><span>직영 경기장 (대전·부산)</span></div>
      <div><b>13곳+</b><span>파트너 경기장</span></div>
      <div><b>{len(PRODUCTS)}종</b><span>액세서리 등록 예정</span></div>
    </div>
  </div>
</section>

<section class="sec" id="cat">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">SHOP BY CATEGORY</p><h2>레이저태그에 쓰는 것만, 6가지</h2><p class="sub">군용 의류나 일상 백팩 대신 경기장에서 실제로 쓰는 품목만 다룹니다.</p></div>
      <a class="sec-more" href="shop/index.html">전체상품 {len(PRODUCTS)}종 →</a>
    </div>
    <div class="catgrid">
{cat_cards}
    </div>
  </div>
</section>

<section class="sec sec-tight" id="arenas">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">OUR ARENAS · 직영 경기장</p><h2>파는 것보다 먼저, 우리 경기장에서 써 봅니다</h2><p class="sub">직영 경기장 4곳의 주말 운영에서 먼저 쓰고 버틴 품목만 등록합니다.</p></div>
      <a class="sec-more" href="arenas.html">번들·코스 보기 →</a>
    </div>
    {arena_cards()}
    <div class="callout" style="margin-top:14px"><strong>현장 테스트 기준</strong> — 배터리 지속·충전 / 그립·커버 파손 / QR 판독 / 수류탄 내구성 / 장착 흔들림. 테스트 결과는 오픈 후 ‘현장 테스트 노트’에 적습니다.</div>
  </div>
</section>

<section class="sec sec-tight" id="bundle">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">BUNDLE · 번들</p><h2>장비 + 액세서리 번들</h2><p class="sub">장비만, 소모품만 따로 사는 것보다 번들로 묶어 드립니다. 구성과 수량은 견적 시 조정합니다.</p></div>
      <a class="sec-more" href="arenas.html#bundles">번들 자세히 →</a>
    </div>
    {bundle_cards(depth)}
  </div>
</section>

<section class="sec sec-tight" id="best">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">BEST · 오픈 전 주목 품목</p><h2>BEST</h2><p class="sub"><span class="honest">판매 실적 집계 전이라 순위가 아닙니다</span></p></div>
      <a class="sec-more" href="shop/index.html">전체상품 →</a>
    </div>
    <div class="pgrid">
{best_cards}
    </div>
  </div>
</section>

<section class="sec sec-tight" id="new">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">NEW · 새로 등록한 품목</p><h2>NEW</h2><p class="sub">2026-12-29 등록 · 가격과 재고는 확인 후 안내합니다.</p></div>
      <a class="sec-more" href="shop/index.html">전체상품 →</a>
    </div>
    <div class="pgrid">
{new_cards}
    </div>
  </div>
</section>

<section class="sec sec-tight" id="brands">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">BRANDS · 브랜드관</p><h2>액세서리를 만드는 브랜드</h2><p class="sub">브랜드별 상품은 순차 입고됩니다. 로고 이미지는 쓰지 않고 이름으로만 안내합니다.</p></div>
      <a class="sec-more" href="brands.html">브랜드관 →</a>
    </div>
    <div class="brandstrip">
{brand_chips}
    </div>
  </div>
</section>

<section class="sec sec-tight" id="bulk">
  <div class="wrap">
    <div class="band">
      <div>
        <p class="eyebrow">BULK · GROUP · PARTNER</p>
        <h2>경기장·학교·단체는 공동구매·도매로</h2>
        <p>10개 단위 공동구매, 파트너 경기장 도매, 브랜드사 입점 문의를 한 창구로 받습니다. 수량과 사용 일정을 남겨 주시면 단위 견적을 안내드립니다.</p>
      </div>
      <div class="band-actions">
        <a class="btn btn-volt" href="bulk.html">공동구매·도매 문의 →</a>
        <a class="btn btn-ghost" href="tel:{TEL}">전화 {TEL}</a>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-tight" id="safety">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">SAFETY · 법규 안전선</p><h2>팔 수 있는 것만 팝니다</h2><p class="sub">등록 전 다섯 단계 체크를 통과한 품목만 올립니다.</p></div>
      <a class="sec-more" href="safety.html">안전 체크리스트 →</a>
    </div>
    {safe_cards()}
  </div>
</section>

<section class="sec sec-tight" id="gallery">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">FIELD GALLERY · 경기장 현장</p><h2>행사·경기 사진</h2><p class="sub">직영 경기장의 행사·단체·게임 사진 자리입니다. 사진이 준비되면 이 자리에 바로 올립니다.</p></div>
      <a class="sec-more" href="arenas.html#gallery">경기장 안내 →</a>
    </div>
    {gallery_html(light=True)}
  </div>
</section>

<section class="sec sec-tight" id="reviews">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">REVIEWS · 리뷰</p><h2>리뷰</h2></div>
    </div>
    <div class="empty-review">
      <div class="stars" aria-hidden="true">☆☆☆☆☆</div>
      <b>아직 리뷰가 없습니다 — 첫 리뷰를 기다리는 중입니다</b>
      <p>가짜 후기를 만들지 않습니다. 상품 오픈 후 실제 구매자의 후기만 이곳에 쌓입니다.</p>
    </div>
  </div>
</section>

<section class="sec sec-tight" id="guides">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">GUIDE · 가이드</p><h2>사기 전에 읽어 볼 것</h2></div>
      <a class="sec-more" href="guides/index.html">가이드 전체 →</a>
    </div>
    <div class="ggrid">
{guide_cards}
    </div>
  </div>
</section>

<section class="sec sec-tight" id="faq">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">FAQ · 자주 묻는 질문</p><h2>자주 묻는 질문</h2></div>
    </div>
    <div class="faq">
{faq_html}
    </div>
  </div>
</section>

<section class="sec sec-tight">
  <div class="wrap">
    <div class="band">
      <div>
        <p class="eyebrow">CONTACT</p>
        <h2>찾는 품목이 없나요? 품목·수량을 보내주시면 확인 후 회신드립니다.</h2>
        <p>{COMPANY} · {ADDR} · {TEL} · {EMAIL}</p>
      </div>
      <div class="band-actions">
        <a class="btn btn-volt" href="mailto:{EMAIL}">이메일 문의</a>
        <a class="btn btn-ghost" href="bulk.html">문의 폼 열기</a>
      </div>
    </div>
  </div>
</section>
</main>
'''
    nodes = [
        {"@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": SITE_NAME,
         "publisher": {"@id": BASE + "#org"}, "inLanguage": "ko",
         "potentialAction": {"@type": "SearchAction", "target": BASE + "shop/index.html?q={search_term_string}",
                              "query-input": "required name=search_term_string"}},
        {"@type": "ItemList", "name": "카테고리", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": c["name"], "url": BASE + "c/" + c["slug"] + ".html"}
            for i, c in enumerate(CATS)]},
        faq_node(HOME_FAQ),
    ]
    title = "레이저태그샵 | 레이저태그 전용 액세서리 — 직영 경기장 4곳에서 먼저 써 보고 고릅니다"
    desc = "레이저태그 전용 장비·충전 배터리·QR 세트·스마트 수류탄·택티컬 파우치까지. 직영 경기장 4곳을 운영하는 주식회사 세보에너지의 레이저태그 액세서리 스토어. 가격은 확인 후 순차 공개합니다."
    kw = "레이저태그 액세서리, 레이저태그 배터리, 레이저태그 스마트 수류탄, 레이저태그 파우치, 대전 레이저태그, 레이저태그 장비"
    save("index.html", page(title, desc, depth, "index.html", body, active="home", nodes=nodes, keywords=kw))


def build_shop():
    depth = 1
    cards = "\n".join(pcard(p, depth) for p in PRODUCTS)
    chips = f'<button type="button" class="fchip on" data-cat="all" aria-pressed="true">전체 <em>{len(PRODUCTS)}</em></button>'
    for c in CATS:
        n = sum(1 for p in PRODUCTS if p["cat"] == c["slug"])
        chips += f'\n<button type="button" class="fchip" data-cat="{c["slug"]}" aria-pressed="false">{e(c["name"])} <em>{n}</em></button>'
    body = f'''<main id="main">
<section class="page-head">
  <div class="wrap">
    <nav class="crumbar" aria-label="위치"><a href="../index.html">홈</a><span>›</span><b>전체상품</b></nav>
    <p class="eyebrow">ALL PRODUCTS · PREVIEW</p>
    <h1>전체 상품</h1>
    <p>레이저태그 전용 장비·소모품·게임 확장·택티컬·보호구·표적기. 가격은 원가 확인 후 순차 공개하며, 확인 전에는 ‘가격 문의’로 표시합니다.</p>
  </div>
</section>
<div class="wrap">
  <div class="tools">
    <div class="filter-row" role="group" aria-label="카테고리 필터">
{chips}
    </div>
    <form class="tool-search" id="shop-form" role="search">
      <input type="search" id="shop-q" name="q" placeholder="품목명·키워드로 검색 — 예: 배터리, 수류탄, 파우치" aria-label="상품 검색">
      <button type="submit">검색</button>
    </form>
    <div class="tool-info"><span><strong>총 <span id="result-count">{len(PRODUCTS)}</span>개</strong> 품목</span><span>모든 이미지는 연출용 일러스트입니다 · 가격 문의 품목은 확인 후 회신</span></div>
  </div>
  <div class="noresult" id="noresult"><b>검색 결과가 없습니다</b><p>다른 키워드로 찾아보시거나, 품목·수량을 <a href="../bulk.html" style="text-decoration:underline">문의</a>로 보내주세요.</p></div>
  <div class="pgrid" id="pgrid">
{cards}
  </div>
  <div style="height:26px"></div>
</div>
</main>
'''
    nodes = [
        breadcrumb([("홈", "index.html"), ("전체상품", "shop/index.html")]),
        {"@type": "ItemList", "name": "레이저태그샵 전체 상품", "numberOfItems": len(PRODUCTS), "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": p["name"], "url": BASE + "p/" + p["slug"] + ".html"}
            for i, p in enumerate(PRODUCTS)]},
    ]
    save("shop/index.html", page("전체 상품 | 레이저태그샵 — 레이저태그 액세서리", "레이저태그 전용 장비·충전 배터리·QR 세트·스마트 수류탄·택티컬 파우치·보호구·표적기 전체 상품 목록. 가격은 확인 후 순차 공개합니다.",
                                 depth, "shop/index.html", body, active="shop", nodes=nodes,
                                 keywords="레이저태그 액세서리, 레이저태그 배터리, 레이저태그 파우치, 레이저태그 스마트 수류탄"))


def build_category(c):
    depth = 1
    items = [p for p in PRODUCTS if p["cat"] == c["slug"]]
    cards = "\n".join(pcard(p, depth) for p in items)
    g = GUIDE[CAT_GUIDE[c["slug"]]]
    chips = "".join(f'<a class="fchip{ " on" if cc["slug"] == c["slug"] else "" }" href="{cc["slug"]}.html">{e(cc["name"])}</a>' for cc in CATS)
    body = f'''<main id="main">
<section class="page-head">
  <div class="wrap">
    <nav class="crumbar" aria-label="위치"><a href="../index.html">홈</a><span>›</span><a href="../shop/index.html">전체상품</a><span>›</span><b>{e(c["name"])}</b></nav>
    <p class="eyebrow">CATEGORY · {e(c["desc"])}</p>
    <h1>{e(c["name"])}</h1>
    <p>{e(c["intro"])}</p>
  </div>
</section>
<div class="wrap">
  <div class="tools">
    <div class="filter-row" aria-label="카테고리 이동"><a class="fchip" href="../shop/index.html">전체</a>{chips}</div>
  </div>
  <div class="pgrid">
{cards}
  </div>
  <div class="callout" style="margin:26px 0 8px"><strong>같이 보면 좋은 글</strong> — <a href="../guides/{g["slug"]}.html" style="text-decoration:underline">{e(g["title"])}</a></div>
  <div style="height:20px"></div>
</div>
</main>
'''
    nodes = [
        breadcrumb([("홈", "index.html"), ("전체상품", "shop/index.html"), (c["name"], "c/" + c["slug"] + ".html")]),
        {"@type": "ItemList", "name": c["name"], "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": p["name"], "url": BASE + "p/" + p["slug"] + ".html"}
            for i, p in enumerate(items)]},
    ]
    save("c/" + c["slug"] + ".html", page(
        f'{c["name"]} | 레이저태그샵', c["intro"], depth, "c/" + c["slug"] + ".html", body,
        active=c["slug"], nodes=nodes, keywords=", ".join([c["name"], "레이저태그"] + [p["name"] for p in items[:4]])))


def build_product(p):
    depth = 1
    c = CAT[p["cat"]]
    subj, ibody = product_inquiry(p)
    mlink = mailto(subj, ibody)
    checks = "".join(f'<tr><th scope="row">{e(k)}</th><td>{e(v)}</td></tr>' for k, v in p["checks"])
    pts = "".join(f"<li>{e(x)}</li>" for x in p["points"])
    ref_line = (f'원천사 공개 참고가 <b>US${e(p["usd"])}</b> · 2026-12-29 조회 · 국내 판매가 아님' if p["usd"]
                else "원천사 공급가 확인 중 · 국내 판매가 미정")
    rel = [x for x in PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]][:4]
    if len(rel) < 4:
        rel += [x for x in PRODUCTS if x["cat"] != p["cat"] and x["slug"] != p["slug"]][: 4 - len(rel)]
    rel_cards = "\n".join(pcard(x, depth) for x in rel)
    guide = GUIDE[CAT_GUIDE[p["cat"]]]
    copy_text = "\n".join([
        "[레이저태그샵 가격 문의]", "상품: " + p["name"], "카테고리: " + c["name"],
        "수량: ", "연락처: ", "요청사항: ", "", "상품 페이지: " + BASE + "p/" + p["slug"] + ".html",
    ])
    brand_line = (f'<span class="chip line">브랜드 · {e(p["brand"])}</span>' if p["brand"] and p["brand"] != "브랜드 확인 중"
                  else '<span class="chip line">브랜드 · 확인 중</span>')
    body = f'''<main id="main">
<div class="page-head-lite"><div class="wrap"><nav class="crumbar" aria-label="위치"><a href="../index.html">홈</a><span>›</span><a href="../shop/index.html">전체상품</a><span>›</span><a href="../c/{c["slug"]}.html">{e(c["name"])}</a><span>›</span><b>{e(p["name"])}</b></nav></div></div>
<section class="pd">
  <div class="wrap">
    <div class="pd-top">
      <div>
        <div class="pd-art">
          <!-- PHOTO SLOT product: assets/img/p/{p["slug"]}.webp (800×800, WebP) — 실제 상품 사진 도착 시 교체 -->
          <img src="../assets/img/p/{p["slug"]}.svg" alt="{e(p["name"])} 연출용 일러스트" width="480" height="360">
          <span class="img-note">{DESC_NOTE}</span>
        </div>
        <p class="pd-caption">이미지는 연출용 일러스트로 실제 상품과 다를 수 있습니다. 실제 상품 사진은 준비되는 대로 교체합니다.</p>
      </div>
      <div class="pd-info">
        <div class="pd-chips"><a class="chip" href="../c/{c["slug"]}.html">{e(c["name"])}</a>{brand_line}</div>
        <h1>{e(p["name"])}</h1>
        <p class="pd-sub">{e(p["sub"])}</p>
        <div class="pricebox">
          <span class="lbl">PRICE · 판매가</span>
          <div class="big">{e(p["price"])}</div>
          <div class="ref">{ref_line}</div>
        </div>
        <p class="pd-blurb">{e(p["blurb"])}</p>
        <ul class="pts">{pts}</ul>
        <div class="pd-actions">
          <a class="btn btn-dark btn-block" href="{e(mlink)}">이메일로 가격 문의</a>
          <div class="row">
            <button class="btn btn-line" type="button" data-copy="{e(copy_text)}" data-copy-msg="문의 내용을 복사했습니다. 메일·문자·카톡에 붙여넣어 주세요." data-copy-done="복사 완료 ✓">문의 내용 복사</button>
            <a class="btn btn-line" href="tel:{TEL}">전화 {TEL}</a>
          </div>
          <a class="btn btn-line btn-block" href="../bulk.html?type=bundle">공동구매·도매·번들 문의</a>
        </div>
        <p class="pd-foot-note">보내기만으로 주문·계약이 확정되지 않습니다. 담당자가 확인 후 회신드립니다.</p>
      </div>
    </div>

    <div class="blk">
      <div class="blk-h"><span class="no">01</span><h2>확인 중인 항목</h2></div>
      <div class="spec-wrap"><table class="spec"><tbody>{checks}</tbody></table></div>
    </div>

    <div class="blk">
      <div class="blk-h"><span class="no">02</span><h2>안전·법규 안내</h2></div>
      <div class="callout">{e(p["safety"])} <a href="../safety.html" style="text-decoration:underline;font-weight:700">안전 체크리스트 보기 →</a></div>
    </div>

    <div class="blk">
      <div class="blk-h"><span class="no">03</span><h2>리뷰</h2></div>
      <div class="empty-review">
        <div class="stars" aria-hidden="true">☆☆☆☆☆</div>
        <b>아직 리뷰가 없습니다 — 첫 리뷰를 기다리는 중입니다</b>
        <p>가짜 후기를 만들지 않습니다. 상품 오픈 후 실제 구매자의 후기만 이곳에 쌓입니다.</p>
      </div>
    </div>

    <div class="related">
      <div class="sec-head"><div><p class="eyebrow">RELATED · 관련 상품</p><h2>함께 보는 품목</h2></div></div>
      <div class="pgrid">
{rel_cards}
      </div>
    </div>

    <div class="callout" style="margin:30px 0 26px"><strong>같이 보면 좋은 글</strong> — <a href="../guides/{guide["slug"]}.html" style="text-decoration:underline">{e(guide["title"])}</a></div>
  </div>
</section>
</main>
'''
    pd = {
        "@type": "Product",
        "@id": BASE + "p/" + p["slug"] + ".html#product",
        "name": p["name"], "description": p["blurb"], "category": c["name"],
        "image": BASE + "assets/img/p/" + p["slug"] + ".svg",
        "brand": {"@type": "Brand", "name": p["brand"]} if p["brand"] and p["brand"] != "브랜드 확인 중" else None,
        "offers": {"@type": "Offer", "url": BASE + "p/" + p["slug"] + ".html",
                   "availability": "https://schema.org/PreOrder", "priceCurrency": "KRW", "priceSpecification": {"@type": "PriceSpecification", "priceCurrency": "KRW", "valueAddedTaxIncluded": True}},
        "additionalProperty": [
            {"@type": "PropertyValue", "name": "판매가", "value": p["price"]},
        ] + ([{"@type": "PropertyValue", "name": "원천사 공개 참고가(USD)", "value": "US$" + p["usd"]}] if p["usd"] else []),
    }
    pd = {k: v for k, v in pd.items() if v is not None}
    nodes = [breadcrumb([("홈", "index.html"), ("전체상품", "shop/index.html"), (c["name"], "c/" + c["slug"] + ".html"), (p["name"], "p/" + p["slug"] + ".html")]), pd]
    title = f'{p["name"]} | 레이저태그샵 — {p["price"]}'
    desc = f'{p["name"]} — {p["sub"]}. {p["blurb"]} 판매가: {p["price"]}.'
    save("p/" + p["slug"] + ".html", page(title, desc, depth, "p/" + p["slug"] + ".html", body,
                                           active=c["slug"], nodes=nodes,
                                           keywords=", ".join(p.get("keywords", []) + [p["name"], c["name"]]),
                                           og_type="product"))


def build_brands():
    depth = 0
    cards = []
    for b in BRANDS:
        cards.append(f'''<article class="bcard" id="b-{b["key"]}">
  <span class="k">BRAND · {e(b["key"].upper())}</span>
  <h2>{e(b["name"])}</h2>
  <span class="ko">{e(b["ko"])} · {e(b["line"])}</span>
  <p>{e(b["desc"])}</p>
  <em><a href="shop/index.html?q={q(b["name"])}" style="text-decoration:underline">이 브랜드 품목 찾기 →</a></em>
</article>''')
    body = f'''<main id="main">
<section class="page-head">
  <div class="wrap">
    <nav class="crumbar" aria-label="위치"><a href="index.html">홈</a><span>›</span><b>브랜드관</b></nav>
    <p class="eyebrow">BRANDS · 브랜드관</p>
    <h1>액세서리를 만드는 브랜드</h1>
    <p>레이저태그 액세서리·택티컬 기어를 만드는 브랜드를 소개합니다. 로고 파일 없이 이름으로만 안내하며, 브랜드별 상품은 순차 입고됩니다.</p>
  </div>
</section>
<div class="wrap">
  <div class="callout" style="margin:24px 0 18px">브랜드관은 소개하는 자리입니다. 최종 취급 브랜드·품목은 상담으로 확인해 주세요. 각 브랜드 이름은 해당 권리자의 상표이며, 제품 설명에만 사용합니다.</div>
  <div class="bgrid">
{"".join(cards)}
  </div>
  <div style="height:26px"></div>
</div>
</main>
'''
    nodes = [breadcrumb([("홈", "index.html"), ("브랜드관", "brands.html")]),
             {"@type": "ItemList", "name": "브랜드", "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "name": b["name"]} for i, b in enumerate(BRANDS)]}]
    save("brands.html", page("브랜드관 | 레이저태그샵", "레이저태그 액세서리·택티컬 기어를 만드는 브랜드 소개 — 5.11 Tactical, Hazard 4, Emerson, Condor, QOONIN, Speaver, FMA, Battle Company.",
                             depth, "brands.html", body, active="brands", nodes=nodes,
                             keywords="택티컬 브랜드, 5.11, 해저드4, 에머슨, 콘도르, 쿠닌, 스페이버, FMA, Battle Company"))


def build_bulk():
    depth = 0
    body = f'''<main id="main">
<section class="page-head">
  <div class="wrap">
    <nav class="crumbar" aria-label="위치"><a href="index.html">홈</a><span>›</span><b>공동구매·도매·입점 문의</b></nav>
    <p class="eyebrow">BULK · GROUP · PARTNER</p>
    <h1>공동구매·도매·입점 문의</h1>
    <p>경기장·학교·단체 공동구매, 파트너 경기장 도매, 브랜드사 입점 문의를 한 창구로 받습니다. 아래 표에 적어 보내주시면 확인 후 회신드립니다.</p>
  </div>
</section>
<div class="wrap">
  <div class="safe3" style="margin-top:22px">
    <article class="scard"><span class="lb">GROUP · 공동구매</span><h3>경기장·학교·단체 공동구매</h3><p>10개 단위 공동구매. 배터리·커버·QR 세트 같은 소모품을 경기장 규모에 맞춰 묶어 드립니다.</p></article>
    <article class="scard"><span class="lb">WHOLESALE · 도매</span><h3>파트너 경기장·지자체 도매</h3><p>파트너 경기장·지자체·유통을 위한 도매 문의. 수량과 사용 일정에 맞춰 단위 견적을 안내합니다.</p></article>
    <article class="scard"><span class="lb">PARTNER · 입점</span><h3>브랜드사·제조사 입점</h3><p>레이저태그 액세서리·택티컬 기어 브랜드의 입점 문의. 안전 체크리스트를 통과한 품목만 등록합니다.</p></article>
  </div>

  <form class="form-card" id="bulk-form" novalidate>
    <h2>문의 내용 적기</h2>
    <p class="hint">아래에 적으면 ‘이메일로 문의 보내기’ 버튼에 내용이 자동으로 들어갑니다. 보내기만으로 계약·주문이 확정되지 않습니다.</p>
    <div class="fgrid">
      <div class="field full">
        <label>문의 유형</label>
        <div class="radio-chips" role="radiogroup" aria-label="문의 유형">
          <label><input type="radio" name="btype" value="공동구매" checked><span>공동구매</span></label>
          <label><input type="radio" name="btype" value="도매"><span>도매</span></label>
          <label><input type="radio" name="btype" value="입점"><span>입점</span></label>
          <label><input type="radio" name="btype" value="번들 견적"><span>번들 견적</span></label>
        </div>
      </div>
      <div class="field"><label for="b-org">단체·업체명 <small>선택</small></label><input id="b-org" type="text" autocomplete="organization" placeholder="예: ○○초등학교 / ○○경기장"></div>
      <div class="field"><label for="b-name">담당자</label><input id="b-name" type="text" autocomplete="name" placeholder="성함"></div>
      <div class="field"><label for="b-phone">연락처</label><input id="b-phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="010-0000-0000"></div>
      <div class="field"><label for="b-email">이메일 <small>선택</small></label><input id="b-email" type="email" autocomplete="email" placeholder="name@example.com"></div>
      <div class="field full"><label for="b-items">품목·수량</label><input id="b-items" type="text" placeholder="예: BRX 충전 배터리 20개, QR 코드·리스폰 세트 5세트"></div>
      <div class="field full"><label for="b-note">요청사항</label><textarea id="b-note" placeholder="사용 일정, 경기장 규모(동시 수용 인원), 납기 등"></textarea></div>
    </div>
    <div class="form-actions">
      <a class="btn btn-dark btn-block" id="bulk-mail" href="mailto:{EMAIL}">이메일로 문의 보내기</a>
      <button class="btn btn-line btn-block" type="button" id="bulk-copy" data-copy="" data-copy-keep data-copy-msg="문의 내용을 복사했습니다. 메일·문자·카톡에 붙여넣어 주세요.">문의 내용 복사 (문자·카톡용)</button>
      <a class="btn btn-line btn-block" href="tel:{TEL}">전화 {TEL}</a>
    </div>
    <p class="pd-foot-note" id="bulk-status">‘이메일로 문의 보내기’를 누르면 메일 앱이 열립니다. 내용 확인 후 전송해 주세요.</p>
  </form>

  <div class="blk">
    <div class="blk-h"><span class="no">FAQ</span><h2>문의 전에 확인</h2></div>
    <div class="faq">
      <details open><summary>공동구매 최소 수량이 있나요?</summary><div class="a">10개 단위 공동구매를 기준으로 안내합니다. 품목·수량에 따라 달라질 수 있어 문의 내용에 수량을 적어 주세요.</div></details>
      <details><summary>도매는 누가 신청할 수 있나요?</summary><div class="a">파트너 경기장·지자체·유통사 담당자분이 신청할 수 있습니다. 단체·업체명과 사용 일정을 함께 적어 주세요.</div></details>
      <details><summary>입점 문의는 어떤 품목이 대상인가요?</summary><div class="a">레이저태그 액세서리·택티컬 기어 브랜드·제조사가 대상입니다. 안전 체크리스트를 통과한 품목만 등록합니다.</div></details>
      <details><summary>번들 구성은 바꿀 수 있나요?</summary><div class="a">네. 첫 장비 번들·경기장 운영 번들·단체 행사 동반 번들의 구성을 수량과 용도에 맞춰 조정합니다.</div></details>
    </div>
  </div>
  <div style="height:26px"></div>
</div>
</main>
'''
    nodes = [breadcrumb([("홈", "index.html"), ("공동구매·도매·입점 문의", "bulk.html")]),
             {"@type": "ContactPage", "name": "공동구매·도매·입점 문의", "url": BASE + "bulk.html"}]
    save("bulk.html", page("공동구매·도매·입점 문의 | 레이저태그샵", "경기장·학교·단체 공동구매, 파트너 경기장 도매, 브랜드사 입점 문의. 10개 단위 공동구매와 단위 견적 안내.",
                           depth, "bulk.html", body, active="bulk", nodes=nodes,
                           keywords="레이저태그 공동구매, 레이저태그 도매, 택티컬 입점, 레이저태그샵 도매"))


SAFETY_ROWS = [
    ("① 안전 (제약 없음)", "택티컬 파우치·벨트·슬링·홀스터·마스크·보호고글·장갑·모자·패치·케이스·백팩 · 레이저태그 배터리/충전기(전기용품 KC 확인) · QR·종이 표적 · 그립/배럴팁 커버 · PEQ 배터리케이스(레이저 없는 것)",
     "총포·도검·화약류에 해당하지 않음. 조끼를 ‘방탄·방검’처럼 광고·표시 금지(게임용·코스튬 표기)", '<span class="yes">가능</span>'),
    ("② 조건부 — 에어소프트건(비비탄)", "컬러파트(주황·빨강·파랑 등 고시인성)가 붙은 완구형",
     "총포화약법 제11조·시행령 별표 5의2: 발사체 지름 5.7mm 이상 · 무게 0.2g 이하 · 운동에너지 0.02kgf·m 이하 · 앞부분 둥금 · 90dB 이하 · 가연성 불꽃 없음. 컬러파트 제거·도색·가림 시 모의총포. TAN·황·백색은 컬러파트 불인정", '<span class="cond">조건부</span>'),
    ("③ 조건부 — 레이저포인터·조준기·거리측정기", "가시광 400~700nm 레이저 제품",
     "전기생활용품안전법상 휴대용 레이저용품 KC 안전확인. 1급 또는 2급만(약 1mW 이하, 시험기관 확인) — 3R·3B는 시험 부적합. ‘만 19세 미만 사용 금지’·‘사람에게 향하지 마시오’ 표시 의무", '<span class="cond">조건부</span>'),
    ("④ 조건부 — 무선·충전 기기", "워키토키, 무선 헤드셋, 블루투스 기기, 충전기",
     "KC 적합성평가(무선) · KC 전기용품(충전기)", '<span class="cond">조건부</span>'),
    ("⑤ 조건부 — 어린이 대상 완구", "만 13세 이하가 쓰는 완구형",
     "어린이제품 안전특별법 안전확인", '<span class="cond">조건부</span>'),
    ("⑥ 금지 — 모의총포", "실총과 아주 비슷한 금속·소재 모형, 성능 초과 발사체, 실총 부품, 화약·뇌관",
     "제11조: 제조·판매·소지 금지(2년 이하 징역 또는 500만 원 이하 벌금, 제73조). 수출 목적만 예외", '<span class="no">금지</span>'),
    ("⑦ 허가 — 도검", "칼날 15cm 이상 칼·검·창, 재크나이프 6cm 이상",
     "소지·수입 허가 대상. 2026-01-08 개정으로 허가 없는 소지 10년 이하 징역 또는 5천만 원 이하 벌금. 판매업도 시도경찰청장 허가", '<span class="no">취급 안 함</span>'),
    ("⑧ 허가 — 전자충격기·분사기", "호신용 전기충격기, 최루 분사기",
     "소지허가 대상 · 허가 없는 소지 5년 이하 징역. 판매업 허가 필요", '<span class="no">취급 안 함</span>'),
    ("⑨ 위험 — 개조·픽업", "컬러파트 제거, 성능 개조, 불법 수입 대행",
     "위 ②⑥ 위반으로 직결. 해외직구도 ‘수입’에 해당", '<span class="no">절대 금지</span>'),
]


def build_safety():
    depth = 0
    rows = "\n".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td><td>{d}</td></tr>' for a, b, c, d in SAFETY_ROWS)
    faq_html = "\n".join(f'<details{ " open" if i == 0 else "" }><summary>{e(qq)}</summary><div class="a">{e(aa)}</div></details>' for i, (qq, aa) in enumerate(SAFETY_FAQ))
    body = f'''<main id="main">
<section class="page-head">
  <div class="wrap">
    <nav class="crumbar" aria-label="위치"><a href="index.html">홈</a><span>›</span><b>안전 체크리스트</b></nav>
    <p class="eyebrow">SAFETY · LEGAL CHECKLIST</p>
    <h1>상품 등록·판매 안전 체크리스트</h1>
    <p>2026-12-29 조회 기준 법령·고시를 정리했습니다. 법령은 바뀔 수 있으니 판매·구매 전 최신 원문을 확인해 주세요.</p>
  </div>
</section>
<div class="wrap">
  <div class="callout dark" style="margin:24px 0 8px"><strong>한 줄 요약</strong> — 온라인에서 안전하게 파는 레이저태그·택티컬 액세서리는 ① 총포 모양·발사체가 없는 파우치·조끼·벨트·케이스·배터리·패치·커버이고, ② 에어소프트건은 컬러파트 있는 완구(성능 기준 충족)만, ③ 레이저 장비는 1·2급 KC 안전확인 제품만입니다. 모의총포·도검·전자충격기·분사기는 제조·판매·소지 자체가 처벌 대상입니다.</div>

  <div class="blk">
    <div class="blk-h"><span class="no">01</span><h2>구분별 온라인 판매 가능 범위</h2></div>
    <div class="tbl-wrap"><table class="tbl">
      <thead><tr><th>구분</th><th>품목 예</th><th>법령·요건 (2026-12-29 조회)</th><th>온라인 판매</th></tr></thead>
      <tbody>{rows}</tbody>
    </table></div>
  </div>

  <div class="blk">
    <div class="blk-h"><span class="no">02</span><h2>우리가 취급하는 것 / 취급하지 않는 것</h2></div>
    <div class="coursegrid">
      <article class="ccard"><span class="for">YES · 취급</span><h3>규정을 통과한 액세서리</h3><p>레이저태그 전용 장비·충전 배터리·커버·QR 세트·스마트 수류탄·택티컬 파우치·벨트·케이스·보호구·패치·표적지. 레이저 발광이 없는 PEQ 배터리케이스.</p></article>
      <article class="ccard"><span class="for">NO · 취급 안 함</span><h3>모의총포·도검·전자충격기·분사기·개조</h3><p>실총과 비슷한 모형, 컬러파트 제거·도색, 성능 개조, 도검, 전자충격기, 최루 분사기, 3R·3B급 레이저. 등록 자체를 하지 않습니다.</p></article>
    </div>
  </div>

  <div class="blk">
    <div class="blk-h"><span class="no">03</span><h2>등록 전 체크 다섯 단계</h2></div>
    <div class="rule-list">
      <div class="rule"><span class="n">1</span><div><b>총포·도검·화약류에 해당하는가?</b><p>해당하면 등록하지 않습니다. 게임용·코스튬 표기만 허용합니다.</p></div></div>
      <div class="rule"><span class="n">2</span><div><b>발사체가 있는가? 있다면 완구 기준을 넘는가?</b><p>지름 5.7mm 이상 · 0.2g 이하 · 0.02kgf·m 이하 · 90dB 이하 · 앞부분 둥금 · 가연성 불꽃 없음 · 컬러파트 상시 부착.</p></div></div>
      <div class="rule"><span class="n">3</span><div><b>레이저가 있는가? 있다면 KC 1·2급인가?</b><p>휴대용 레이저용품 KC 안전확인(1급·2급, 약 1mW 이하) 제품만. 경고 표시 확인.</p></div></div>
      <div class="rule"><span class="n">4</span><div><b>무선·충전 기기인가?</b><p>KC 적합성평가(무선)·KC 전기용품(충전기·배터리) 여부를 확인합니다.</p></div></div>
      <div class="rule"><span class="n">5</span><div><b>표시 문구가 맞는가?</b><p>조끼·마스크는 게임용·코스튬 표기, 레이저는 ‘만 19세 미만 사용 금지’·‘사람에게 향하지 마시오’.</p></div></div>
    </div>
  </div>

  <div class="blk">
    <div class="blk-h"><span class="no">04</span><h2>자주 묻는 질문</h2></div>
    <div class="faq">{faq_html}</div>
  </div>

  <div class="blk">
    <div class="blk-h"><span class="no">05</span><h2>법령 원문</h2></div>
    <div class="callout">
      <ul class="bul" style="margin:0">
        <li><a href="https://law.go.kr/" rel="nofollow noopener" target="_blank" style="text-decoration:underline">국가법령정보센터</a> — 총포·도검·화약류 등의 안전관리에 관한 법률 제11조, 같은 법 시행령 별표 5의2(모의총포 기준)</li>
        <li>전기생활용품안전법 — 휴대용 레이저용품 안전기준(부속서 46)</li>
      </ul>
    </div>
  </div>
  <div style="height:30px"></div>
</div>
</main>
'''
    nodes = [breadcrumb([("홈", "index.html"), ("안전 체크리스트", "safety.html")]), faq_node(SAFETY_FAQ)]
    save("safety.html", page("상품 등록·판매 안전 체크리스트 | 레이저태그샵", "레이저태그 액세서리 온라인 판매 가능 범위 — 총포 모양·발사체 없는 액세서리, 에어소프트건 컬러파트 완구 기준, 레이저 1·2급 KC, 모의총포·도검 금지.",
                             depth, "safety.html", body, active="safety", nodes=nodes,
                             keywords="레이저태그 합법, 모의총포 기준, 에어소프트건 컬러파트, 레이저 KC 1급 2급, 레이저태그 액세서리 법규"))


def build_arenas():
    depth = 0
    body = f'''<main id="main">
<section class="page-head">
  <div class="wrap">
    <nav class="crumbar" aria-label="위치"><a href="index.html">홈</a><span>›</span><b>경기장·번들·코스</b></nav>
    <p class="eyebrow">ARENAS · BUNDLES · COURSES</p>
    <h1>직영 경기장 4곳, 그리고 번들·코스</h1>
    <p>직영 경기장을 직접 운영하는 팀이 액세서리를 고릅니다. 경기장에서 쓰는 장비를 번들로 묶고, 단체·생일·기업 워크숍 코스까지 안내합니다.</p>
  </div>
</section>
<div class="wrap">
  <div class="blk" style="margin-top:26px">
    <div class="blk-h"><span class="no">01</span><h2>직영 경기장 4곳</h2></div>
    {arena_cards()}
    <p class="pd-caption" style="margin-top:10px">매장 요금·예약은 레이저태그스포츠(lasertag.kr) 또는 전화 {TEL}에서 확인할 수 있습니다. 운영 시간은 시즌·매장 사정으로 바뀔 수 있습니다.</p>
  </div>

  <div class="blk" id="bundles">
    <div class="blk-h"><span class="no">02</span><h2>장비 + 액세서리 번들</h2></div>
    {bundle_cards(depth)}
  </div>

  <div class="blk" id="courses">
    <div class="blk-h"><span class="no">03</span><h2>단체·생일·기업 워크숍 코스</h2></div>
    {program_cards()}
    <p class="pd-caption" style="margin-top:10px">예약·요금은 레이저태그스포츠(lasertag.kr) 또는 {TEL}으로 문의해 주세요. 출장은 장소·인원·시간에 맞춰 견적을 안내합니다.</p>
  </div>

  <div class="blk" id="gallery">
    <div class="blk-h"><span class="no">04</span><h2>행사·경기 사진 (사진 자리)</h2></div>
    {gallery_html(light=True)}
    <p class="pd-caption" style="margin-top:10px">직영 경기장의 실제 행사·단체·게임 사진이 준비되면 이 자리에 교체합니다. 권장 규격: 1200×800 · WebP.</p>
  </div>

  <div class="blk">
    <div class="blk-h"><span class="no">05</span><h2>현장 테스트 기준</h2></div>
    <div class="rule-list">
      <div class="rule"><span class="n">A</span><div><b>배터리 지속·충전</b><p>주말 운영에서 하루를 버티는지, 충전 시간은 얼마나 걸리는지 봅니다.</p></div></div>
      <div class="rule"><span class="n">B</span><div><b>그립·커버·연결부 파손</b><p>반복 사용에서 먼저 마모되는 부분이 있는지 봅니다.</p></div></div>
      <div class="rule"><span class="n">C</span><div><b>QR 판독</b><p>실내 조명·야외 햇빛에서 QR이 잘 읽히는지 봅니다.</p></div></div>
      <div class="rule"><span class="n">D</span><div><b>수류탄 내구성 · 장착 흔들림</b><p>뛰어다니는 경기 중에도 장착이 흔들리지 않는지 봅니다.</p></div></div>
    </div>
  </div>

  <div class="band" style="margin:30px 0 26px">
    <div><p class="eyebrow">NEXT STEP</p><h2>번들·코스 견적 문의</h2><p>품목·수량·사용 일정을 보내주시면 확인 후 회신드립니다.</p></div>
    <div class="band-actions"><a class="btn btn-volt" href="bulk.html">문의 폼 열기 →</a><a class="btn btn-ghost" href="tel:{TEL}">전화 {TEL}</a></div>
  </div>
</div>
</main>
'''
    nodes = [breadcrumb([("홈", "index.html"), ("경기장·번들·코스", "arenas.html")])]
    save("arenas.html", page("직영 경기장 4곳·장비 번들·단체·생일·기업 워크숍 코스 | 레이저태그샵", "대전 오월드점·은행점, 부산 광안점·서면점 직영 경기장 4곳과 장비+액세서리 번들, 생일·단체·기업 워크숍·지자체 축제 코스 안내.",
                             depth, "arenas.html", body, active="arenas", nodes=nodes,
                             keywords="대전 레이저태그, 레이저태그 생일파티, 레이저태그 기업 워크숍, 레이저태그 단체, 레이저태그 장비 번들"))


def build_guides_index():
    depth = 1
    rows = "\n".join(f'''<a class="grow" href="{g["slug"]}.html">
  <span class="tag">{e(g["tag"])}</span>
  <h3>{e(g["title"])}</h3>
  <p>{e(g["dek"])}</p>
</a>''' for g in GUIDES)
    body = f'''<main id="main">
<section class="page-head">
  <div class="wrap">
    <nav class="crumbar" aria-label="위치"><a href="../index.html">홈</a><span>›</span><b>가이드</b></nav>
    <p class="eyebrow">GUIDE · 가이드</p>
    <h1>사기 전에 읽어 볼 것</h1>
    <p>레이저태그 액세서리의 용도·법규·현장 경험을 질문 형식으로 정리했습니다.</p>
  </div>
</section>
<div class="wrap">
  <div class="glist" style="margin:24px 0 26px">
{rows}
  </div>
</div>
</main>
'''
    nodes = [breadcrumb([("홈", "index.html"), ("가이드", "guides/index.html")]),
             {"@type": "ItemList", "name": "가이드", "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "name": g["title"], "url": BASE + "guides/" + g["slug"] + ".html"}
                 for i, g in enumerate(GUIDES)]}]
    save("guides/index.html", page("가이드 | 레이저태그샵", "레이저태그 액세서리 가이드 — 스마트 수류탄 가격, 전술 조끼·파우치, 컬러파트 규정, 배터리·소모품, 대전 레이저태그 안내.",
                                   depth, "guides/index.html", body, active="guides", nodes=nodes,
                                   keywords="레이저태그 가이드, 레이저태그 액세서리, 대전 레이저태그, 레이저태그 스마트 수류탄 가격"))


def build_guide(g):
    depth = 1
    rel = [BY[s] for s in g["related"] if s in BY]
    rel_cards = "\n".join(pcard(p, depth) for p in rel)
    faq_html = "\n".join(f'<details{ " open" if i == 0 else "" }><summary>{e(qq)}</summary><div class="a">{e(aa)}</div></details>' for i, (qq, aa) in enumerate(g["faq"]))
    others = [x for x in GUIDES if x["slug"] != g["slug"]][:3]
    others_html = "\n".join(f'<a class="grow" href="{x["slug"]}.html"><span class="tag">{e(x["tag"])}</span><h3>{e(x["title"])}</h3><p>{e(x["dek"])}</p></a>' for x in others)
    cta_btn = f'<a class="btn btn-volt" href="../p/{rel[0]["slug"]}.html">관련 상품 보기 →</a>' if rel else '<a class="btn btn-volt" href="../shop/index.html">전체상품 보기 →</a>'
    body = f'''<main id="main">
<div class="page-head-lite"><div class="wrap"><nav class="crumbar" aria-label="위치"><a href="../index.html">홈</a><span>›</span><a href="index.html">가이드</a><span>›</span><b>{e(g["tag"].split("·")[-1].strip())}</b></nav></div></div>
<article class="article">
  <p class="meta"><span>{e(g["tag"])}</span><span>발행 2026-12-29</span><span>주식회사 세보에너지 레이저태그샵</span></p>
  <h1>{e(g["title"])}</h1>
  <p class="dek">{e(g["dek"])}</p>
  {g["body"]}
  <h2><span class="n">FAQ</span>자주 묻는 질문</h2>
  <div class="faq">{faq_html}</div>
  <div class="cta-box">
    <div><b>관련 상품 보기</b><span>가격 문의 · 직영 경기장에서 먼저 써 봅니다</span></div>
    {cta_btn}
  </div>
  <div class="related">
    <div class="sec-head"><div><p class="eyebrow">RELATED · 관련 상품</p><h2>이 글의 품목</h2></div></div>
    <div class="pgrid">
{rel_cards}
    </div>
  </div>
  <h2><span class="n">MORE</span>다른 가이드</h2>
  <div class="glist">
{others_html}
  </div>
  <p class="src">{e(g["src"])} 이 글은 2026-12-29 기준으로 작성했습니다. {COMPANY} · {ADDR} · {TEL} · {EMAIL}</p>
</article>
</main>
'''
    nodes = [
        breadcrumb([("홈", "index.html"), ("가이드", "guides/index.html"), (g["title"], "guides/" + g["slug"] + ".html")]),
        {"@type": "Article", "headline": g["title"], "description": g["desc"], "datePublished": DATE, "dateModified": DATE,
         "inLanguage": "ko", "author": {"@type": "Organization", "name": COMPANY},
         "publisher": {"@id": BASE + "#org"}, "mainEntityOfPage": BASE + "guides/" + g["slug"] + ".html"},
        faq_node(g["faq"]),
    ]
    save("guides/" + g["slug"] + ".html", page(g["title"] + " | 레이저태그샵", g["desc"], depth, "guides/" + g["slug"] + ".html",
                                                body, active="guides", nodes=nodes, keywords=g["keywords"], og_type="article"))


def build_404():
    body = '''<main id="main"><div class="wrap err">
<b>404</b><h1>페이지를 찾을 수 없습니다</h1>
<p>주소가 바뀌었거나 아직 준비 중인 페이지입니다.</p>
<a class="btn btn-dark" href="index.html">홈으로 가기</a>
</div></main>
'''
    save("404.html", page("페이지를 찾을 수 없습니다 | 레이저태그샵", "페이지를 찾을 수 없습니다.", 0, "404.html", body, active=""))


def build_sitemap():
    urls = [("index.html", 1.0), ("shop/index.html", 0.9), ("arenas.html", 0.8), ("brands.html", 0.6),
            ("safety.html", 0.7), ("bulk.html", 0.7), ("guides/index.html", 0.7)]
    for c in CATS:
        urls.append(("c/" + c["slug"] + ".html", 0.8))
    for p in PRODUCTS:
        urls.append(("p/" + p["slug"] + ".html", 0.7))
    for g in GUIDES:
        urls.append(("guides/" + g["slug"] + ".html", 0.7))
    items = "\n".join(f'  <url><loc>{BASE}{path}</loc><lastmod>{DATE}</lastmod><priority>{pri}</priority></url>' for path, pri in urls)
    xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{items}
</urlset>
'''
    save("sitemap.xml", xml)


def build_llms():
    lines = []
    lines.append(f"# {SITE_NAME} — 레이저태그 액세서리 스토어 (비공개 미리보기)")
    lines.append("")
    lines.append("> 직영 경기장 4곳(대전 오월드·은행, 부산 광안·서면)을 직접 운영하는 주식회사 세보에너지가 만든 레이저태그 전용 액세서리 스토어. 2026-12-29 현재 비공개 미리보기이며, 상품·가격이 확정되기 전에는 검색 노출하지 않습니다. 모든 상품 이미지는 연출용 일러스트입니다.")
    lines.append("")
    lines.append("## 기본 정보")
    lines.append(f"- 사이트: {BASE}")
    lines.append("- 운영: 주식회사 세보에너지")
    lines.append(f"- 주소: {ADDR}")
    lines.append(f"- 전화: {TEL}")
    lines.append(f"- 이메일: {EMAIL}")
    lines.append("- 상태: 비공개 미리보기 (noindex, robots Disallow: /)")
    lines.append("- 가격 원칙: 원가·관세·부가세·배송비 확인 전에는 판매가를 표시하지 않음(‘가격 문의’). 원천사 공개 참고가만 USD로 병기.")
    lines.append("")
    lines.append("## 카테고리")
    for c in CATS:
        n = sum(1 for p in PRODUCTS if p["cat"] == c["slug"])
        lines.append(f"- {c['name']} ({n}종): {BASE}c/{c['slug']}.html — {c['desc']}")
    lines.append("")
    lines.append("## 상품 목록 (가격 미정 · 가격 문의)")
    for p in PRODUCTS:
        usd = f" / 원천사 공개 참고가 US${p['usd']}" if p["usd"] else ""
        lines.append(f"- {p['name']} [{CAT[p['cat']]['name']}] — {p['price']}{usd} — {BASE}p/{p['slug']}.html")
    lines.append("")
    lines.append("## 가이드")
    for g in GUIDES:
        lines.append(f"- {g['title']} — {BASE}guides/{g['slug']}.html")
    lines.append("")
    lines.append("## 안전·법규 요약 (2026-12-29 조회)")
    lines.append("- 총포 모양·발사체가 없는 파우치·벨트·케이스·배터리·패치·커버는 총포·도검·화약류에 해당하지 않음. 조끼는 게임용·코스튬 표기(방탄·방검 표기 금지).")
    lines.append("- 에어소프트건은 컬러파트(주황·빨강·파랑 등 고시인성)가 있는 완구형만: 발사체 지름 5.7mm 이상 · 무게 0.2g 이하 · 운동에너지 0.02kgf·m 이하 · 앞부분 둥금 · 90dB 이하 · 가연성 불꽃 없음.")
    lines.append("- 레이저포인터·조준기는 전기생활용품안전법상 휴대용 레이저용품 KC 안전확인 1급·2급(약 1mW 이하)만.")
    lines.append("- 모의총포·도검·전자충격기·분사기·개조는 취급하지 않음.")
    lines.append(f"- 전체: {BASE}safety.html")
    lines.append("")
    lines.append("## 직영 경기장 4곳")
    for a in ARENAS:
        lines.append(f"- {a['city']} {a['name']} ({a['bd']}): {a['adr']}")
    lines.append("")
    lines.append("## 자주 묻는 질문")
    for qq, aa in HOME_FAQ:
        lines.append(f"- Q: {qq}\n  A: {aa}")
    lines.append("")
    lines.append("## 주요 페이지")
    lines.append(f"- 홈: {BASE}")
    lines.append(f"- 전체상품: {BASE}shop/index.html")
    lines.append(f"- 경기장·번들·코스: {BASE}arenas.html")
    lines.append(f"- 브랜드관: {BASE}brands.html")
    lines.append(f"- 안전 체크리스트: {BASE}safety.html")
    lines.append(f"- 공동구매·도매·입점 문의: {BASE}bulk.html")
    lines.append(f"- 가이드: {BASE}guides/index.html")
    lines.append("")
    lines.append("## 주의")
    lines.append("- 이 사이트는 비공개 미리보기입니다. 외부 홍보·인용·색인하지 마세요.")
    lines.append("- 가격은 ‘가격 문의’ 상태이며, 임의로 추정하지 마세요.")
    save("llms.txt", "\n".join(lines) + "\n")


def main():
    art.write_all(ROOT, PRODUCTS, CATS)
    build_home()
    build_shop()
    for c in CATS:
        build_category(c)
    for p in PRODUCTS:
        build_product(p)
    build_brands()
    build_bulk()
    build_safety()
    build_arenas()
    build_guides_index()
    for g in GUIDES:
        build_guide(g)
    build_404()
    build_sitemap()
    build_llms()
    print("built:", 1 + 1 + len(CATS) + len(PRODUCTS) + 5 + len(GUIDES) + 1, "pages; products:", len(PRODUCTS), "guides:", len(GUIDES))


if __name__ == "__main__":
    main()
