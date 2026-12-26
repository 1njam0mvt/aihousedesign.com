/* AI House Design — video tool pages (tools-v1.js)
   Client-side behaviour for the tool landing pages. Everything runs in
   the visitor's browser: uploads are previewed with FileReader, option
   pickers change real state, and the Generate button submits the
   workbench form (#photoForm) to the site's Pollinations photo
   workflow (/api/generate/image, handled by studio-images.js) — the
   result is a real generated image, never a faked preview. The
   before/after divider is dragged by the on-image circular handle
   (or arrow keys); there is no visible range track under the image. */

(function () {
  'use strict';

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  /* ---- Option pickers: single-select button groups ---- */
  $all('[data-opt-group]').forEach(function (group) {
    var buttons = $all('.opt-btn', group);
    var isMulti = group.getAttribute('data-multi') === 'true';
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        if (isMulti) {
          /* Multi-select (paint areas, Dec 2026): toggle this pill only,
             like the competitor's checkboxes; the joined list is the value. */
          btn.setAttribute('aria-pressed', btn.getAttribute('aria-pressed') === 'true' ? 'false' : 'true');
          var vals = $all('.opt-btn[aria-pressed="true"]', group).map(function (b) { return b.getAttribute('data-value') || b.textContent.trim(); });
          group.setAttribute('data-value', vals.join(', '));
          return;
        }
        buttons.forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
        btn.setAttribute('aria-pressed', 'true');
        /* Dec 2026, N5: the same transition tiles render in two tab
           panels (Image to Video + Transition) — mirror the pressed
           state across every group that carries a button with the same
           data-sync-value, so the two groups can never disagree. */
        var syncVal = btn.getAttribute('data-sync-value');
        if (syncVal) {
          $all('[data-opt-group]').forEach(function (g) {
            var twin = g.querySelector('.opt-btn[data-sync-value="' + syncVal + '"]');
            if (!twin) { return; }
            $all('.opt-btn', g).forEach(function (b) { b.setAttribute('aria-pressed', b === twin ? 'true' : 'false'); });
          });
        }
        group.setAttribute('data-value', btn.getAttribute('data-value') || btn.textContent.trim());
        var summary = document.querySelector('[data-summary-for="' + group.getAttribute('data-opt-group') + '"]');
        if (summary) { summary.textContent = btn.textContent.trim(); }
      });
    });
  });

  /* ---- Hero preview swap on tab change (Image to Video, Dec 2026,
     visual check): switching tabs swaps the hero preview to the newly
     active tab's selected tile video — the Drone tab shows a different
     room than the Transition tab, like the competitor. The pressed
     tile in the newly shown panel decides the clip (falling back to
     any pressed tile). Respects the Background Music toggle. ---- */
  function swapHeroToActiveTab() {
    var hero = document.querySelector('[data-hero-video]');
    if (!hero) { return; }
    var activePanel = document.querySelector('[data-tab-panel]:not([hidden])');
    var tile = (activePanel && activePanel.querySelector('.opt-btn.wb-color-tile[aria-pressed="true"][data-video-src]'))
      || document.querySelector('.opt-btn.wb-color-tile[aria-pressed="true"][data-video-src]');
    if (!tile) { return; }
    var music = document.querySelector('[data-music-toggle]');
    hero.muted = !(music && music.checked);
    var poster = tile.getAttribute('data-poster');
    if (poster) { hero.setAttribute('poster', poster); }
    var src = tile.getAttribute('data-video-src');
    if (src && hero.getAttribute('src') !== src) { hero.src = src; hero.load(); }
    try { hero.currentTime = 0; } catch (e) {}
    hero.play().catch(function () {});
  }

  /* ---- Tabs (Design / Edit, Transition / Drone) ---- */
  $all('[data-tabs]').forEach(function (tabs) {
    var buttons = $all('[data-tab-btn]', tabs);
    var scope = tabs.closest('[data-tool-panel]') || document;
    var panels = $all('[data-tab-panel]', scope);
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        buttons.forEach(function (b) { b.setAttribute('aria-selected', 'false'); });
        btn.setAttribute('aria-selected', 'true');
        panels.forEach(function (p) { p.hidden = p.getAttribute('data-tab-panel') !== btn.getAttribute('data-tab-btn'); });
        swapHeroToActiveTab();
      });
    });
  });

  /* ---- Upload preview helper (Image to Video, Dec 2026): a chosen
     photo previews into the Before card ([data-chosen-image]) and,
     where the hero is a video, as the hero's poster — so the uploaded
     photo is visible in both places. Shared by the main upload strip
     ([data-upload]) and the tab upload cards ([data-panel-upload],
     e.g. the Drone tab's Upload Room Image). The panel cards only
     preview on pages with a [data-chosen-image] target (the tour
     page); the model-generator view uploads have no such target, so
     they keep their name-only behaviour. Returns false when there is
     nothing to preview. ---- */
  function previewUploadedPhoto(file) {
    if (!file || !/^image\//.test(file.type)) { return false; }
    if (file.size > 50 * 1024 * 1024) { return false; }
    var target = document.querySelector('[data-chosen-image]');
    if (!target) { return false; }
    var reader = new FileReader();
    reader.onload = function (e) {
      target.src = e.target.result; target.hidden = false;
      var hero = document.querySelector('[data-hero-video]');
      if (hero) {
        hero.setAttribute('poster', e.target.result); try { hero.pause(); } catch (err) {}
        /* Preview-image target (3D Showroom, Dec 27 2026): the chosen
           photo replaces the clip — hide the video so the photo is
           the preview, not a still stacked under it. */
        if (target.hasAttribute('data-preview-image')) { hero.hidden = true; }
      }
      var status = document.querySelector('[data-upload-status]');
      if (status) { status.hidden = false; status.textContent = 'Photo loaded. Choose your options, then press Generate.'; }
      var gen = document.querySelector('[data-generate]');
      if (gen) { gen.disabled = false; }
    };
    reader.readAsDataURL(file);
    return true;
  }

  /* ---- Upload: preview the visitor's own photo locally ---- */
  $all('[data-upload]').forEach(function (input) {
    var target = document.querySelector(input.getAttribute('data-upload'));
    var status = document.querySelector(input.getAttribute('data-status') || '[data-upload-status]');
    input.addEventListener('change', function () {
      var file = input.files && input.files[0];
      if (!file) { return; }
      if (!/^image\//.test(file.type)) {
        if (status) { status.hidden = false; status.textContent = 'That file is not an image. Please choose a JPG, PNG or WebP photo.'; }
        return;
      }
      /* The strip and modal promise "Max 50MB" — enforce it here so the
         claim is true (no server-side size limit is set). */
      if (file.size > 50 * 1024 * 1024) {
        if (status) { status.hidden = false; status.textContent = 'That file is over 50MB. Please choose a smaller photo.'; }
        return;
      }
      /* The strip's data-upload target IS [data-chosen-image]; the
         shared helper previews there and on the hero poster. */
      if (target) { previewUploadedPhoto(file); }
    });
  });

  /* ---- Upload trigger: the strip opens the "Choose an Image" modal ----
     Dec 2026 rebuild (competitor flow): clicking the strip opens the
     modal, NOT the native picker directly — the modal's Choose File
     buttons open the picker. Pages without the modal (no example
     images) fall back to opening the picker straight from the strip.
     The strip is keyboard-operable (role="button", tabindex="0").
     NOTE on the old click failure: the strip handler below was never
     the problem — studio-images.js disabled this input on load (see
     that file), and a disabled file input ignores input.click(). */
  $all('[data-upload-box]').forEach(function (box) {
    var input = box.querySelector('[data-upload]');
    var name = box.querySelector('[data-upload-name]');
    if (!input) { return; }
    var chooser = document.getElementById('choose-image-modal');
    function openChooser() {
      if (chooser && chooser.showModal) { chooser.showModal(); }
      else { input.click(); }
    }
    box.addEventListener('click', function (ev) {
      if (ev.target === input) { return; }
      openChooser();
    });
    box.addEventListener('keydown', function (ev) {
      if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); openChooser(); }
    });
    /* Drag-and-drop (Dec 2026, competitor parity): dropping a file on
       the box fills the hidden input and fires change, so the preview
       and file-name update run exactly as for a picked file. */
    box.addEventListener('dragover', function (ev) { ev.preventDefault(); box.classList.add('dragging'); });
    box.addEventListener('dragleave', function () { box.classList.remove('dragging'); });
    box.addEventListener('drop', function (ev) {
      ev.preventDefault();
      box.classList.remove('dragging');
      if (ev.dataTransfer && ev.dataTransfer.files && ev.dataTransfer.files.length) {
        input.files = ev.dataTransfer.files;
        input.dispatchEvent(new Event('change', { bubbles: true }));
      }
    });
    input.addEventListener('change', function () {
      var file = input.files && input.files[0];
      if (name) {
        if (file) { name.textContent = file.name; name.hidden = false; }
        else { name.hidden = true; }
      }
      /* A file picked from inside the modal closes it — the preview,
         file-name and status updates run in the change handler above. */
      if (file && chooser && chooser.open) { chooser.close(); }
    });
  });

  /* ---- Furniture / reference dropzones (Dec 2026, round 2) ----
     The native file input inside the dropzone label is visually hidden
     (tools-v1.css), so the styled label is the only choose control.
     After a pick, the status line under the label shows the chosen file
     name (one file) or count (several), and clears when the pick is
     emptied. The label still wraps the input, so clicking it re-opens
     the picker (that is the "change" action). */
  $all('.wb-furniture-upload input[type="file"], .wb-reference-upload input[type="file"]').forEach(function (input) {
    input.addEventListener('change', function () {
      var box = input.closest('.wb-furniture-upload, .wb-reference-upload');
      var status = box ? box.querySelector('[data-dropzone-status]') : null;
      if (!status) { return; }
      var n = input.files ? input.files.length : 0;
      if (n === 0) { status.textContent = ''; status.hidden = true; }
      else if (n === 1) { status.textContent = input.files[0].name; status.hidden = false; }
      else { status.textContent = n + ' images selected'; status.hidden = false; }
    });
  });

  /* ---- Before / after drag slider ----
     The divider is dragged by the on-image circular handle, or moved
     with the arrow keys (the slider is focusable, role="slider").
     There is no visible range track under the image. */
  $all('[data-ba-slider]').forEach(function (slider) {
    var after = $('.ba-after', slider);
    var handle = $('.ba-handle', slider);
    var setPos = function (pct) {
      pct = Math.max(0, Math.min(100, pct));
      if (after) { after.style.clipPath = 'inset(0 0 0 ' + pct + '%)'; }
      if (handle) { handle.style.left = pct + '%'; }
      slider.setAttribute('aria-valuenow', String(Math.round(pct)));
    };
    var fromEvent = function (ev) {
      var rect = slider.getBoundingClientRect();
      var x = (ev.touches ? ev.touches[0].clientX : ev.clientX) - rect.left;
      setPos((x / rect.width) * 100);
    };
    slider.addEventListener('pointerdown', function (ev) {
      ev.preventDefault();
      slider.classList.add('dragging');
      fromEvent(ev);
      var move = function (e) { fromEvent(e); };
      var up = function () { slider.classList.remove('dragging'); window.removeEventListener('pointermove', move); window.removeEventListener('pointerup', up); };
      window.addEventListener('pointermove', move);
      window.addEventListener('pointerup', up);
    });
    slider.addEventListener('keydown', function (ev) {
      var cur = parseFloat(slider.getAttribute('aria-valuenow')) || 50;
      if (ev.key === 'ArrowLeft' || ev.key === 'ArrowDown') { setPos(cur - 5); ev.preventDefault(); }
      else if (ev.key === 'ArrowRight' || ev.key === 'ArrowUp') { setPos(cur + 5); ev.preventDefault(); }
      else if (ev.key === 'Home') { setPos(0); ev.preventDefault(); }
      else if (ev.key === 'End') { setPos(100); ev.preventDefault(); }
    });
    setPos(50);
  });

  /* ---- Choose an image / Choose a room type modals ---- */
  $all('[data-open-modal]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var dlg = document.getElementById(btn.getAttribute('data-open-modal'));
      if (dlg && dlg.showModal) {
        dlg.showModal();
        /* "Choose an example image" lands on the Examples tab. */
        var tab = btn.getAttribute('data-open-tab');
        if (tab) {
          var tabBtn = dlg.querySelector('[data-choose-tab="' + tab + '"]');
          if (tabBtn) { tabBtn.click(); }
        }
      }
    });
  });
  /* ---- "Choose an Image" modal: Choose File opens the native picker ----
     Every [data-choose-file] button — the "Upload from your device" row
     AND the two empty states (Recent Uploads / Your designs) — triggers
     the page's hidden upload input. This site has no login and no
     private accounts, so there is no sign-in text or Log in button
     anywhere in the upload flow: Choose File is the replacement, in
     the exact spot the competitor puts its Log in button. */
  $all('[data-choose-file]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var input = document.querySelector('[data-upload]');
      if (!input) {
        /* No main upload input (3D Showroom, Dec 27 2026 — its uploads
           are tab-scoped panel inputs; same for 3D Model Generator's
           Image / Sketch uploads): use the first panel-upload input in
           a visible tab panel, so Choose File opens the picker for the
           tab the visitor is on — the main Image input on the Image
           tab, the Sketch input on the Sketch tab. */
        var panelInputs = document.querySelectorAll('[data-panel-upload]');
        for (var i = 0; i < panelInputs.length; i++) {
          var panel = panelInputs[i].closest('[data-tab-panel]');
          if (!panel || !panel.hidden) { input = panelInputs[i]; break; }
        }
      }
      if (input) { input.click(); }
    });
  });
  /* ---- "Choose an Image" modal tabs (Uploads / Designs / Examples) ---- */
  $all('[data-choose-tab]').forEach(function (tab) {
    tab.addEventListener('click', function () {
      var dlg = tab.closest('dialog');
      if (!dlg) { return; }
      var id = tab.getAttribute('data-choose-tab');
      $all('[data-choose-tab]', dlg).forEach(function (t) {
        t.setAttribute('aria-selected', t === tab ? 'true' : 'false');
      });
      $all('[data-choose-panel]', dlg).forEach(function (p) {
        p.hidden = p.getAttribute('data-choose-panel') !== id;
      });
      var foot = dlg.querySelector('[data-choose-foot]');
      if (foot) {
        foot.textContent = id === 'examples'
          ? 'Pick one of these ready-to-use examples.'
          : 'Choose a completed design to use as your input image.';
      }
    });
  });
  $all('[data-close-modal]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var dlg = btn.closest('dialog');
      if (dlg) { dlg.close(); }
    });
  });
  /* ---- Choose popups: close on click anywhere outside the popup
     (Dec 2026, owner rule) — clicking the backdrop (the dialog
     itself, outside its content) closes it, same as Cancel: pending
     picks are discarded, because tiles reset to the applied value
     when the modal opens. ---- */
  $all('dialog.tool-modal').forEach(function (dlg) {
    dlg.addEventListener('click', function (ev) {
      if (ev.target === dlg) { dlg.close(); }
    });
  });
  $all('[data-pick-image]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var src = btn.getAttribute('data-pick-image');
      var alt = btn.getAttribute('data-pick-alt') || 'Chosen example photo';
      var target = document.querySelector('[data-chosen-image]');
      if (target) {
        target.src = src; target.alt = alt; target.hidden = false;
        /* Preview-image target (3D Showroom, Dec 27 2026): the chosen
           photo replaces the clip — hide the video. */
        if (target.hasAttribute('data-preview-image')) {
          var hero = document.querySelector('[data-hero-video]');
          if (hero) { hero.hidden = true; }
        }
      }
      var status = document.querySelector('[data-upload-status]');
      if (status) { status.hidden = false; status.textContent = 'Example photo chosen: ' + alt + '. You can still upload your own photo instead.'; }
      var dlg = btn.closest('dialog');
      if (dlg) { dlg.close(); }
      var gen = document.querySelector('[data-generate]');
      if (gen) { gen.disabled = false; }
    });
  });
  $all('[data-pick-room]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var room = btn.getAttribute('data-pick-room');
      $all('[data-pick-room]').forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
      btn.setAttribute('aria-pressed', 'true');
      var out = document.querySelector('[data-room-output]');
      if (out) { out.textContent = room; }
      /* Room-type tiles (Dec 2026, round 2 — owner rule): the picker row
         shows the chosen room's thumbnail, like the competitor. A
         label-only tile (no fitting photo yet) falls back to the room's
         preset photo (data-fallback-src) — the row always shows a
         thumbnail, never a blank. */
      var thumb = document.querySelector('[data-room-thumb]');
      if (thumb) {
        var tileImg = btn.querySelector('img');
        if (tileImg) { thumb.src = tileImg.src; thumb.alt = tileImg.alt || ''; thumb.hidden = false; }
        else if (thumb.getAttribute('data-fallback-src')) { thumb.src = thumb.getAttribute('data-fallback-src'); thumb.alt = thumb.getAttribute('data-fallback-alt') || ''; thumb.hidden = false; }
        else { thumb.hidden = true; }
      }
      var dlg = btn.closest('dialog');
      if (dlg) { dlg.close(); }
    });
  });

  /* ---- Picker modals (Kitchen Design, Dec 2026): Lighting is a single
     pick, Kitchen Elements is multi-pick. A tile click only marks the
     pending selection; Confirm applies it to the panel row and the
     hidden [data-prompt-key] input (which feeds the prompt via
     collectPromptValues); Cancel closes without applying. When a picker
     modal opens, its tiles reset to the applied value so Cancel
     discards cleanly. ---- */
  function applyPickerValue(group, value, label) {
    var out = document.querySelector('[data-modal-output="' + group + '"]');
    if (out) { out.textContent = label; }
    var hidden = document.querySelector('input[data-prompt-key="' + group + '"]');
    if (hidden) {
      hidden.value = value;
      hidden.dispatchEvent(new Event('change', { bubbles: true }));
    }
  }
  $all('[data-open-modal]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var dlg = document.getElementById(btn.getAttribute('data-open-modal'));
      if (!dlg || !dlg.querySelector('[data-pick-option], [data-pick-element]')) { return; }
      var confirmBtn = dlg.querySelector('[data-confirm-modal]');
      if (!confirmBtn) { return; }
      var group = confirmBtn.getAttribute('data-confirm-modal');
      var hidden = document.querySelector('input[data-prompt-key="' + group + '"]');
      var applied = hidden ? hidden.value : 'None';
      if (dlg.querySelector('[data-pick-element]')) {
        var vals = applied === 'None' ? [] : applied.split(', ');
        $all('[data-pick-element]', dlg).forEach(function (b) {
          b.setAttribute('aria-pressed', vals.indexOf(b.getAttribute('data-value')) >= 0 ? 'true' : 'false');
        });
      } else {
        $all('[data-pick-option]', dlg).forEach(function (b) {
          b.setAttribute('aria-pressed', b.getAttribute('data-value') === applied ? 'true' : 'false');
        });
      }
    });
  });
  $all('[data-pick-option]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var dlg = btn.closest('dialog');
      if (!dlg) { return; }
      $all('[data-pick-option]', dlg).forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
      btn.setAttribute('aria-pressed', 'true');
    });
  });
  $all('[data-pick-element]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      btn.setAttribute('aria-pressed', btn.getAttribute('aria-pressed') === 'true' ? 'false' : 'true');
    });
  });
  $all('[data-confirm-modal]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var dlg = btn.closest('dialog');
      if (!dlg) { return; }
      var group = btn.getAttribute('data-confirm-modal');
      var value, label;
      if (dlg.querySelector('[data-pick-element]')) {
        var vals = $all('[data-pick-element][aria-pressed="true"]', dlg).map(function (b) { return b.getAttribute('data-value'); });
        value = vals.length ? vals.join(', ') : 'None';
        label = vals.length === 0 ? 'None' : (vals.length === 1 ? vals[0] : vals.length + ' elements selected');
      } else {
        var sel = dlg.querySelector('[data-pick-option][aria-pressed="true"]');
        value = sel ? sel.getAttribute('data-value') : 'None';
        label = value;
      }
      applyPickerValue(group, value, label);
      /* Picker-row thumbnail (Dec 2026, round 2 — owner rule): the row
         ALWAYS shows a thumbnail. The confirmed tile's image is shown
         when it has one; a tile with no photo ("None", or a label-only
         tile) falls back to the room's preset photo (data-fallback-src
         on the thumb) — never a blank row. Multi-pick uses the first
         picked tile that has a photo, else the fallback. */
      var thumb = document.querySelector('[data-modal-thumb="' + group + '"]');
      if (thumb) {
        var pickedImg = null;
        if (dlg.querySelector('[data-pick-element]')) {
          var withImg = $all('[data-pick-element][aria-pressed="true"]', dlg).map(function (b) { return b.querySelector('img'); }).filter(function (im) { return !!im; });
          pickedImg = withImg.length ? withImg[0] : null;
        } else if (sel) {
          pickedImg = sel.querySelector('img');
        }
        if (pickedImg) { thumb.src = pickedImg.src; thumb.alt = pickedImg.alt || ''; thumb.hidden = false; }
        else if (thumb.getAttribute('data-fallback-src')) { thumb.src = thumb.getAttribute('data-fallback-src'); thumb.alt = thumb.getAttribute('data-fallback-alt') || ''; thumb.hidden = false; }
        else { thumb.hidden = true; }
      }
      dlg.close();
    });
  });

  /* ---- AI Model Mini / Plus (Dec 2026, 20:20 IST, competitor
     pattern): inline stacked cards in the panel — no popup. A card
     click marks it selected (aria-pressed) and updates the hidden
     [data-prompt-key="model"] input (Plus by default). ---- */
  $all('[data-pick-model]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var wrap = btn.closest('.wb-ai-model');
      if (!wrap) { return; }
      wrap.querySelectorAll('[data-pick-model]').forEach(function (card) {
        card.setAttribute('aria-pressed', card === btn ? 'true' : 'false');
      });
      var input = wrap.querySelector('input[data-prompt-key="model"]');
      if (input) { input.value = btn.getAttribute('data-pick-model'); }
    });
  });

  /* ---- Ratio + count popup (Dec 2026, competitor pattern): the
     combined button opens ONE dialog with an Image Ratio grid and a
     Number of Images row. Tiles apply immediately (no Confirm): a ratio
     tile updates the hidden [data-prompt-key="ratio"] input — or the
     hidden aspect <select>, which keeps its animation-editor sync — and
     a count tile updates the hidden [data-prompt-key="count"] input;
     both refresh the combined button label ("Auto | 1", ratio only, or
     count only). The dialog closes on the X or an outside tap (generic
     tool-modal behaviour); picks are already applied, so there is
     nothing to discard. ---- */
  function refreshRatioCountLabel() {
    var label = document.querySelector('[data-ratio-count-label]');
    if (!label) { return; }
    var ratio = document.querySelector('input[data-prompt-key="ratio"], select[data-prompt-key="aspect"]');
    var count = document.querySelector('input[data-prompt-key="count"]');
    var parts = [];
    if (ratio && ratio.value) { parts.push(ratio.value); }
    if (count && count.value) { parts.push(count.value); }
    label.textContent = parts.join(' | ');
  }
  $all('[data-pick-ratio]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var dlg = btn.closest('dialog');
      if (!dlg) { return; }
      $all('[data-pick-ratio]', dlg).forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
      btn.setAttribute('aria-pressed', 'true');
      var value = btn.getAttribute('data-value');
      var hidden = document.querySelector('input[data-prompt-key="ratio"]');
      var sel = document.querySelector('select[data-prompt-key="aspect"]');
      if (hidden) { hidden.value = value; hidden.dispatchEvent(new Event('change', { bubbles: true })); }
      if (sel) { sel.value = value; sel.dispatchEvent(new Event('change', { bubbles: true })); }
      refreshRatioCountLabel();
    });
  });
  $all('[data-pick-count]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var dlg = btn.closest('dialog');
      if (!dlg) { return; }
      $all('[data-pick-count]', dlg).forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
      btn.setAttribute('aria-pressed', 'true');
      var hidden = document.querySelector('input[data-prompt-key="count"]');
      if (hidden) { hidden.value = btn.getAttribute('data-value'); hidden.dispatchEvent(new Event('change', { bubbles: true })); }
      refreshRatioCountLabel();
    });
  });

  /* ---- Virtual tour preview: canvas Ken Burns animation ---- */
  var tour = document.querySelector('[data-tour]');
  if (tour) {
    var canvas = tour.querySelector('[data-tour-canvas]');
    var ctx = canvas && canvas.getContext('2d');
    var beforeImg = new Image();
    var afterImg = new Image();
    var loaded = 0;
    var playing = false;
    var raf = null;
    var startAt = 0;
    var recorder = null;
    var chunks = [];
    var motion = 'push';
    var duration = 8;
    var mode = 'transition';
    var dayNight = false;
    var status = tour.querySelector('[data-tour-status]');
    var playBtn = tour.querySelector('[data-tour-play]');
    var recBtn = tour.querySelector('[data-tour-record]');

    beforeImg.src = tour.getAttribute('data-before-src');
    afterImg.src = tour.getAttribute('data-after-src');
    [beforeImg, afterImg].forEach(function (img) {
      img.onload = function () {
        loaded += 1;
        if (loaded === 2 && playBtn) { playBtn.disabled = false; drawFrame(0); }
      };
      img.onerror = function () { if (status) { status.textContent = 'Example photos could not be loaded. Check your connection and try again.'; } };
    });

    function smooth(x) { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); }
    function drawFrame(t) {
      if (!ctx) { return; }
      var w = canvas.width, h = canvas.height;
      var progress = Math.min(1, t / duration);
      var eased = smooth(progress);
      var zoom = 1 + 0.18 * eased;
      var panX = 0, panY = 0;
      if (motion === 'push') { zoom = 1 + 0.25 * eased; }
      else if (motion === 'pull') { zoom = 1.25 - 0.25 * eased; }
      else if (motion === 'pan' || motion === 'pan-right') { panX = -w * 0.06 * eased; }
      else if (motion === 'pan-left') { panX = w * 0.06 * eased; }
      else if (motion === 'move-up') { panY = h * 0.06 * eased; }
      else if (motion === 'move-down') { panY = -h * 0.06 * eased; }
      else if (motion === 'push-left') { zoom = 1 + 0.2 * eased; panX = w * 0.05 * eased; }
      else if (motion === 'push-right') { zoom = 1 + 0.2 * eased; panX = -w * 0.05 * eased; }
      ctx.fillStyle = '#111';
      ctx.fillRect(0, 0, w, h);
      var draw = function (img, alpha) {
        var iw = w * zoom, ih = h * zoom;
        ctx.globalAlpha = alpha;
        ctx.drawImage(img, (w - iw) / 2 + panX, (h - ih) / 2 + panY, iw, ih);
        ctx.globalAlpha = 1;
      };
      if (mode === 'transition') {
        var fade = smooth((progress - 0.45) / 0.2);
        draw(beforeImg, 1);
        if (fade > 0) { draw(afterImg, fade); }
      } else {
        draw(beforeImg, 1);
      }
      if (dayNight) {
        var night = Math.sin(progress * Math.PI);
        ctx.fillStyle = 'rgba(10, 20, 60, ' + (0.35 * night).toFixed(3) + ')';
        ctx.fillRect(0, 0, w, h);
      }
    }
    function tick(now) {
      if (!playing) { return; }
      var t = (now - startAt) / 1000;
      if (t >= duration) { drawFrame(duration); stopTour(); return; }
      drawFrame(t);
      raf = requestAnimationFrame(tick);
    }
    function stopTour() {
      playing = false;
      if (raf) { cancelAnimationFrame(raf); raf = null; }
      if (playBtn) { playBtn.textContent = 'Play preview'; }
      if (status) { status.textContent = 'Preview finished. This is a silent in-browser preview of the example photos — no video file was created and nothing was uploaded.'; }
    }
    if (playBtn) {
      playBtn.addEventListener('click', function () {
        if (playing) { stopTour(); return; }
        playing = true;
        startAt = performance.now();
        playBtn.textContent = 'Stop preview';
        if (status) { status.textContent = 'Playing preview… ' + motion + ', ' + duration + ' seconds, ' + mode + ' mode.'; }
        raf = requestAnimationFrame(tick);
      });
    }
    $all('[data-tour-motion]', tour).forEach(function (sel) {
      sel.addEventListener('change', function () { motion = sel.value; drawFrame(0); });
    });
    $all('[data-tour-duration]', tour).forEach(function (sel) {
      sel.addEventListener('change', function () { duration = Number(sel.value); });
    });
    $all('[data-tour-mode]', tour).forEach(function (sel) {
      sel.addEventListener('change', function () { mode = sel.value; drawFrame(0); });
    });
    $all('[data-tour-daynight]', tour).forEach(function (box) {
      box.addEventListener('change', function () { dayNight = box.checked; drawFrame(0); });
    });
    $all('[data-tour-framing]', tour).forEach(function (sel) {
      sel.addEventListener('change', function () {
        if (sel.value === 'portrait') { canvas.width = 720; canvas.height = 1280; }
        else { canvas.width = 1280; canvas.height = 720; }
        drawFrame(0);
      });
    });
    if (recBtn) {
      var supported = !!(canvas.captureStream && window.MediaRecorder);
      recBtn.disabled = !supported;
      if (!supported) { recBtn.title = 'Video recording is not supported in this browser.'; }
      recBtn.addEventListener('click', function () {
        if (!supported) { return; }
        chunks = [];
        var stream = canvas.captureStream(30);
        recorder = new MediaRecorder(stream, { mimeType: 'video/webm' });
        recorder.ondataavailable = function (e) { if (e.data.size) { chunks.push(e.data); } };
        recorder.onstop = function () {
          var blob = new Blob(chunks, { type: 'video/webm' });
          var a = document.createElement('a');
          a.href = URL.createObjectURL(blob);
          a.download = 'room-tour-preview.webm';
          a.click();
          if (status) { status.textContent = 'Preview video downloaded as room-tour-preview.webm. It is the example animation, recorded in your browser.'; }
        };
        recorder.start();
        playing = true;
        startAt = performance.now();
        if (status) { status.textContent = 'Recording preview… the download will start when the animation finishes.'; }
        raf = requestAnimationFrame(function (now) {
          var end = function (n) {
            var t = (n - startAt) / 1000;
            if (t >= duration) { drawFrame(duration); if (recorder && recorder.state !== 'inactive') { recorder.stop(); } playing = false; if (playBtn) { playBtn.textContent = 'Play preview'; } return; }
            drawFrame(t);
            raf = requestAnimationFrame(end);
          };
          end(now);
        });
      });
    }
  }
  /* ---- Workbench additions (Dec 2026 rebuild): prompt composition,
     control sync, upload bridging, trigger buttons, example reveal.
     These are generic: the site_section.html workbench drives the existing
     Pollinations photo form (#photoForm) and the existing room-animation
     editor ([data-room-*]) through data attributes, so no page needs its
     own script. ---- */

  /* Prompt composition: a form with [data-prompt-template] keeps its
     [data-prompt-target] textarea in sync with the option pickers until
     the visitor edits the text by hand. Placeholders are {room}, {style},
     {mode} and any other [data-opt-group] id. */
  function collectPromptValues(root) {
    var values = {};
    $all('[data-opt-group]', root).forEach(function (group) {
      if (group.getAttribute('data-multi') === 'true') {
        var vals = $all('.opt-btn[aria-pressed="true"]', group).map(function (b) { return b.getAttribute('data-value') || b.textContent.trim(); });
        if (vals.length) { values[group.getAttribute('data-opt-group')] = vals.join(', '); }
        return;
      }
      var pressed = group.querySelector('.opt-btn[aria-pressed="true"]');
      var value = group.getAttribute('data-value') || (pressed && (pressed.getAttribute('data-value') || pressed.textContent.trim()));
      if (value) { values[group.getAttribute('data-opt-group')] = value; }
    });
    var room = root.querySelector('[data-room-output]');
    if (room) { values.room = room.textContent.trim(); }
    $all('[data-prompt-key]', root).forEach(function (el) {
      values[el.getAttribute('data-prompt-key')] = el.type === 'checkbox' ? String(el.checked) : el.value;
    });
    /* Friendly aliases so templates can write {mode} instead of
       {design-mode}, {style} instead of {design-style}, {room} instead
       of {room-type} (Interior Design, Dec 2026 — the room value now
       comes from the Room Type group modal, not the old entry-level
       modal), and so on. */
    var aliases = { mode: ['design-mode', 'edit-mode'], style: ['design-style'],
      room: ['room-type'],
      type: ['cabinet-type', 'space-type'], color: ['cabinet-color', 'cabinet-colour'],
      transition: ['transition-type'], duration: ['duration'],
      aspect: ['aspect', 'aspect-drone'], motion: ['drone-motion'] };
    Object.keys(aliases).forEach(function (key) {
      if (values[key]) { return; }
      aliases[key].forEach(function (alt) { if (values[alt]) { values[key] = values[alt]; } });
    });
    return values;
  }
  $all('[data-prompt-template]').forEach(function (form) {
    var target = form.querySelector('[data-prompt-target]');
    if (!target) { return; }
    var template = form.getAttribute('data-prompt-template');
    var userEdited = false;
    target.addEventListener('input', function () { userEdited = true; });
    var update = function () {
      if (userEdited) { return; }
      var values = collectPromptValues(form);
      target.value = template.replace(/\{([a-z0-9_-]+)\}/gi, function (m, key) {
        return Object.prototype.hasOwnProperty.call(values, key) ? values[key] : m;
      });
      /* Additional Information box (Kitchen Design, Dec 2026): free text
         appended to the composed prompt. It is not a placeholder, so
         nothing literal can show; an empty box adds nothing. */
      var notes = form.querySelector('[data-prompt-notes]');
      if (notes && notes.value.trim()) {
        target.value += ' Additional information: ' + notes.value.trim();
      }
      /* Keep Existing Furniture toggle (Bathroom Design, Dec 2026):
         when on, append its text to the composed prompt. It is not a
         placeholder, so nothing literal can show; off adds nothing. */
      $all('[data-prompt-toggle]', form).forEach(function (tgl) {
        if (tgl.checked && tgl.getAttribute('data-toggle-text')) {
          target.value += ' ' + tgl.getAttribute('data-toggle-text');
        }
      });
    };
    form.addEventListener('click', function (ev) {
      if (ev.target.closest('[data-opt-group] .opt-btn, [data-pick-room]')) { setTimeout(update, 0); }
    });
    form.addEventListener('change', function () { setTimeout(update, 0); });
    var notesField = form.querySelector('[data-prompt-notes]');
    if (notesField) { notesField.addEventListener('input', function () { setTimeout(update, 0); }); }
    update();
  });

  /* ---- Custom-tab prompt chips + Enhance Prompt (Dec 2026, cabinet
     pattern): a chip appends its text as a new sentence to the
     Describe box ([data-prompt-target]); Enhance composes the panel's
     current picks into the box from the button's data-enhance-template.
     Both are LOCAL composition from the panel's own picks — there is
     no AI enhance service. Dispatching 'input' marks the box
     user-edited, so the auto-composed prompt stops overwriting it. ---- */
  function describeBox(form) { return form ? form.querySelector('[data-prompt-target]') : document.querySelector('[data-prompt-target]'); }
  $all('[data-chip-text]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var form = btn.closest('form') || btn.closest('[data-tool-panel]');
      var target = describeBox(form);
      if (!target) { return; }
      var text = btn.getAttribute('data-chip-text') || btn.textContent.trim();
      var cur = target.value.trim();
      target.value = cur ? cur.replace(/[.\s]+$/, '') + '. ' + text : text;
      target.dispatchEvent(new Event('input', { bubbles: true }));
      target.focus();
    });
  });
  $all('[data-enhance-prompt]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var form = btn.closest('form') || btn.closest('[data-tool-panel]');
      var target = describeBox(form);
      if (!target) { return; }
      var values = collectPromptValues(form || document);
      var template = btn.getAttribute('data-enhance-template') || '';
      /* Resolve {placeholders} per comma segment; drop a segment whose
         value is empty or "No Preference" (a non-choice must not read
         as a choice). Segments without a placeholder are kept as-is. */
      var detail = template.split(',').map(function (seg) {
        var m = seg.match(/\{([a-z0-9_-]+)\}/i);
        if (!m) { return seg.trim(); }
        var val = values[m[1]];
        if (!val || val === 'No Preference') { return ''; }
        return seg.replace(/\{([a-z0-9_-]+)\}/gi, function (mm, key) {
          return Object.prototype.hasOwnProperty.call(values, key) ? values[key] : '';
        }).trim();
      }).filter(function (seg) { return !!seg; }).join(', ');
      if (!detail) { return; }
      var cur = target.value.trim();
      target.value = cur ? cur.replace(/[.\s]+$/, '') + ' — ' + detail + '.' : detail.charAt(0).toUpperCase() + detail.slice(1) + '.';
      target.dispatchEvent(new Event('input', { bubbles: true }));
      target.focus();
    });
  });

  /* Aspect reframe (Image to Video, Dec 2026): on the feature page
     there is no editor framing select, so the Aspect pills reframe
     the hero video with CSS — 9:16 narrows the preview to a portrait
     frame (the video cover-crops to fill it), 16:9 restores the wide
     frame. Called from the [data-sync-select] handler below when its
     target does not exist. */
  function reframeHeroAspect(btn) {
    var hero = document.querySelector('[data-hero-video]');
    if (!hero) { return; }
    var wrap = document.querySelector('[data-preview-main]');
    var v = btn.getAttribute('data-value') || btn.textContent.trim();
    if (v === '9:16') {
      if (wrap) { wrap.style.aspectRatio = '9 / 16'; wrap.style.maxWidth = '360px'; wrap.style.marginLeft = 'auto'; wrap.style.marginRight = 'auto'; }
      hero.style.height = '100%'; hero.style.objectFit = 'cover';
    } else {
      if (wrap) { wrap.style.aspectRatio = ''; wrap.style.maxWidth = ''; wrap.style.marginLeft = ''; wrap.style.marginRight = ''; }
      hero.style.height = ''; hero.style.objectFit = '';
    }
  }

  /* Control sync: an option button inside [data-sync-select="..."] also
     sets that control (a <select> or checkbox in the existing editor) to
     the button's data-sync-value and fires a change event. */
  $all('[data-sync-select]').forEach(function (group) {
    /* A group may also carry data-sync-values, a JSON map from the
       button's value to the target control's value (e.g. the Aspect
       pills map "16:9" -> "wide" for the editor's framing select) —
       the same map the select handler below already applies. */
    var syncMap = {};
    try { syncMap = JSON.parse(group.getAttribute('data-sync-values') || '{}'); } catch (e) { syncMap = {}; }
    var apply = function (btn) {
      var target = document.querySelector(group.getAttribute('data-sync-select'));
      if (!target) {
        /* No editor control on this page (the feature page has no
           [data-room-framing]): the Aspect pills reframe the hero
           instead of doing nothing. Other groups without a target
           simply have no visible effect. */
        if (group.getAttribute('data-opt-group') === 'aspect') { reframeHeroAspect(btn); }
        return;
      }
      var value = btn.getAttribute('data-sync-value');
      if (value === null || value === undefined) { value = btn.getAttribute('data-value') || btn.textContent.trim(); }
      if (Object.prototype.hasOwnProperty.call(syncMap, value)) { value = syncMap[value]; }
      if (target.type === 'checkbox') { target.checked = (value === 'true' || value === 'on'); }
      else { target.value = value; }
      target.dispatchEvent(new Event('change', { bubbles: true }));
    };
    $all('.opt-btn', group).forEach(function (btn) {
      btn.addEventListener('click', function () { apply(btn); });
    });
    var pressed = group.querySelector('.opt-btn[aria-pressed="true"]');
    if (pressed) { apply(pressed); }
  });

  /* Select sync: a <select> with [data-sync-select] also sets that
     control (e.g. the tour panel's Resolution select sets the existing
     animation editor's quality select). data-sync-values is an optional
     JSON map from this select's value to the target's value. */
  $all('select[data-sync-select]').forEach(function (sel) {
    var map = {};
    try { map = JSON.parse(sel.getAttribute('data-sync-values') || '{}'); } catch (e) { map = {}; }
    sel.addEventListener('change', function () {
      var target = document.querySelector(sel.getAttribute('data-sync-select'));
      if (!target) { return; }
      target.value = Object.prototype.hasOwnProperty.call(map, sel.value) ? map[sel.value] : sel.value;
      target.dispatchEvent(new Event('change', { bubbles: true }));
    });
  });

  /* Tab-button sync: a tab button with [data-sync-select] also sets that
     control (e.g. the tour panel's Transition/Drone tabs set the existing
     animation editor's mode select). */
  $all('[data-tab-btn][data-sync-select]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var target = document.querySelector(btn.getAttribute('data-sync-select'));
      if (!target) { return; }
      var value = btn.getAttribute('data-sync-value') || btn.getAttribute('data-tab-btn');
      if (target.type === 'checkbox') { target.checked = (value === 'true' || value === 'on'); }
      else { target.value = value; }
      target.dispatchEvent(new Event('change', { bubbles: true }));
    });
  });

  /* Upload bridging: copy a chosen file into another file input
     (e.g. the workbench upload into the existing animation editor's
     starting-photo input) and fire its change handler. */
  $all('[data-upload-to]').forEach(function (input) {
    input.addEventListener('change', function () {
      var target = document.querySelector(input.getAttribute('data-upload-to'));
      var file = input.files && input.files[0];
      if (!target || !file || !window.DataTransfer) { return; }
      var dt = new DataTransfer();
      dt.items.add(file);
      target.files = dt.files;
      target.dispatchEvent(new Event('change', { bubbles: true }));
    });
  });

  /* Duration stop for the hero preview (Image to Video, Dec 2026,
     20:48 IST): Generate plays the selected clip only for the chosen
     duration, then pauses — the clip itself is always 8s. One-shot:
     cleared when it fires, so the ambient looping hero and the hover
     previews are unaffected. */
  var heroStopAt = null;
  var heroEl = document.querySelector('[data-hero-video]');
  /* Clamp the stop point to the clip's own length (Dec 2026): the
     drone clips are 5.875s, so a chosen 6s/8s stop would never fire
     and the preview would loop forever. The clip's duration is only
     known once its metadata loads, so re-clamp on loadedmetadata —
     Generate swaps the hero src just before setting the stop. */
  function clampStopAt(secs) {
    if (!(secs > 0)) { return null; }
    var d = heroEl && heroEl.duration && isFinite(heroEl.duration) ? heroEl.duration : 0;
    return d > 0 ? Math.min(secs, Math.max(d - 0.2, 0.5)) : secs;
  }
  if (heroEl) {
    heroEl.addEventListener('timeupdate', function () {
      if (heroStopAt !== null && heroEl.currentTime >= heroStopAt - 0.15) {
        heroStopAt = null;
        try { heroEl.pause(); } catch (e) {}
      }
    });
    heroEl.addEventListener('loadedmetadata', function () {
      if (heroStopAt !== null) { heroStopAt = clampStopAt(heroStopAt); }
    });
  }
  /* Duration renders as radios ([data-radio-group]), not .opt-btn pills:
     a mid-play change of 4s/6s/8s moves the stop point. */
  $all('[data-radio-group="duration"] input[type="radio"]').forEach(function (radio) {
    radio.addEventListener('change', function () {
      if (heroStopAt !== null) {
        var v = Number(radio.value || '');
        if (v > 0) { heroStopAt = clampStopAt(v); }
      }
    });
  });

  /* Trigger buttons: click another control (e.g. the editor's Play
     preview button) from the workbench panel. On pages without the
     editor (Image to Video feature page, Dec 2026, G1+G4) the target
     does not exist — Generate then plays the selected animation in
     the hero preview instead: the pressed transition/drone tile's own
     video from the start, with sound when Background music is on, or
     the looping preview clip when no tile is pressed. */
  $all('[data-trigger-click]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var spec = btn.getAttribute('data-trigger-click') || '';
      /* Dec 2026, 20:20 IST: a target starting with "/" is a page URL,
         not a selector — the 3D pages' Generate navigates straight to
         the studio page (the visible "Open the studio" button is gone,
         so there is no anchor left to click). */
      if (spec.charAt(0) === '/') { window.location.href = spec; return; }
      var target = null;
      try { target = document.querySelector(spec); } catch (e) { target = null; }
      if (target) { target.click(); return; }
      var hero = document.querySelector('[data-hero-video]');
      if (!hero) { return; }
      var activePanel = document.querySelector('[data-tab-panel]:not([hidden])');
      var tile = (activePanel && activePanel.querySelector('.opt-btn.wb-color-tile[aria-pressed="true"][data-video-src]'))
        || document.querySelector('.opt-btn.wb-color-tile[aria-pressed="true"][data-video-src]');
      var music = document.querySelector('[data-music-toggle]');
      hero.muted = !(music && music.checked);
      if (tile) {
        var poster = tile.getAttribute('data-poster');
        if (poster) { hero.setAttribute('poster', poster); }
        var src = tile.getAttribute('data-video-src');
        if (src && hero.getAttribute('src') !== src) { hero.src = src; hero.load(); }
      }
      try { hero.currentTime = 0; } catch (e) {}
      /* Dec 2026, 20:48 IST: Duration (4s/6s/8s) was a dead control on
         the feature page — the clip always played its full 8s. Read the
         checked duration radio and stop the preview at that length
         (heroStopAt, timeupdate above). No credits on this site, so
         duration changes the preview length, not a price. */
      var durRadio = document.querySelector('[data-radio-group="duration"] input[type="radio"]:checked');
      var durHidden = document.querySelector('input[data-prompt-key="duration"]');
      var durSecs = durRadio ? Number(durRadio.value || '') : (durHidden ? Number(durHidden.value || '') : 0);
      heroStopAt = clampStopAt(durSecs);
      hero.play().catch(function () {});
      var col = document.querySelector('[data-preview-col]');
      if (col && col.scrollIntoView) { col.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }
    });
  });

  /* Template / Custom toggle (Image to Video, Dec 2026, G4): Template
     shows the transition tiles; Custom replaces them with the Prompt /
     Negative Prompt panel. Lives here, not room-animation.js, so it
     works on the feature page too, where the editor script does not
     load. The editor-only parts are guarded (no [data-room-effect]
     or mode select on the feature page). */
  $all('[data-template-toggle]').forEach(function (toggle) {
    var buttons = $all('[data-template-mode]', toggle);
    var toolPage = document.querySelector('.tool-page');
    var customPanel = document.querySelector('[data-custom-panel]');
    var transitionFields = $all('[data-opt-group="transition-type"], [data-opt-group="image-to-video-transition"]').map(function (el) { return el.closest('.panel-field'); });
    var effectBlock = document.querySelector('[data-room-effect]');
    var roomEditor = document.querySelector('[data-room-animation]');
    var modeSelect = roomEditor && roomEditor.querySelector('[data-room-mode]');
    buttons.forEach(function (b) {
      b.addEventListener('click', function () {
        var custom = b.getAttribute('data-template-mode') === 'custom';
        buttons.forEach(function (x) { x.setAttribute('aria-selected', String(x.getAttribute('data-template-mode') === (custom ? 'custom' : 'template'))); });
        if (toolPage) { toolPage.classList.toggle('wb-custom-mode', custom); }
        transitionFields.forEach(function (f) { if (f) { f.hidden = custom; } });
        if (effectBlock) { effectBlock.hidden = custom || (modeSelect && modeSelect.value === 'drone'); }
        if (customPanel) { customPanel.hidden = !custom; }
      });
    });
  });

  /* Background Music toggle (Image to Video, Dec 2026, G4): unmutes the
     looping hero preview video (the animate-your-room clip, which has
     real music); off mutes it. Lives here, not room-animation.js, so
     it works on the feature page too, where the editor script does
     not load. */
  $all('[data-music-toggle]').forEach(function (music) {
    music.addEventListener('change', function () {
      var video = document.querySelector('[data-hero-video]');
      if (video) { video.muted = !music.checked; }
    });
  });

  /* Timelapse (day and night) — Image to Video, Dec 2026: the panel
     pills sync to the editor's day/night checkbox, which lives on the
     studio page only (G4), so on the feature page they had no visible
     effect. The hero preview now gets the same grade the editor draws
     on its canvas: a dark-blue wash rgb(8,23,65) whose opacity pulses
     a = 0.58 * sin(pi * progress)^2 over the clip — day, dusk, day —
     driven by the hero video's timeupdate. Off clears it. */
  var dayNightOverlay = document.querySelector('[data-day-night-overlay]');
  var dayNightPressed = document.querySelector('[data-opt-group="timelapse"] .opt-btn[aria-pressed="true"]');
  var dayNightSwitch = document.querySelector('[data-switch-group="timelapse"] input[type="checkbox"]');
  var dayNightOn = dayNightSwitch ? dayNightSwitch.checked
    : (dayNightPressed ? dayNightPressed.getAttribute('data-sync-value') === 'true' : false);
  function applyDayNight() {
    var hero = document.querySelector('[data-hero-video]');
    if (!dayNightOverlay) { return; }
    if (!dayNightOn || !hero || !hero.duration) { dayNightOverlay.style.opacity = '0'; return; }
    var progress = hero.currentTime / hero.duration;
    var alpha = 0.58 * Math.pow(Math.sin(Math.PI * progress), 2);
    dayNightOverlay.style.opacity = String(alpha);
  }
  $all('[data-opt-group="timelapse"] .opt-btn').forEach(function (btn) {
    btn.addEventListener('click', function () {
      dayNightOn = btn.getAttribute('data-sync-value') === 'true';
      applyDayNight();
    });
  });
  var dayNightHero = document.querySelector('[data-hero-video]');
  if (dayNightHero) { dayNightHero.addEventListener('timeupdate', applyDayNight); }

  /* ---- Panel sliders (3D & Visualizations, Dec 2026): Face Count /
     Rotation Angle. Keep the formatted output and the hidden prompt
     input in sync with the range value. ---- */
  function formatSliderValue(value, format) {
    var n = Number(value);
    if (format === 'commas') { return n.toLocaleString('en-US'); }
    if (format === 'degrees') { return n + '°'; }
    return String(value);
  }
  $all('[data-slider]').forEach(function (input) {
    var id = input.getAttribute('data-slider');
    var output = document.querySelector('[data-slider-output="' + id + '"]');
    var hidden = document.querySelector('input[type="hidden"][data-prompt-key="' + id + '"]');
    input.addEventListener('input', function () {
      if (output) { output.textContent = formatSliderValue(input.value, input.getAttribute('data-slider-format') || ''); }
      if (hidden) { hidden.value = input.value; }
    });
  });

  /* ---- Panel upload zones (3D & Visualizations, Dec 2026): drop zones
     inside tabs (Drone upload, model-generator views). They show the
     chosen file name(s) in the zone. Image to Video (Dec 2026): the
     Drone tab's Upload Room Image also previews into the Before card
     and the hero poster via previewUploadedPhoto (above) — the shared
     helper no-ops on pages with no [data-chosen-image] target, so the
     model-generator view uploads keep their name-only behaviour.
     Which boxes open the "Choose an Image" modal is decided in
     openChooser below — the rest open the native picker directly. ---- */
  $all('[data-panel-upload]').forEach(function (input) {
    var box = input.closest('[data-upload-box]');
    if (!box) { return; }
    var name = box.querySelector('[data-upload-name]');
    function showNames() {
      if (!name) { return; }
      var files = input.files;
      if (files && files.length) {
        var names = [];
        for (var i = 0; i < files.length; i++) { names.push(files[i].name); }
        name.textContent = names.join(', ');
        name.hidden = false;
      } else { name.hidden = true; }
    }
    /* Panel upload boxes open the "Choose an Image" modal when the page
       has one AND no main upload strip (3D Showroom / Virtual Staging /
       Walkthrough / Room Perspective Changer, Dec 27 2026 — their tab
       uploads went straight to the folder because no modal existed).
       EXCEPTION (Dec 27 2026): the Image to Video Drone tab's upload
       (data-panel-upload="drone-upload") opens the modal too — the
       user wants the Drone upload to show the same PNG 8 examples as
       the Transition tab, not the file manager directly. Other pages
       with a main [data-upload] strip (Interior, Exterior) keep the
       native picker for panel uploads — those sections already work.
       EXCEPTION (Dec 27 2026, 00:52 IST): 3D Model Generator's main
       Image and Sketch uploads (data-panel-upload="image" / "sketch")
       open the modal too — with Uploads and Designs tabs ONLY, no
       Examples tab. The id alone is not the test: Showroom and
       Walkthrough also have an "image" panel upload, but their dialog
       has the Examples tab; the model-gen dialog carries
       data-choose-tabs="uploads-designs". Left / Right / Additional
       view uploads keep the native picker. */
    var chooser = document.getElementById('choose-image-modal');
    var hasMainUpload = !!document.querySelector('[data-upload]');
    var isDroneUpload = input.getAttribute('data-panel-upload') === 'drone-upload';
    var panelId = input.getAttribute('data-panel-upload');
    var isModelGenMain = (panelId === 'image' || panelId === 'sketch') &&
      chooser && chooser.getAttribute('data-choose-tabs') === 'uploads-designs';
    function openChooser() {
      if (chooser && chooser.showModal && (!hasMainUpload || isDroneUpload || isModelGenMain)) { chooser.showModal(); }
      else { input.click(); }
    }
    box.addEventListener('click', function (ev) {
      if (ev.target === input) { return; }
      openChooser();
    });
    box.addEventListener('keydown', function (ev) {
      if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); openChooser(); }
    });
    box.addEventListener('dragover', function (ev) { ev.preventDefault(); box.classList.add('dragging'); });
    box.addEventListener('dragleave', function () { box.classList.remove('dragging'); });
    box.addEventListener('drop', function (ev) {
      ev.preventDefault();
      box.classList.remove('dragging');
      if (ev.dataTransfer && ev.dataTransfer.files && ev.dataTransfer.files.length) {
        input.files = ev.dataTransfer.files;
        input.dispatchEvent(new Event('change', { bubbles: true }));
      }
    });
    input.addEventListener('change', function () {
      showNames();
      previewUploadedPhoto(input.files && input.files[0]);
      /* A file picked from inside the modal closes it — same as the
         main strip's change handler above. Without this the modal
         stayed open over the zone after a pick (the panel inputs had
         no close; only example-tile picks closed it). No effect when
         the modal never opened (chooser not open). */
      if (input.files && input.files.length && chooser && chooser.open) { chooser.close(); }
    });
  });

  /* ---- Reveal buttons (3D Model Generator, Dec 2026): "Show More Views
     (5 more)" toggles the upload groups carrying the same reveal id. ---- */
  $all('button[data-reveal-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var target = btn.getAttribute('data-reveal-toggle');
      var groups = $all('[data-reveal-group="' + target + '"]');
      var show = groups.length > 0 && groups[0].hidden;
      groups.forEach(function (g) { g.hidden = !show; });
      btn.setAttribute('aria-expanded', show ? 'true' : 'false');
    });
  });

  /* ---- Reveal switches (Room Perspective Changer / Virtual Staging AI,
     Dec 2026): an "Additional Information" switch shows or hides its
     textbox. Button handler above is button-only so the two never fight. ---- */
  $all('input[type="checkbox"][data-reveal-toggle]').forEach(function (box) {
    var target = box.getAttribute('data-reveal-toggle');
    function apply() {
      $all('[data-reveal-group="' + target + '"]').forEach(function (g) { g.hidden = !box.checked; });
    }
    box.addEventListener('change', apply);
    apply();
  });

  /* ---- Preview slider thumbnails (Room Perspective Changer, Dec 2026):
     a view thumbnail swaps the comparison's After image to that view
     (the Before image stays the original). On the side-by-side layout
     (Dec 2026, visual check) there is no drag slider — the thumbnail
     swaps the New View image instead. ---- */
  $all('[data-slider-thumb]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var col = btn.closest('[data-preview-col]');
      if (!col) { return; }
      var sbs = col.querySelector('[data-side-by-side]');
      if (sbs) {
        var img = sbs.querySelector('[data-sbs-new-img]');
        if (img) {
          img.src = btn.getAttribute('data-slider-thumb');
          img.alt = btn.getAttribute('data-slider-thumb-alt') || img.alt;
        }
      } else {
        var slider = col.querySelector('[data-ba-slider]');
        if (!slider) { return; }
        var after = slider.querySelector('.ba-after');
        if (after) {
          after.src = btn.getAttribute('data-slider-thumb');
          after.alt = btn.getAttribute('data-slider-thumb-alt') || after.alt;
        }
      }
      $all('[data-slider-thumb]').forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
    });
  });

  /* ---- Side-by-side view swap (Room Perspective Changer, Dec 2026,
     visual check): the circular chevron between Original View and New
     View swaps the two views — the whole figure contents (image +
     label chip) trade places, so each label stays with its photo and
     its chip colour, and the thumbnails keep swapping the New View
     image (it carries data-sbs-new-img wherever it sits). ---- */
  $all('[data-sbs-swap]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var sbs = btn.closest('[data-side-by-side]');
      if (!sbs) { return; }
      var orig = sbs.querySelector('[data-sbs-original]');
      var next = sbs.querySelector('[data-sbs-new]');
      if (!orig || !next) { return; }
      var oKids = Array.prototype.slice.call(orig.childNodes);
      var nKids = Array.prototype.slice.call(next.childNodes);
      oKids.forEach(function (n) { next.appendChild(n); });
      nKids.forEach(function (n) { orig.appendChild(n); });
    });
  });

  /* ---- Preview / History tabs above the preview box ---- */
  function showPreviewTab(col, tab) {
    var main = col.querySelector('[data-preview-main]');
    var example = col.querySelector('[data-result-preview]');
    var showHistory = tab === 'history';
    $all('[data-preview-tab]', col).forEach(function (b) {
      b.setAttribute('aria-selected', b.getAttribute('data-preview-tab') === tab ? 'true' : 'false');
    });
    if (main) { main.hidden = showHistory; }
    if (example) { example.hidden = !showHistory; }
  }
  $all('[data-preview-tab]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var col = btn.closest('[data-preview-col]') || document;
      showPreviewTab(col, btn.getAttribute('data-preview-tab'));
    });
  });

  /* Worked-example reveal: switch to the History tab, which shows the
     example result figure. */
  $all('[data-show-example]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var panel = btn.closest('[data-tool-panel]') || document;
      var col = panel.querySelector('[data-preview-col]');
      var preview = panel.querySelector('[data-result-preview]');
      if (col && preview) { showPreviewTab(col, 'history'); preview.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }
      else if (preview) { preview.hidden = false; preview.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }
    });
  });

  /* Colour picker strip (Paint Color Visualizer, Dec 2026): thumbnail
     strip + swatch dots under an extra slider swap the slider's After
     image. The Before side never changes; the caption follows the
     picked variant. Pressed state is matched by image src so the thumb
     and the dot for the same variant stay in sync. */
  $all('[data-variant-strip], [data-variant-swatches]').forEach(function (strip) {
    strip.addEventListener('click', function (ev) {
      var btn = ev.target.closest('[data-variant-src]');
      if (!btn) { return; }
      var section = strip.closest('.wb-extra-slider');
      if (!section) { return; }
      var src = btn.getAttribute('data-variant-src');
      var after = section.querySelector('img.ba-after');
      if (after) {
        after.src = src;
        after.alt = btn.getAttribute('data-variant-alt') || after.alt;
      }
      $all('[data-variant-src]', section).forEach(function (b) {
        b.setAttribute('aria-pressed', b.getAttribute('data-variant-src') === src ? 'true' : 'false');
      });
      var caption = section.querySelector('[data-variant-caption]');
      if (caption) { caption.textContent = 'After: ' + (btn.getAttribute('data-variant-label') || ''); }
    });
  });

  /* Panel scrollbar: keep it COMPLETELY HIDDEN until the visitor actually
     tries to scroll inside the small tool panel (owner's instruction,
     2026-12-25 23:46 IST). While scrolling, show the thin pale whitish
     thumb (CSS .wb-scrolling); hide it again 1s after scrolling stops.
     Never dark/black, never visible on hover alone. */
  $all('.wb-controls').forEach(function (panel) {
    var hideTimer = null;
    panel.addEventListener('scroll', function () {
      panel.classList.add('wb-scrolling');
      if (hideTimer) { window.clearTimeout(hideTimer); }
      hideTimer = window.setTimeout(function () {
        panel.classList.remove('wb-scrolling');
      }, 1000);
    }, { passive: true });
  });

  /* ---- Radio groups (Dec 2026, 3D & Visualizations): Duration 4s/6s/8s.
     A pick updates the hidden [data-prompt-key] input and syncs the
     editor's select ([data-sync-select], with an optional
     data-sync-values map) and fires change, so the editor follows. ---- */
  $all('[data-radio-group]').forEach(function (group) {
    var id = group.getAttribute('data-radio-group');
    var hidden = group.querySelector('input[type="hidden"][data-prompt-key="' + id + '"]');
    var targetSel = group.getAttribute('data-sync-select');
    var map = {};
    try { map = JSON.parse(group.getAttribute('data-sync-values') || '{}'); } catch (e) { map = {}; }
    $all('input[type="radio"]', group).forEach(function (radio) {
      radio.addEventListener('change', function () {
        if (hidden) { hidden.value = radio.value; hidden.dispatchEvent(new Event('change', { bubbles: true })); }
        if (targetSel) {
          var target = document.querySelector(targetSel);
          if (target) {
            target.value = Object.prototype.hasOwnProperty.call(map, radio.value) ? map[radio.value] : radio.value;
            target.dispatchEvent(new Event('change', { bubbles: true }));
          }
        }
      });
    });
  });

  /* ---- Switch groups (Dec 2026, 3D & Visualizations): Background Music,
     Timelapse day/night, Rebuild Mode. A flip syncs the editor control
     ([data-sync-select] — a checkbox or select). Music and Timelapse
     also drive the hero preview directly, by group id, exactly like
     the legacy toggles: music unmutes the looping preview video, and
     timelapse drives the day/night grade (dayNightOn / applyDayNight
     above). A switch that also carries a legacy data-* control (e.g.
     data-music-toggle) gets the same effect twice — both set the same
     value, so nothing fights. ---- */
  $all('[data-switch-group] input[type="checkbox"]').forEach(function (box) {
    box.addEventListener('change', function () {
      var targetSel = box.getAttribute('data-sync-select');
      if (targetSel) {
        var target = document.querySelector(targetSel);
        if (target) {
          if (target.type === 'checkbox') { target.checked = box.checked; }
          else { target.value = box.checked ? 'true' : 'false'; }
          target.dispatchEvent(new Event('change', { bubbles: true }));
        }
      }
      var group = box.closest('[data-switch-group]');
      var id = group && group.getAttribute('data-switch-group');
      if (id === 'music') {
        var video = document.querySelector('[data-hero-video]');
        if (video) { video.muted = !box.checked; }
      }
      if (id === 'timelapse') { dayNightOn = box.checked; applyDayNight(); }
    });
  });

  /* ---- Shared-controls visibility (image-to-video, Dec 2026):
     Aspect / Resolution / Music / Timelapse / Duration are ALWAYS
     visible on every tab and mode. The old hide-on-Transition-Template
     rule for Duration was inferred from a cropped screenshot and is
     WRONG — the 18:40 IST screenshots show Duration (4s selected) on
     Transition Template too; the visual check caught it hidden. The
     hiding code is deleted, not just disabled. ---- */

  /* ---- Perspective angle cross-sync (Dec 2026): the angle pills
     (15°/30°/45°/60°/90°) and the Fine-tune angle slider move together,
     and the caption reads "Rotate Right 30° from the original camera
     angle". Selecting a pill moves the slider (and its output + hidden
     input, via the slider's own input handler); moving the slider
     presses the matching pill and updates the group's value; changing
     the rotation direction updates the caption. ---- */
  var anglePills = document.querySelector('[data-opt-group="angle"]');
  var angleSlider = document.querySelector('[data-slider="angle-slider"]');
  var angleCaption = document.querySelector('[data-angle-caption]');
  var rotatePills = document.querySelector('[data-opt-group="rotate"]');
  function angleCaptionText() {
    if (!angleCaption) { return; }
    var rot = 'Rotate Right';
    if (rotatePills) {
      var pressed = rotatePills.querySelector('.opt-btn[aria-pressed="true"]');
      if (pressed) { rot = pressed.getAttribute('data-value') || pressed.textContent.trim(); }
    }
    var deg = angleSlider ? angleSlider.value : '30';
    angleCaption.textContent = rot + ' ' + deg + '° from the original camera angle';
  }
  if (anglePills && angleSlider) {
    angleCaptionText();
    $all('.opt-btn', anglePills).forEach(function (btn) {
      btn.addEventListener('click', function () {
        var deg = parseInt(btn.getAttribute('data-value') || btn.textContent, 10);
        if (!isNaN(deg)) {
          angleSlider.value = String(deg);
          angleSlider.dispatchEvent(new Event('input', { bubbles: true }));
        }
        angleCaptionText();
      });
    });
    angleSlider.addEventListener('input', function () {
      var deg = angleSlider.value;
      $all('.opt-btn', anglePills).forEach(function (b) {
        var v = parseInt(b.getAttribute('data-value') || b.textContent, 10);
        b.setAttribute('aria-pressed', String(v === Number(deg)));
      });
      anglePills.setAttribute('data-value', deg + '°');
      angleCaptionText();
    });
  }
  if (rotatePills) {
    $all('.opt-btn', rotatePills).forEach(function (btn) {
      btn.addEventListener('click', angleCaptionText);
    });
    angleCaptionText();
  }

  /* ---- Preview actions (Dec 2026, 3D & Visualizations): download /
     copy / fullscreen icons on the preview (model-gen: all three;
     virtual staging: download + fullscreen). Download saves the
     preview video, or the comparison's After image on slider pages;
     copy copies the page URL; fullscreen opens the preview column. ---- */
  $all('[data-preview-action]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var action = btn.getAttribute('data-preview-action');
      var main = document.querySelector('[data-preview-main]');
      if (action === 'fullscreen') {
        /* Dec 2026, 20:16 IST: toggle — the old handler only ever
           requested fullscreen, so once opened it never closed. */
        if (document.fullscreenElement) {
          if (document.exitFullscreen) { document.exitFullscreen().catch(function () {}); }
        } else if (main && main.requestFullscreen) { main.requestFullscreen().catch(function () {}); }
        return;
      }
      if (action === 'copy') {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(window.location.href).then(function () {
            btn.setAttribute('aria-label', 'Copied');
            btn.setAttribute('title', 'Copied');
          }, function () {});
        }
        return;
      }
      if (action === 'download') {
        var video = main && main.querySelector('[data-hero-video]');
        var src = '';
        if (video) {
          var s = video.querySelector('source');
          src = video.currentSrc || (s && s.src) || video.getAttribute('src') || '';
        } else {
          var img = main && (main.querySelector('.ba-after') || main.querySelector('[data-chosen-image], img'));
          if (img) { src = img.currentSrc || img.src || ''; }
        }
        if (!src) { return; }
        var a = document.createElement('a');
        a.href = src;
        a.download = src.split('/').pop().split('?')[0] || 'preview';
        document.body.appendChild(a);
        a.click();
        a.remove();
      }
    });
  });

  /* ---- Before/After card icons (Dec 2026, 3D & Visualizations): the
     refresh icon restores the card's original image; the trash icon
     removes a replacement photo. On the studio page the editor's own
     [data-remove-photo] handler in room-animation.js also runs — both
     reset to the same default image, so the feature-page fallback
     below stands down whenever the editor exists. ---- */
  $all('[data-ba-refresh]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var card = btn.closest('.wb-ba-card');
      var img = card && card.querySelector('img');
      if (img && img.getAttribute('data-default-src')) { img.src = img.getAttribute('data-default-src'); }
    });
  });
  $all('[data-remove-photo]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      if (document.querySelector('[data-room-animation]')) { return; }
      var card = btn.closest('.wb-ba-card');
      var img = card && card.querySelector('img');
      if (img && img.getAttribute('data-default-src')) { img.src = img.getAttribute('data-default-src'); }
    });
  });

  /* Tool switcher: custom Popular Tools dropdown (Dec 2026, 3D &
     Visualizations) at the top of a workbench panel. The button shows
     the current tool + chevron; the card lists the tools; picking one
     navigates via its plain <a href>. Closes on outside click /
     Escape. The old native <select data-tool-switcher> handler below
     stays as a fallback — no such select renders any more, so it
     binds to nothing. */
  $all('[data-tool-switcher]').forEach(function (wrap) {
    var btn = wrap.querySelector('[data-tool-switcher-btn]');
    var card = wrap.querySelector('[data-tool-switcher-card]');
    if (!btn || !card) { return; }
    function closeCard() { card.hidden = true; btn.setAttribute('aria-expanded', 'false'); }
    btn.addEventListener('click', function (ev) {
      ev.stopPropagation();
      if (card.hidden) { card.hidden = false; btn.setAttribute('aria-expanded', 'true'); }
      else { closeCard(); }
    });
    document.addEventListener('click', function (ev) {
      if (!card.hidden && !wrap.contains(ev.target)) { closeCard(); }
    });
    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && !card.hidden) { closeCard(); btn.focus(); }
    });
  });
  $all('select[data-tool-switcher]').forEach(function (sel) {
    sel.addEventListener('change', function () {
      if (sel.value) { window.location.href = sel.value; }
    });
  });
})();
