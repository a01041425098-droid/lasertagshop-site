# 레이저태그샵 (lasertagshop-site) — 비공개 미리보기

레이저태그 전용 장비·충전 소모품·게임 확장 액세서리 스토어의 정적 미리보기 사이트입니다.
운영: 주식회사 세보에너지 · 대전광역시 대덕구 벚꽃길 116-1 · 1522-1506 · a01041425098@gmail.com

- 라이브 미리보기: https://a01041425098-droid.github.io/lasertagshop-site/
- 상태: **비공개 미리보기** — 모든 페이지 `noindex, nofollow`, `robots.txt` Disallow: /
- 상품·가격이 확정되기 전에는 외부 홍보·검색 노출하지 않습니다.

## 구조
- `index.html` — 홈 (히어로·카테고리·직영 경기장·번들·BEST·NEW·브랜드·공동구매·안전·사진 슬롯·리뷰·가이드·FAQ)
- `shop/index.html` — 전체 상품 (카테고리 필터·검색)
- `c/<cat>.html` — 카테고리 6종 (equipment·power·extension·tactical·protection·optics)
- `p/<slug>.html` — 상품 59종 상세 (가격 문의·확인 항목·안전 안내·관련 상품)
- `arenas.html` — 직영 경기장 4곳·번들·코스·사진 슬롯·현장 테스트 기준
- `brands.html`, `bulk.html`(공동구매·도매·입점 문의 폼), `safety.html`(법규 안전 체크리스트)
- `guides/index.html`, `guides/<slug>.html` — 가이드 5편
- `sitemap.xml`, `llms.txt`, `robots.txt`
- `assets/` — CSS·JS·Pretendard 서브셋·SVG 일러스트(전부 자체 제작)
- `data/products.json` — 상품 데이터 원본
- `tools/build.py`, `tools/art.py`, `tools/guides_content.py` — 정적 사이트 빌더

## 빌드
```
python3 tools/build.py
```
`tools/build.py`가 `data/products.json`과 `tools/guides_content.py`를 읽어 모든 HTML·`sitemap.xml`·`llms.txt`·SVG 일러스트를 다시 씁니다.

## 이미지 원칙
- 모든 상품·카테고리 그림은 `tools/art.py`의 도형으로만 그린 자체 제작 SVG 일러스트입니다. 타사 사진·로고 파일은 쓰지 않습니다.
- 각 그림에 "이미지는 연출용·실제 상품과 다를 수 있음" 표기를 넣습니다.

## 실제 사진 슬롯 (행사·경기 사진 도착 시 교체)
| 자리 | 파일 경로 | 권장 규격 |
|---|---|---|
| 홈 히어로 | `assets/img/photos/hero-arena.webp` | 1600×900 · WebP |
| 갤러리 01 대전 오월드점 야외 단체전 | `assets/img/photos/gallery-01-oworld-team.webp` | 1200×800 · WebP |
| 갤러리 02 대전 은행점 실내 경기 | `assets/img/photos/gallery-02-eunhaeng-indoor.webp` | 1200×800 · WebP |
| 갤러리 03 기업 워크숍 | `assets/img/photos/gallery-03-workshop.webp` | 1200×800 · WebP |
| 갤러리 04 생일파티 | `assets/img/photos/gallery-04-birthday.webp` | 1200×800 · WebP |
| 갤러리 05 지자체 축제 체험존 | `assets/img/photos/gallery-05-festival.webp` | 1200×800 · WebP |
| 갤러리 06 학교 출장 수업 | `assets/img/photos/gallery-06-outreach.webp` | 1200×800 · WebP |
| 상품 사진 | `assets/img/p/<slug>.webp` | 800×800 · WebP |

교체 위치는 HTML 안의 `<!-- PHOTO SLOT ... -->` 주석을 찾으면 됩니다.
