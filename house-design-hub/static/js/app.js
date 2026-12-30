/* Shared: theme toggle, mobile menu, language box + translation helpers. */
(function () {
  var HD = (window.HD = window.HD || {});
  HD.lang = 'en';
  HD.dict = {};

  // ---------- theme ----------
  var root = document.documentElement;
  var themeBtn = document.getElementById('themeBtn');
  function setTheme(t) {
    root.setAttribute('data-theme', t);
    try { localStorage.setItem('hd-theme', t); } catch (e) { }
    document.dispatchEvent(new CustomEvent('themechange', { detail: t }));
  }
  if (themeBtn) themeBtn.addEventListener('click', function () {
    setTheme(root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark');
  });

  // ---------- mobile menu ----------
  var menuBtn = document.getElementById('menuBtn'), nav = document.getElementById('nav');
  if (menuBtn) menuBtn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    menuBtn.setAttribute('aria-expanded', open);
  });

  // ---------- i18n ----------
  HD.t = function (k) { return HD.dict[k] != null ? HD.dict[k] : k; };

  HD.applyI18n = function (scope) {
    scope = scope || document;
    scope.querySelectorAll('[data-i18n]').forEach(function (el) {
      var k = el.getAttribute('data-i18n');
      if (HD.dict[k] == null) return;
      if (el.children.length) return; // element carries markup (icon / styled span): leave it; its text-only child span carries data-i18n
      el.textContent = HD.dict[k];
    });
    scope.querySelectorAll('[data-i18n-ph]').forEach(function (el) {
      var k = el.getAttribute('data-i18n-ph');
      if (HD.dict[k] != null) el.setAttribute('placeholder', HD.dict[k]);
    });
  };

  HD.setLang = function (lang) {
    return fetch('/api/i18n/' + lang).then(function (r) { return r.json(); }).then(function (data) {
      HD.lang = data.lang;
      HD.dict = data.t;
      root.setAttribute('lang', data.lang);
      root.setAttribute('dir', data.dir);
      try { localStorage.setItem('hd-lang', data.lang); } catch (e) { }
      document.querySelectorAll('.lang-btn').forEach(function (b) {
        var on = b.dataset.lang === data.lang;
        b.classList.toggle('active', on);
        b.setAttribute('aria-selected', on);
        if (on) { var cur = document.getElementById('langCurrent'); if (cur) { cur.textContent = (b.dataset.lang || '').toUpperCase(); var tg = document.getElementById('langToggle'); if (tg) tg.title = b.textContent; } }
      });
      HD.applyI18n();
      document.dispatchEvent(new CustomEvent('langchange', { detail: data.lang }));
    });
  };

  var langToggle = document.getElementById('langToggle'), langMenu = document.getElementById('langMenu');
  function langItems() { return Array.prototype.slice.call(document.querySelectorAll('.lang-btn')); }
  function closeLang(refocus) {
    if (!langMenu) return;
    langMenu.hidden = true; langToggle.setAttribute('aria-expanded', 'false');
    if (refocus) langToggle.focus();
  }
  function openLang() {
    langMenu.hidden = false; langToggle.setAttribute('aria-expanded', 'true');
    var cur = langMenu.querySelector('.lang-btn.active') || langItems()[0];
    if (cur) { cur.focus(); if (cur.scrollIntoView) cur.scrollIntoView({ block: 'nearest' }); }
  }
  if (langToggle) {
    langToggle.addEventListener('click', function (e) {
      e.stopPropagation();
      if (langMenu.hidden) openLang(); else closeLang();
    });
    langToggle.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); if (langMenu.hidden) openLang(); }
    });
    langMenu.addEventListener('keydown', function (e) {
      var items = langItems(), i = items.indexOf(document.activeElement);
      if (e.key === 'ArrowDown') { e.preventDefault(); items[(i + 1) % items.length].focus(); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); items[(i - 1 + items.length) % items.length].focus(); }
      else if (e.key === 'Home') { e.preventDefault(); items[0].focus(); }
      else if (e.key === 'End') { e.preventDefault(); items[items.length - 1].focus(); }
      else if (e.key === 'Tab') { closeLang(); }
    });
    document.addEventListener('click', function (e) { if (!e.target.closest('#langDd')) closeLang(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !langMenu.hidden) closeLang(true); });
  }
  // Language-prefixed URLs: / stays English, /hi/ is Hindi, /fr/ is French,
  // and so on. Picking a language navigates to the same page under that
  // language's prefix (shareable / bookmarkable); the URL prefix is the
  // source of truth and the server renders that language. localStorage
  // remains as a fallback when there is no prefix in the URL.
  HD.langCodes = function () {
    return Array.prototype.map.call(document.querySelectorAll('.lang-btn'), function (b) { return b.dataset.lang; });
  };
  HD.langUrl = function (lang) {
    var path = window.location.pathname;
    var codes = HD.langCodes();
    var first = path.replace(/^\//, '').split('/')[0];
    if (codes.indexOf(first) >= 0) {
      path = path.slice(first.length + 1) || '/';
      if (path.charAt(0) !== '/') path = '/' + path;
    }
    if (lang === 'en') return path + window.location.search + window.location.hash;
    return '/' + lang + (path === '/' ? '/' : path) + window.location.search + window.location.hash;
  };
  document.querySelectorAll('.lang-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      var lang = b.dataset.lang;
      closeLang(true);
      HD.setLang(lang);
      var target = HD.langUrl(lang);
      if (target !== window.location.pathname + window.location.search + window.location.hash) {
        window.location.href = target;
      }
    });
  });

  // ---------- formatting helpers ----------
  HD.money = function (inr) { return '₹' + (inr / 100000).toFixed(1) + ' L'; };
  HD.num = function (n) { return Number(n).toLocaleString(HD.lang === 'en' ? 'en-IN' : HD.lang); };
  HD.designName = function (m) {
    var s = HD.t('style.' + m.style);
    return HD.t('design_name')
      .replace('{style}', s).replace('{beds}', m.beds).replace('{floors}', m.floors)
      .replace('{w}', m.w).replace('{d}', m.d);
  };

  // ---------- styled file picks (Dec 2026, round 2) ----------
  // Studio file inputs sit inside a .file-pick label (the single styled
  // choose control; the native input is visually hidden). Show the
  // chosen file name beside the label; clear it when the pick is
  // emptied. Clicking the label re-opens the picker (the "change"
  // action). Single-file inputs only here; the workbench dropzones have
  // their own status line in tools-v1.js.
  document.querySelectorAll('.file-pick input[type="file"]').forEach(function (input) {
    input.addEventListener('change', function () {
      var wrap = input.closest('label');
      var name = wrap && wrap.parentElement ? wrap.parentElement.querySelector('[data-file-name]') : null;
      if (!name) { return; }
      var file = input.files && input.files[0];
      if (file) { name.textContent = file.name; name.hidden = false; }
      else { name.textContent = ''; name.hidden = true; }
    });
  });

  // ---------- tile hover preview (Dec 2026, round 2; modal tiles Dec 2026;
  // video tiles Dec 2026, 3D & Visualizations) ----------
  // Hovering an option/example tile pops up a large preview — the tile's
  // own still image, large, plus its full name — like the transition
  // tiles in the competitor video. Applies to the Furniture Visualizer
  // example thumbnails, the image-to-video transition tiles, every
  // Choose-modal option tile (design style, room type, space type,
  // lighting, kitchen elements, ...), and the inline panel tile grids
  // (Living Room Style, landscape / backyard styles, paint colours —
  // the "tiles" option groups, rendered as .opt-grid.opt-tiles).
  // Still image only, except tiles that carry data-video-src (the
  // transition / drone video tiles): those play their own video in the
  // popup, muted and looping — no animation is faked, only our own
  // videos are shown. Modal tiles live inside a <dialog> (top layer):
  // a body-level popup would render BELOW the dialog, so the shared div
  // is appended inside the tile's own dialog when there is one — it then
  // paints in the top layer, above the dialog content. Tiles without an
  // image (Model / ratio / count tiles, label-only lighting tiles) show
  // nothing. One shared div, positioned near the tile.
  (function () {
    var pop = null;
    /* Hero frame swap (Dec 2026, crawl): hovering a transition / drone
       tile swaps the main preview video ([data-hero-video]) to that
       tile's video at its mid-action frame, and restores the looping
       preview when the hover ends. The poster is set first so the frame
       shows at once; the video itself is paused on that frame. */
    var heroState = null;
    function heroSwap(videoSrc, posterSrc) {
      var hero = document.querySelector('[data-hero-video]');
      if (!hero || !videoSrc) { return; }
      if (!heroState) {
        var srcEl = hero.querySelector('source');
        heroState = {
          src: hero.currentSrc || (srcEl && srcEl.src) || '',
          poster: hero.getAttribute('poster') || '',
          wasPlaying: !hero.paused,
          time: hero.currentTime || 0
        };
      }
      hero.pause();
      if (posterSrc) { hero.setAttribute('poster', posterSrc); }
      hero.src = videoSrc;
      hero.load();
      var onMeta = function () {
        hero.removeEventListener('loadedmetadata', onMeta);
        try { hero.currentTime = Math.min(hero.duration * 0.5, Math.max(0, hero.duration - 0.1)); } catch (e) {}
        hero.pause();
      };
      hero.addEventListener('loadedmetadata', onMeta);
    }
    function heroRestore() {
      var hero = document.querySelector('[data-hero-video]');
      if (!hero || !heroState) { return; }
      var state = heroState; heroState = null;
      hero.pause();
      hero.setAttribute('poster', state.poster);
      hero.src = state.src;
      hero.load();
      var onMeta = function () {
        hero.removeEventListener('loadedmetadata', onMeta);
        try { hero.currentTime = state.time; } catch (e) {}
        if (state.wasPlaying) { hero.play().catch(function () {}); }
      };
      hero.addEventListener('loadedmetadata', onMeta);
    }
    var popTile = null;
    var popTop = 0;
    var popLeft = 0;
    function hide() { if (pop) { pop.remove(); pop = null; } popTile = null; heroRestore(); }
    /* Scroll-away hide (Dec 2026): the panel / page scroll with smooth
       behaviour and scroll anchoring can jitter a few px for a second
       after a scrollIntoView, and the hero video swap nudges it again.
       A bare scroll listener hid the popup on that jitter — the 7th
       transition tile (Workers Timelapse, below the fold) flashed and
       vanished. Only hide when the tile has really moved away from
       under the pointer (> 8px); jitter is ignored. */
    function hideOnScroll() {
      if (!pop || !popTile) { hide(); return; }
      var r = popTile.getBoundingClientRect();
      if (Math.abs(r.top - popTop) > 8 || Math.abs(r.left - popLeft) > 8) { hide(); }
    }
    function show(tile) {
      var img = tile.querySelector('img');
      if (!img || !img.getAttribute('src')) { return; }
      var nameEl = tile.querySelector('figcaption') || tile.querySelector('span:not(.wb-pick-sub)') || tile.querySelector('span:last-child');
      var name = nameEl ? nameEl.textContent.trim() : (img.getAttribute('alt') || '');
      if (!name) { return; }
      hide();
      pop = document.createElement('div');
      pop.className = 'tile-preview-pop';
      var videoSrc = tile.getAttribute('data-video-src');
      if (videoSrc) {
        heroSwap(videoSrc, tile.getAttribute('data-poster'));
        var popVideo = document.createElement('video');
        popVideo.src = videoSrc; popVideo.poster = tile.getAttribute('data-poster') || img.src;
        popVideo.autoplay = true; popVideo.muted = true; popVideo.loop = true; popVideo.playsInline = true;
        pop.appendChild(popVideo);
      } else {
        var popImg = document.createElement('img');
        popImg.src = img.src; popImg.alt = img.alt || name;
        pop.appendChild(popImg);
      }
      var popName = document.createElement('span');
      popName.textContent = name;
      pop.appendChild(popName);
      var host = tile.closest('dialog') || document.body;
      host.appendChild(pop);
      var rect = tile.getBoundingClientRect();
      var w = 235, h = pop.offsetHeight || 255;
      var left = rect.left + rect.width / 2 - w / 2;
      left = Math.max(8, Math.min(left, window.innerWidth - w - 8));
      var top = rect.top - h - 10;
      if (top < 8) { top = rect.bottom + 10; }
      /* Dec 2026, visual check: a tile near the viewport bottom pushed
         the popup below the fold — clamp it inside the viewport. */
      if (top + h > window.innerHeight - 8) { top = Math.max(8, window.innerHeight - h - 8); }
      pop.style.left = left + 'px';
      pop.style.top = top + 'px';
      popTile = tile;
      popTop = rect.top;
      popLeft = rect.left;
    }
    document.querySelectorAll('.wb-furniture-thumbs figure, .room-transition-tile, .room-motion-tile, .tool-modal .wb-pick-tile, .opt-grid.opt-tiles .wb-color-tile').forEach(function (tile) {
      tile.addEventListener('mouseenter', function () { show(tile); });
      tile.addEventListener('mouseleave', hide);
    });
    window.addEventListener('scroll', hideOnScroll, true);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { hide(); } });
  })();

  var saved = 'en';
  try { saved = localStorage.getItem('hd-lang') || 'en'; } catch (e) { }
  var urlLang = (document.documentElement.getAttribute('lang') || '').slice(0, 2);
  if (urlLang && HD.langCodes().indexOf(urlLang) >= 0) saved = urlLang;
  HD.ready = HD.setLang(saved);
})();