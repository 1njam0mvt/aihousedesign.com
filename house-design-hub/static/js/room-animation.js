'use strict';

for (const editor of document.querySelectorAll('[data-room-animation]')) {
    const controlsByName = Object.fromEntries(
        ['canvas','before','after','sample','motion','framing','quality','transition','mode','day-night','duration','preview','download','status']
            .map(name => [name,editor.querySelector('[data-room-' + name + ']')])
    );
    const field = name => controlsByName[name];
    const canvas = field('canvas');
    const ctx = canvas.getContext('2d', {alpha: false});
    const frames = {before: null, after: null};
    const controls = [...editor.querySelectorAll('input, select, button')];
    const status = message => { field('status').textContent = message; };
    const choices = ['video/mp4', 'video/webm;codecs=vp9', 'video/webm;codecs=vp8', 'video/webm'];
    const mime = typeof MediaRecorder !== 'undefined' && typeof canvas.captureStream === 'function'
        ? choices.find(type => MediaRecorder.isTypeSupported(type)) : null;
    let busy = false;
    let loadNumber = 0;

    function sync() {
        controls.forEach(control => { control.disabled = busy; });
        field('preview').disabled = busy || !frames.before;
        field('download').disabled = busy || !frames.before || !mime;
    }

    function cover(image, progress, shift = 0) {
        const motion = field('motion').value;
        const zoom = motion === 'pull' ? 1 + .14 * (1 - progress) :
            motion === 'push' || motion.startsWith('push-') ? 1 + .14 * progress : 1.13;
        const width = canvas.width, height = canvas.height;
        const scale = Math.max(width / image.naturalWidth, height / image.naturalHeight) * zoom;
        const sw = image.naturalWidth * scale, sh = image.naturalHeight * scale;
        const offset = .25 + .5 * progress;
        const x = ['pan','push-right'].includes(motion) ? offset :
            ['pan-left','push-left'].includes(motion) ? 1-offset : .5;
        const y = motion === 'move-down' ? offset : motion === 'move-up' ? 1-offset : .5;
        ctx.drawImage(image, (width-sw)*x, (height-sh)*y + shift, sw, sh);
    }

    function frame(progress) {
        const time = progress * progress * (3 - 2 * progress);
        ctx.globalAlpha = 1;
        cover(frames.before, time);
        if (frames.after && field('mode')?.value !== 'drone') {
            const transition = Math.max(0, Math.min(1, (progress - .22) / .5));
            ctx.save();
            const effect = field('transition').value;
            let shift = 0;
            if (effect === 'drop' || effect === 'bounce') {
                const remaining = 1 - transition;
                const amplitude = effect === 'drop' ? 1 : Math.abs(Math.cos(transition * Math.PI * 3));
                shift = -canvas.height * remaining ** 2 * amplitude;
            } else if (effect === 'iris') {
                ctx.beginPath();
                ctx.arc(canvas.width / 2, canvas.height / 2,
                    Math.hypot(canvas.width, canvas.height) * transition / 2, 0, 2 * Math.PI);
                ctx.clip();
            } else if (effect === 'wipe' || effect === 'light') {
                ctx.beginPath();
                ctx.rect(0, 0, canvas.width * transition, canvas.height);
                ctx.clip();
            } else if (field('transition').value === 'cut') {
                ctx.globalAlpha = progress < .5 ? 0 : 1;
            } else {
                ctx.globalAlpha = transition * transition * (3 - 2 * transition);
            }
            cover(frames.after, time, shift);
            ctx.restore();
            if (effect === 'light' && transition > 0 && transition < 1) {
                const edge = canvas.width * transition;
                const glow = ctx.createLinearGradient(edge - 70, 0, edge + 70, 0);
                glow.addColorStop(0, 'transparent');
                glow.addColorStop(.5, 'rgba(255,244,198,.75)');
                glow.addColorStop(1, 'transparent');
                ctx.fillStyle = glow;
                ctx.fillRect(edge - 70, 0, 140, canvas.height);
            }
        }
        if (field('day-night')?.checked) {
            ctx.fillStyle = 'rgba(8,23,65,' + (.58 * Math.sin(Math.PI * progress) ** 2) + ')';
            ctx.fillRect(0, 0, canvas.width, canvas.height);
        }
    }

    function resize() {
        if (!frames.before) return;
        const short = Number(field('quality').value);
        const long = Math.round(short * 16 / 9);
        const framing = field('framing').value;
        const portrait = framing === 'portrait';
        const square = framing === 'square';
        canvas.width = square ? short : (portrait ? short : long);
        canvas.height = square ? short : (portrait ? long : short);
        canvas.hidden = false;
        frame(0);
    }

    async function read(source) {
        const image = new Image();
        image.src = source;
        await image.decode();
        return image;
    }

    async function load(callback) {
        const ticket = ++loadNumber;
        status('Opening photos…');
        try {
            const updates = await callback();
            if (ticket !== loadNumber) return;
            Object.assign(frames, updates);
            resize();
            status(frames.before ? (mime ? 'Ready to preview or download.' : 'Preview is available. This browser does not support recording.')
                : 'Select a starting photo.');
        } catch {
            if (ticket === loadNumber) status('Could not open that photo. Choose a JPEG, PNG or WebP.');
        } finally { sync(); }
    }

    function fileChanged(key, file) {
        if (!file) {
            load(() => ({[key]: null}));
            if (key === 'before') canvas.hidden = true;
            return;
        }
        if (file.size > 12_000_000) return status('Choose a photo under 12 MB.');
        load(async () => {
            const url = URL.createObjectURL(file);
            try { return {[key]: await read(url)}; } finally { URL.revokeObjectURL(url); }
        });
    }

    for (const key of ['before', 'after']) {
        field(key).addEventListener('change', event => fileChanged(key, event.target.files[0]));
    }
    field('sample').addEventListener('click', () => load(async () => {
        const [before, after] = await Promise.all([read(editor.dataset.before), read(editor.dataset.after)]);
        field('before').value = field('after').value = '';
        return {before, after};
    }));
    for (const key of ['motion', 'framing', 'quality', 'transition']) field(key).addEventListener('change', resize);

    /* Pill / tile controls (Dec 2026, round 2): the Aspect Ratio,
       Duration and Resolution pills and the Transition tiles are the
       visible controls; the hidden <select> elements stay the source of
       truth — a click sets the select's value and fires 'change', so the
       animation logic above (resize, transition effects) runs
       unchanged. */
    for (const group of editor.querySelectorAll('[data-room-pill-group]')) {
        const key = group.getAttribute('data-room-pill-group');
        const select = field(key);
        if (!select) continue;
        for (const btn of group.querySelectorAll('[data-room-pill]')) {
            btn.addEventListener('click', () => {
                select.value = btn.getAttribute('data-room-pill');
                select.dispatchEvent(new Event('change', {bubbles: true}));
                for (const b of group.querySelectorAll('[data-room-pill]')) {
                    b.setAttribute('aria-pressed', String(b === btn));
                }
            });
        }
    }

    field('mode')?.addEventListener('change', () => {
        const drone = field('mode').value === 'drone';
        editor.querySelector('[data-room-final-photo]').hidden = drone;
        editor.querySelector('[data-room-effect]').hidden = drone;
        const motion = editor.querySelector('[data-room-motion]');
        if (motion) motion.hidden = !drone;
        resize();
    });
    /* Start in the panel's default tab mode (Dec 2026, crawl): the
       Animate panel defaults to the Drone tab, so the editor opens on
       the camera-motion tiles, not the transition tiles. */
    const activeTab = document.querySelector('[data-tab-btn][data-sync-select="[data-room-mode]"][aria-selected="true"]');
    if (activeTab && field('mode')) {
        field('mode').value = activeTab.getAttribute('data-sync-value') || 'transition';
        field('mode').dispatchEvent(new Event('change', {bubbles: true}));
    }
    field('day-night')?.addEventListener('change', resize);

    function play() {
        const start = performance.now();
        /* Dec 2026, N4: no duration is pre-selected (the select's
           empty "Choose duration" option) — fall back to 4 seconds at
           play time when nothing is picked, so playback still works. */
        const duration = (Number(field('duration').value) || 4) * 1000;
        return new Promise(resolve => {
            function tick(now) {
                const progress = Math.min(1, (now - start) / duration);
                frame(progress);
                if (progress < 1) requestAnimationFrame(tick);
                else resolve();
            }
            requestAnimationFrame(tick);
        });
    }

    function downloadVideo(blob) {
        const url = URL.createObjectURL(blob);
        const link = document.createElement('a');
        link.href = url;
        link.download = mime.startsWith('video/mp4') ? 'room-animation.mp4' : 'room-animation.webm';
        link.click();
        editor.dispatchEvent(new CustomEvent('studio:video-result', {
            bubbles: true, detail: {blob, filename: link.download}
        }));
        setTimeout(() => URL.revokeObjectURL(url), 1000);
    }

    async function run(record) {
        if (busy || !frames.before || (record && !mime)) return;
        busy = true;
        sync();
        resize();
        let stream, recorder, result;
        status(record ? 'Recording. Keep this tab open until the video is ready.' : 'Playing preview…');
        try {
            if (record) {
                stream = canvas.captureStream(30);
                recorder = new MediaRecorder(stream, {mimeType: mime, videoBitsPerSecond: 4_000_000});
                result = new Promise((resolve, reject) => {
                    const parts = [];
                    recorder.ondataavailable = event => { if (event.data.size) parts.push(event.data); };
                    recorder.onstop = () => resolve(new Blob(parts, {type: mime}));
                    recorder.onerror = () => reject(new Error('Could not record this video.'));
                });
                recorder.start();
                await Promise.race([play(), result]);
                if (recorder.state === 'recording') recorder.stop();
                const blob = await result;
                if (!blob.size) throw new Error('No video was recorded.');
                downloadVideo(blob);
            } else await play();
            status(record ? 'Your video is ready.' : 'Preview finished.');
        } catch (error) {
            status(error.message || 'Could not create the video.');
        } finally {
            if (stream) stream.getTracks().forEach(track => track.stop());
            busy = false;
            sync();
        }
    }

    field('preview').addEventListener('click', () => run(false));
    field('download').addEventListener('click', () => run(true));
    sync();
}

/* Panel controls that live OUTSIDE the editor (site_section.html):
   the before/after Remove buttons. They are wired here, document-wide,
   because the editor loop above only sees [data-room-animation].
   The Template/Custom toggle and the Background Music toggle moved to
   tools-v1.js (Dec 2026, G4): they must also work on the feature page,
   where this file does not load because the editor is studio-only. */

const roomEditor = document.querySelector('[data-room-animation]');
const roomDefaults = roomEditor
    ? {before: roomEditor.dataset.before, after: roomEditor.dataset.after}
    : {before: null, after: null};

/* Remove photo: clear the editor file input for that side, reset the
   editor dataset to the default photo (IMG-33 / IMG-09) and revert
   the panel card image to it. */
for (const btn of document.querySelectorAll('[data-remove-photo]')) {
    btn.addEventListener('click', () => {
        const side = btn.getAttribute('data-remove-photo');
        if (!roomEditor || (side !== 'before' && side !== 'after')) return;
        const input = roomEditor.querySelector(side === 'after' ? '[data-room-after]' : '[data-room-before]');
        if (input) input.value = '';
        roomEditor.dataset[side] = roomDefaults[side];
        const img = btn.closest('figure')?.querySelector('img');
        if (img && roomDefaults[side]) img.src = roomDefaults[side];
    });
}

/* File-input change: show the chosen file in the matching panel card
   image and update the editor dataset, so "Use the example photos"
   and the preview use the new photo. */
if (roomEditor) {
    for (const key of ['before', 'after']) {
        const input = roomEditor.querySelector('[data-room-' + key + ']');
        input?.addEventListener('change', event => {
            const file = event.target.files[0];
            if (!file) return;
            const url = URL.createObjectURL(file);
            roomEditor.dataset[key] = url;
            const btn = document.querySelector('[data-remove-photo="' + key + '"]');
            const img = btn?.closest('figure')?.querySelector('img');
            if (img) img.src = url;
        });
    }
}
