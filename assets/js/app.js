/* 레이저태그샵 — 공통 스크립트: 드로어, 복사·토스트, 상품 필터, 문의 폼(mailto) */
(function () {
  'use strict';
  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }

  /* ---------- 드로어 ---------- */
  var drawer = $('#drawer');
  function openDrawer(focusSearch) {
    if (!drawer) return;
    drawer.classList.add('open');
    drawer.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    if (focusSearch) {
      var input = drawer.querySelector('input[name="q"]');
      if (input) setTimeout(function () { input.focus(); }, 80);
    }
  }
  function closeDrawer() {
    if (!drawer) return;
    drawer.classList.remove('open');
    drawer.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }
  $$('[data-drawer-open]').forEach(function (b) {
    b.addEventListener('click', function (ev) {
      ev.preventDefault();
      openDrawer(b.getAttribute('data-drawer-open') === 'search');
    });
  });
  $$('[data-drawer-close]').forEach(function (b) { b.addEventListener('click', closeDrawer); });
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') closeDrawer(); });

  /* ---------- 토스트 ---------- */
  var toast = $('#toast'), toastTimer;
  function showToast(msg) {
    if (!toast) return;
    toast.textContent = msg;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('show'); }, 2400);
  }

  /* ---------- 복사 버튼 [data-copy] ---------- */
  function fallbackCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.style.position = 'fixed';
    ta.style.top = '-1000px';
    ta.setAttribute('readonly', '');
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand('copy'); } catch (err) {}
    document.body.removeChild(ta);
  }
  document.addEventListener('click', function (ev) {
    var btn = ev.target.closest ? ev.target.closest('[data-copy]') : null;
    if (!btn) return;
    var text = btn.getAttribute('data-copy') || '';
    if (!text) return;
    var done = function () {
      showToast(btn.getAttribute('data-copy-msg') || '복사했습니다. 메일·문자·카카오톡에 붙여넣어 주세요.');
      if (btn.hasAttribute('data-copy-keep')) return;
      var origin = btn.getAttribute('data-label') || btn.textContent;
      btn.setAttribute('data-label', origin);
      btn.textContent = btn.getAttribute('data-copy-done') || '복사 완료 ✓';
      setTimeout(function () { btn.textContent = btn.getAttribute('data-label') || origin; }, 1900);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { fallbackCopy(text); done(); });
    } else { fallbackCopy(text); done(); }
  });

  /* ---------- 상품 목록 필터·검색 ---------- */
  var grid = $('#pgrid');
  if (grid) {
    var cards = $$('.pc', grid);
    var chips = $$('.fchip');
    var qInput = $('#shop-q');
    var cnt = $('#result-count');
    var nores = $('#noresult');
    var params = new URLSearchParams(location.search);
    var state = { cat: params.get('cat') || 'all', q: params.get('q') || '' };
    if (qInput) qInput.value = state.q;

    var apply = function (push) {
      var n = 0;
      var q = state.q.toLowerCase();
      cards.forEach(function (card) {
        var okCat = state.cat === 'all' || card.getAttribute('data-cat') === state.cat;
        var hay = (card.getAttribute('data-q') || '').toLowerCase();
        var okQ = !q || hay.indexOf(q) > -1;
        var vis = okCat && okQ;
        card.style.display = vis ? '' : 'none';
        card.hidden = !vis;
        if (vis) n++;
      });
      chips.forEach(function (ch) {
        var on = ch.getAttribute('data-cat') === state.cat;
        ch.classList.toggle('on', on);
        ch.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
      if (cnt) cnt.textContent = String(n);
      if (nores) nores.classList.toggle('show', n === 0);
      if (push) {
        try {
          var url = new URL(location.href);
          if (state.cat === 'all') url.searchParams.delete('cat'); else url.searchParams.set('cat', state.cat);
          if (state.q) url.searchParams.set('q', state.q); else url.searchParams.delete('q');
          history.replaceState(null, '', url.toString());
        } catch (err) {}
      }
    };
    chips.forEach(function (ch) {
      ch.addEventListener('click', function () {
        state.cat = ch.getAttribute('data-cat');
        apply(true);
      });
    });
    var form = $('#shop-form');
    if (form) form.addEventListener('submit', function (ev) { ev.preventDefault(); state.q = (qInput.value || '').trim(); apply(true); });
    if (qInput) qInput.addEventListener('input', function () { state.q = qInput.value.trim(); apply(false); });
    apply(false);
  }

  /* ---------- 공동구매·도매·입점 문의 폼 → mailto + 복사 ---------- */
  var bform = $('#bulk-form');
  if (bform) {
    var mail = $('#bulk-mail'), copyBtn = $('#bulk-copy'), status = $('#bulk-status');
    var collect = function () {
      var type = (bform.querySelector('input[name="btype"]:checked') || {}).value || '공동구매';
      var v = function (id) { var el = $('#' + id); return el ? el.value.trim() : ''; };
      var lines = [
        '[레이저태그샵 문의] ' + type,
        '유형: ' + type,
        '단체·업체명: ' + (v('b-org') || '-'),
        '담당자: ' + (v('b-name') || '-'),
        '연락처: ' + (v('b-phone') || '-'),
        '이메일: ' + (v('b-email') || '-'),
        '품목·수량: ' + (v('b-items') || '-'),
        '요청사항: ' + (v('b-note') || '-')
      ];
      return { type: type, text: lines.join('\n') };
    };
    var refresh = function () {
      var c = collect();
      if (mail) mail.href = 'mailto:a01041425098@gmail.com?subject=' + encodeURIComponent('[레이저태그샵 ' + c.type + ' 문의]') + '&body=' + encodeURIComponent(c.text);
      if (copyBtn) copyBtn.setAttribute('data-copy', c.text);
    };
    bform.addEventListener('input', function () { refresh(); if (status) status.textContent = ''; });
    bform.addEventListener('submit', function (ev) { ev.preventDefault(); refresh(); if (mail) location.href = mail.href; });
    refresh();
  }
})();
