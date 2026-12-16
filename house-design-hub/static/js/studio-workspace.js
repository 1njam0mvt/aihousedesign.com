'use strict';

document.querySelectorAll('[data-studio-shell]').forEach(shell => {
    const sidebar = shell.querySelector('.studio-sidebar');
    sidebar.open = matchMedia('(min-width: 1101px)').matches;
});

for (const work of document.querySelectorAll('[data-studio-workspace]')) {
    const kind = work.dataset.studioWorkspace;
    const field = name => work.querySelector('[data-studio-' + name + ']');
    const stage = field('stage');
    const canvas = field('canvas');
    const ctx = canvas.getContext('2d');
    const historyKey = 'studio-history-v1:' + location.pathname;
    let result, renderer, renderModel, originalUrl, rasterUrl, historyUrl;
    let mediaDB;
    let records = [];
    try {
        const saved = JSON.parse(localStorage.getItem(historyKey) || '[]');
        if (Array.isArray(saved)) records = saved;
    } catch {}
    const notice = text => { field('status').textContent = text; };
    const panels = [...work.querySelectorAll('[data-studio-panel]')];
    const tabs = [...work.querySelectorAll('[data-studio-tab]')];
    function selectTab(name) {
        for (const panel of panels) panel.hidden = panel.dataset.studioPanel !== name;
        for (const tab of tabs) tab.setAttribute('aria-pressed', String(tab.dataset.studioTab === name));
        if (name === 'preview' && renderModel) renderModel();
    }
    tabs.forEach(tab => tab.onclick = () => selectTab(tab.dataset.studioTab));
    field('switch').onchange = () => { location.href = field('switch').value; };

    function database() {
        if (!mediaDB) mediaDB = new Promise((resolve, reject) => {
            const open = indexedDB.open('house-studio-media', 1);
            open.onupgradeneeded = () => open.result.createObjectStore('outputs');
            open.onsuccess = () => resolve(open.result);
            open.onerror = () => reject(open.error);
        });
        return mediaDB;
    }

    async function mediaTransaction(mode, operation) {
        const db = await database();
        return new Promise((resolve, reject) => {
            const tx = db.transaction('outputs', mode);
            const request = operation(tx.objectStore('outputs'));
            tx.oncomplete = () => resolve(request.result);
            tx.onerror = () => reject(tx.error);
            tx.onabort = () => reject(tx.error);
        });
    }

    async function rememberMedia(label, blob, filename) {
        const key = crypto.randomUUID ? crypto.randomUUID() : historyKey + ':' + Date.now();
        try {
            const expired = records.slice(5).filter(entry => entry.media).map(entry => entry.media);
            await mediaTransaction('readwrite', store => {
                expired.forEach(id => store.delete(id));
                return store.put({blob, filename}, key);
            });
            remember(label, null, key);
        } catch { notice('The file is available in Preview. Browser storage could not save it to History.'); }
    }

    async function showMedia(key) {
        try {
            const saved = await mediaTransaction('readonly', store => store.get(key));
            if (!saved) throw new Error('This file is no longer in browser storage.');
            const location = field('history-output');
            if (historyUrl) URL.revokeObjectURL(historyUrl);
            historyUrl = URL.createObjectURL(saved.blob);
            const video = saved.blob.type.startsWith('video/');
            const player = document.createElement(video ? 'video' : 'img');
            player.src = historyUrl;
            if (video) { player.controls = true; player.playsInline = true; player.style.maxWidth = '100%'; }
            else player.alt = 'Saved studio result';
            const link = document.createElement('a');
            link.href = historyUrl; link.download = saved.filename; link.textContent = 'Download saved file';
            location.replaceChildren(player, link);
        } catch (error) { field('history-output').textContent = error.message; }
    }

    function updateHistory() {
        const history = field('history');
        history.replaceChildren();
        if (!records.length) {
            const li = document.createElement('li'); li.textContent = 'No results yet.'; history.append(li);
            return;
        }
        for (const entry of records) {
            const li = document.createElement('li');
            const label = entry.label + ' · ' + new Date(entry.date).toLocaleString();
            if (entry.result) {
                const button = document.createElement('button');
                button.type = 'button'; button.className = 'btn'; button.textContent = label;
                button.onclick = () => { selectTab('preview'); show(entry.result); notice('Opened saved result.'); };
                li.append(button);
            } else if (entry.media) {
                const button = document.createElement('button');
                button.type = 'button'; button.className = 'btn'; button.textContent = label;
                button.onclick = () => showMedia(entry.media);
                li.append(button);
            } else li.textContent = label;
            history.append(li);
        }
    }
    function remember(label, saved = null, media = null) {
        records.unshift({label, result: saved, media, date: Date.now()});
        records = records.slice(0, 6);
        try { localStorage.setItem(historyKey, JSON.stringify(records)); } catch {}
        updateHistory();
    }
    updateHistory();

    async function send(path, body) {
        const json = !(body instanceof FormData);
        const response = await fetch(path, {
            method: 'POST', headers: json ? {'Content-Type': 'application/json'} : {},
            body: json ? JSON.stringify(body) : body,
        });
        if (!response.ok) {
            const reason = await response.json().catch(() => ({}));
            throw new Error(reason.error || 'The request could not be completed. Check the inputs and try again.');
        }
        return response;
    }

    function save(blob, filename) {
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url; a.download = filename; a.click();
        setTimeout(() => URL.revokeObjectURL(url), 1000);
    }

    function clearDrawing() {
        ctx.fillStyle = '#faf9f5';
        ctx.fillRect(0, 0, canvas.width, canvas.height);
    }
    function planMeasurement(feet) {
        const unit = field('unit')?.value || 'ft';
        if (unit === 'ft') {
            const inch = Math.round(feet*12);
            return Math.floor(inch/12) + '\u2032 ' + inch%12 + '\u2033';
        }
        return (feet * {m:.3048,cm:30.48,mm:304.8}[unit]).toFixed(unit==='m' ? 2 : 0) + ' ' + unit;
    }

    function drawPlan(plan) {
        clearDrawing();
        const column = canvas.width / plan.floors;
        const scale = Math.min((column - 32) / plan.plot.w, (canvas.height - 60) / plan.plot.d);
        plan.floor_list.forEach(({level, rooms}, index) => {
            const x = index * column + (column - plan.plot.w * scale) / 2;
            const y = 26;
            ctx.strokeStyle = '#64766f';
            ctx.strokeRect(x, y, plan.plot.w * scale, plan.plot.d * scale);
            ctx.font = 'bold 14px sans-serif';
            ctx.fillStyle = '#182722';
            ctx.fillText('Floor ' + (level + 1), x + 3, 18);
            rooms.forEach((room, i) => {
                const left = x + room.x * scale, top = y + room.y * scale;
                const w = room.w * scale, h = room.h * scale;
                ctx.fillStyle = field('style')?.value === 'technical' ? '#fff' : ['#e5e4d2', '#dcebe6', '#ead9cd'][i % 3];
                ctx.fillRect(left, top, w, h);
                ctx.strokeStyle = '#354941';
                ctx.strokeRect(left, top, w, h);
                ctx.save();
                ctx.beginPath(); ctx.rect(left, top, w, h); ctx.clip();
                ctx.fillStyle = '#172723';
                ctx.font = Math.max(8, Math.min(15, scale * 1.7)) + 'px sans-serif';
                const name = String(room.label || room.type).replaceAll('_', ' ');
                ctx.fillText(name, left + 3, top + 14);
                if (field('dimensions')?.checked !== false) {
                    ctx.fillText(planMeasurement(room.w) + ' \u00d7 ' + planMeasurement(room.h), left + 3, top + 29);
                }
                const furniture = {bedroom:[5,6.5], master:[6,6.5], living:[6,2.5], lounge:[5,2.5], dining:[4,3], kitchen:[5,2]}[room.type];
                if (field('furniture')?.checked && furniture) {
                    const [fw, fh] = furniture.map(feet => feet * scale);
                    if (fw + 8 <= w && fh + 36 <= h) {
                        ctx.fillStyle = '#a8b8ab';
                        ctx.fillRect(left + w - fw - 4, top + h - fh - 4, fw, fh);
                        ctx.strokeRect(left + w - fw - 4, top + h - fh - 4, fw, fh);
                    }
                }
                ctx.restore();
            });
        });
    }

    function drawCAD(data) {
        clearDrawing();
        const scale = Math.min((canvas.width - 48) / data.width, (canvas.height - 48) / data.height);
        ctx.strokeStyle = '#123e46';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        for (const [ax,ay,bx,by] of data.lines) {
            ctx.moveTo(24 + ax * scale, 24 + (data.height-ay) * scale);
            ctx.lineTo(24 + bx * scale, 24 + (data.height-by) * scale);
        }
        ctx.stroke();
    }

    function drawModel(plan, inputs) {
        const display = field('webgl');
        display.hidden = false;
        if (renderer) renderer.dispose();
        display.replaceChildren();
        renderer = new THREE.WebGLRenderer({antialias: true});
        renderer.setPixelRatio(Math.min(devicePixelRatio,2));
        display.append(renderer.domElement);
        const scene = new THREE.Scene();
        scene.background = new THREE.Color('#e0eae4');
        const camera = new THREE.PerspectiveCamera(45, 1, .1, 2000);
        scene.add(new THREE.HemisphereLight('#ffffff', '#596761', 2));
        const light = new THREE.DirectionalLight('#ffffff', 1.1);
        light.position.set(30,60,20); scene.add(light);
        const unit = .3048;
        const center = new THREE.Vector3(plan.plot.w*unit/2, plan.floors*plan.floor_height*unit/2, plan.plot.d*unit/2);
        const extent = Math.max(plan.plot.w, plan.plot.d, plan.floors*plan.floor_height)*unit;
        let angle = .7, elevation = .6, distance = extent*1.85;
        const roomCount = plan.floor_list.reduce((total, floor) => total + floor.rooms.length, 0);
        const subdivisions = Math.min(inputs?.subdivisions || 1, Math.max(1, Math.floor(Math.sqrt(120000 / (12 * roomCount)))));
        plan.floor_list.forEach(({level,rooms}) => rooms.forEach(room => {
            const height = plan.floor_height*unit-.10;
            const geometry = new THREE.BoxGeometry(room.w*unit, height, room.h*unit, subdivisions, subdivisions, subdivisions);
            const mesh = new THREE.Mesh(geometry,new THREE.MeshStandardMaterial({
                color:'#9ebbb3', metalness:inputs?.pbr ? .65 : 0, roughness:inputs?.pbr ? .3 : .85
            }));
            mesh.position.set((room.x+room.w/2)*unit,level*plan.floor_height*unit+height/2,(room.y+room.h/2)*unit);
            scene.add(mesh);
            mesh.add(new THREE.LineSegments(new THREE.EdgesGeometry(geometry),new THREE.LineBasicMaterial({color:'#59726a'})));
        }));
        const ground = new THREE.Mesh(new THREE.PlaneGeometry(plan.plot.w*unit,plan.plot.d*unit),
            new THREE.MeshStandardMaterial({color:'#b6c6ab',side:THREE.DoubleSide}));
        ground.rotation.x = -Math.PI/2;
        ground.position.set(center.x,-.02,center.z); scene.add(ground);
        renderModel = () => {
            const w = Math.max(1,display.clientWidth), h = Math.max(1,display.clientHeight);
            renderer.setSize(w,h,false);
            renderer.domElement.style.width = '100%'; renderer.domElement.style.height = '100%';
            camera.aspect = w/h; camera.updateProjectionMatrix();
            camera.position.set(center.x+distance*Math.cos(elevation)*Math.sin(angle),
                center.y+distance*Math.sin(elevation),center.z+distance*Math.cos(elevation)*Math.cos(angle));
            camera.lookAt(center);
            renderer.render(scene,camera);
        };
        let drag;
        renderer.domElement.onpointerdown = e => { drag=[e.clientX,e.clientY]; renderer.domElement.setPointerCapture(e.pointerId); };
        renderer.domElement.onpointermove = e => {
            if (!drag) return;
            angle -= (e.clientX-drag[0])*.012;
            elevation = Math.min(1.4,Math.max(.15,elevation+(e.clientY-drag[1])*.012));
            drag=[e.clientX,e.clientY]; renderModel();
        };
        renderer.domElement.onpointerup = renderer.domElement.onpointercancel = () => { drag=null; };
        renderer.domElement.onwheel = e => {
            e.preventDefault();
            distance=Math.max(extent*.55,Math.min(extent*4,distance*Math.exp(e.deltaY*.001)));
            renderModel();
        };
        renderModel();
    }

    function show(data) {
        result = data;
        field('example').hidden = true;
        canvas.hidden = kind === 'model';
        field('actions').hidden = false;
        const info = field('plan-info');
        if (kind === 'cad') {
            field('raster').hidden = true;
            drawCAD(data);
            info.textContent = data.lines.length + ' traced segments. Drawing width ' + data.width + ' m.';
        } else {
            if (kind === 'model') {
                try { drawModel(data.plan, data.inputs); }
                catch { field('webgl').hidden = true; canvas.hidden = false; drawPlan(data.plan); notice('WebGL unavailable. The floor plan and GLB download are available.'); }
            } else drawPlan(data.plan);
            info.textContent = data.plan.sketch ? 'Extruded wall trace ? ' + data.plan.floor_list[0].rooms.length + ' segments.' : data.plan.plot.w + ' × ' + data.plan.plot.d + ' ft plot · ' +
                data.plan.floors + ' floor(s) · ' + data.plan.built_area.toLocaleString() + ' sq ft estimated built area.';
        }
    }

    for (const name of ['style','unit','dimensions','furniture']) field(name)?.addEventListener('change', () => {
        if (result?.plan) drawPlan(result.plan);
    });
    const form = field('form');
    if (form?.elements.prompt) {
        const examples = ['3 bedroom modern house 30x40 two floors','2 bedroom compact house 25x40 single floor north facing','4 bedroom duplex 40x60 east facing'];
        let index = 0;
        const updateCount = () => { field('count').textContent = form.elements.prompt.value.length + ' / 5000'; };
        field('example-brief').onclick = () => { form.elements.prompt.value = examples[++index % examples.length]; updateCount(); };
        field('clear-brief').onclick = () => { form.elements.prompt.value = ''; updateCount(); form.elements.prompt.focus(); };
        form.elements.prompt.addEventListener('input', updateCount);
        updateCount();
    }
    if (form) form.onsubmit = async event => {
        event.preventDefault();
        const submit = form.querySelector('button[type="submit"], button:not([type])');
        submit.disabled = true;
        notice('Preparing your preview…');
        try {
            let data;
            if (kind === 'cad') data = await (await send('/api/convert/dxf', new FormData(form))).json();
            else {
                const inputs = Object.fromEntries(new FormData(form));
                for (const key of ['w','d','beds','floors']) {
                    if (inputs[key]) inputs[key] = Number(inputs[key]);
                    else delete inputs[key];
                }
                if (kind === 'model') {
                    delete inputs.sketch;
                    inputs.subdivisions = Number(inputs.subdivisions);
                    inputs.pbr = form.elements.pbr.checked;
                    const sketch = form.elements.sketch.files[0];
                    if (sketch) {
                        const source = new FormData();
                        source.set('image', sketch);
                        source.set('width', String((inputs.w || 30) * .3048));
                        source.set('skip_short', '1');
                        const outline = await (await send('/api/convert/dxf', source)).json();
                        if (outline.lines.length > 500) throw new Error('Use a simpler outline with fewer wall lines.');
                        inputs.sketch_lines = outline.lines;
                    }
                }
                const endpoint = kind === 'model' ? '/api/studio/model-preview' : '/api/generate/floorplan';
                const generated = await (await send(endpoint, inputs)).json();
                data = {...generated, inputs};
            }
            selectTab('preview');
            notice('Preview ready.');
            show(data);
            if (kind === 'cad') {
                if (rasterUrl) URL.revokeObjectURL(rasterUrl);
                rasterUrl = URL.createObjectURL(form.elements.image.files[0]);
                const figure = field('raster');
                figure.querySelector('img').src = data.preview || rasterUrl;
                figure.hidden = false;
            }
            const {preview, ...historyData} = data;
            remember(kind === 'cad' ? 'CAD trace' : data.plan.beds + ' bedroom concept', historyData);
        } catch (error) { notice(error.message); }
        finally { submit.disabled = false; }
    };

    field('download').onclick = async () => {
        if (!result) return;
        try {
            if (kind === 'model') save(await (await send('/api/generate/3d',result.inputs)).blob(),'house-concept.glb');
            else if (kind === 'floorplan') canvas.toBlob(blob => { if (blob) save(blob,'house-plan.png'); });
            else if (kind === 'cad') {
                const drawing = await send('/api/studio/dxf', result.lines);
                save(await drawing.blob(), 'traced-plan.dxf');
            }
        } catch (error) { notice(error.message); }
    };
    if (field('dwg')) field('dwg').onclick = async () => {
        if (!result) return;
        try { save(await (await send('/api/studio/dwg', result.lines)).blob(),'traced-plan.dwg'); }
        catch (error) { notice(error.message); }
    };
    if (field('copy')) field('copy').onclick = async () => {
        try { await navigator.clipboard.writeText(location.origin + location.pathname); notice('Studio link copied.'); }
        catch { notice('Copy the Studio address from your browser.'); }
    };
    if (field('editor')) field('editor').onclick = event => {
        if (!result?.plan) return;
        const plan = result.plan;
        const scale = Math.min(920/plan.plot.w, 600/plan.plot.d);
        const width = 960/scale*.3048;
        const shapes = [];
        for (const room of plan.floor_list[0].rooms) {
            const x=20+room.x*scale, y=20+room.y*scale, w=room.w*scale, h=room.h*scale;
            const corners = [[x,y],[x+w,y],[x+w,y+h],[x,y+h]];
            corners.forEach((a,index) => shapes.push({type:'wall',color:'#344951',a,b:corners[(index+1)%4]}));
        }
        try { sessionStorage.setItem('studio-plan-handoff', JSON.stringify({version:1,width,shapes})); }
        catch { event.preventDefault(); notice('Browser storage is unavailable for opening the generated plan in the editor.'); }
    };
    if (field('fullscreen')) field('fullscreen').onclick = () => {
        if (!field('webgl').hidden) field('webgl').requestFullscreen?.();
    };
    window.addEventListener('resize', () => { if (renderModel) renderModel(); });
    document.addEventListener('fullscreenchange', () => { if (renderModel) renderModel(); });

    if (kind === 'photo') {
        const photoForm = work.querySelector('#photoForm');
        const output = work.querySelector('#photoResult');
        const download = work.querySelector('#photoDownload');
        const photoStatus = work.querySelector('#photoStatus');
        const compare = document.createElement('div');
        compare.className = 'studio-photo-comparison';
        const original = document.createElement('img');
        original.alt = 'Original uploaded photo';
        original.hidden = true;
        const label = document.createElement('label');
        label.textContent = 'Reveal the generated image ';
        label.hidden = true;
        const slider = document.createElement('input');
        slider.type = 'range'; slider.min = 0; slider.max = 100; slider.value = 50;
        label.append(slider);
        compare.append(original,output);
        stage.append(photoStatus,compare,label,download);
        output.addEventListener('load', () => {
            field('example').hidden = true;
            selectTab('preview');
            if (!original.hidden) {
                compare.classList.add('is-comparing');
                label.hidden = false;
                compare.style.setProperty('--studio-reveal',slider.value+'%');
            }
            fetch(output.src).then(response => response.blob()).then(blob => rememberMedia('Image generated', blob, 'house-design.jpg')).catch(() => {});
        });
        slider.oninput = () => compare.style.setProperty('--studio-reveal',slider.value+'%');
        photoForm.elements.image.addEventListener('change', () => {
            if (originalUrl) URL.revokeObjectURL(originalUrl);
            const file = photoForm.elements.image.files[0];
            originalUrl = file ? URL.createObjectURL(file) : null;
        });
        photoForm.addEventListener('submit', () => {
            original.hidden = photoForm.elements.mode.value === 'generate' || !originalUrl;
            if (!original.hidden) original.src = originalUrl;
            compare.classList.remove('is-comparing');
            label.hidden = true;
            field('example').hidden = true;
        });
        const preset = work.querySelector('[data-photo-preset]');
        const position = work.querySelector('[data-photo-position]');
        const briefMode = work.querySelector('[data-photo-brief-mode]');
        const layout = work.querySelector('[data-photo-layout]');
        function updateBrief() {
            photoForm.elements.prompt.value = position
                ? 'Show a ' + preset.value.toLowerCase() + ' at ' + position.value.toLowerCase() +
                    '. Keep the existing camera angle and preserve features outside the proposed addition.'
                : 'Show a ' + preset.value.toLowerCase() + ' in a realistic home interior, with readable scale and natural light.';
            if (layout?.checked) {
                photoForm.elements.prompt.value += ' Keep doors and walkways clear and preserve the existing room layout.';
            }
        }
        if (preset) preset.onchange = updateBrief;
        if (position) position.onchange = updateBrief;
        if (layout) layout.onchange = updateBrief;
        briefMode?.addEventListener('change', () => {
            const custom = briefMode.value === 'custom';
            work.querySelector('[data-photo-template]').hidden = custom;
            if (custom) {
                photoForm.elements.prompt.value = '';
                photoForm.elements.prompt.focus();
            } else updateBrief();
        });
    }
    if (kind === 'video') {
        const videoCanvas = work.querySelector('[data-room-canvas]');
        const reel = work.querySelector('video');
        stage.append(reel, videoCanvas, work.querySelector('[data-room-status]'));
        field('example').hidden = true;
        let reelUrl;
        for (const action of ['preview', 'download']) {
            work.querySelector('[data-room-' + action + ']').addEventListener('click', () => {
                reel.pause();
                reel.hidden = true;
            });
        }
        work.addEventListener('studio:video-result', event => {
            if (reelUrl) URL.revokeObjectURL(reelUrl);
            reelUrl = URL.createObjectURL(event.detail.blob);
            reel.src = reelUrl;
            reel.hidden = false;
            videoCanvas.hidden = true;
            rememberMedia('Room video', event.detail.blob, event.detail.filename);
        });
    }
}
