'use strict';

window.attachPlanStudioTools = function (studio) {
    const byId = id => document.getElementById(id);
    const edit = byId('studioEdit');
    const editUndo = byId('studioEditUndo');
    const audit = byId('studioAudit');
    const auditResults = byId('studioAuditResults');
    const furniture = new Set(['sofa', 'table', 'bed', 'desk']);
    let previousEdit = null;
    let shared = null;
    let busy = false;

    function boundaries(shape) {
        return [Math.min(shape.a[0], shape.b[0]), Math.min(shape.a[1], shape.b[1]),
            Math.max(shape.a[0], shape.b[0]), Math.max(shape.a[1], shape.b[1])];
    }

    function formatItem(shape, index) {
        return shape.type + ' #' + (index + 1);
    }

    edit.addEventListener('submit', event => {
        event.preventDefault();
        const command = byId('studioCommand').value.trim();
        const match = /^(?:move\s+(wall|door|sofa|bed|table|desk|finish|planting)\s+#?(\d+)\s+(left|right|up|down)\s+(\d+(?:\.\d+)?)\s*(cm|m)|(?:paint|color|colour)\s+(wall|door|sofa|bed|table|desk|finish|planting)\s+#?(\d+)\s+(#[a-f0-9]{6}))$/i.exec(command);
        if (!match) return studio.status('Try “move wall #1 right 60 cm” or “paint sofa #2 #7c8a68”.');
        const [, moveType, moveIndex, direction, distance, unit, paintType, paintIndex, color] = match;
        const before = studio.get();
        const index = Number(moveIndex || paintIndex) - 1;
        const current = before.shapes[index];
        if (!current || current.type !== (moveType || paintType).toLowerCase()) return studio.status('Choose the matching item number shown on the drawing.');
        if (!Number.isFinite(before.width)) return studio.status('Set a valid canvas width before editing.');
        const next = structuredClone(before.shapes);
        if (moveType) {
            const delta = Number(distance) * (unit.toLowerCase() === 'cm' ? .01 : 1) * 960 / before.width;
            const [dx, dy] = {left: [-delta, 0], right: [delta, 0], up: [0, -delta], down: [0, delta]}[direction.toLowerCase()];
            for (const key of ['a', 'b']) next[index][key] = current[key].map((v, axis) => v + (axis ? dy : dx));
            if (!studio.validPoint(next[index].a) || !studio.validPoint(next[index].b)) return studio.status('That move would place part of the item outside the drawing.');
        } else {
            next[index].color = color;
        }
        studio.set({width: before.width, shapes: next});
        previousEdit = {before, after: JSON.stringify(studio.get())};
        editUndo.disabled = false;
        studio.status(formatItem(next[index], index) + ' updated. Other items were preserved.');
    });

    editUndo.addEventListener('click', () => {
        if (!previousEdit || previousEdit.after !== JSON.stringify(studio.get())) {
            editUndo.disabled = true;
            return studio.status('The drawing has changed since that edit. Save the current version before opening an earlier copy.');
        }
        studio.set(previousEdit.before);
        previousEdit = null;
        editUndo.disabled = true;
        studio.status('Restored the drawing before the command.');
    });

    function overlapping(a, b) {
        return a[0] < b[2] && a[2] > b[0] && a[1] < b[3] && a[3] > b[1];
    }

    function hitsSwing(door, box) {
        const [x, y] = door.a;
        const dx = door.b[0] - x;
        const dy = door.b[1] - y;
        const radius = Math.hypot(dx, dy);
        const signX = Math.sign(dx || -dy);
        const signY = Math.sign(dy || dx);
        const nearX = Math.min(signX * (box[0] - x), signX * (box[2] - x));
        const farX = Math.max(signX * (box[0] - x), signX * (box[2] - x));
        const nearY = Math.min(signY * (box[1] - y), signY * (box[3] - y));
        const farY = Math.max(signY * (box[1] - y), signY * (box[3] - y));
        return farX > 0 && farY > 0 && Math.hypot(Math.max(nearX, 0), Math.max(nearY, 0)) < radius;
    }

    audit.addEventListener('click', () => {
        const {shapes, width} = studio.get();
        if (!Number.isFinite(width)) return studio.status('Set a valid canvas width before checking clearances.');
        if (shapes.length > 2000) return studio.status('Use a drawing with at most 2,000 items for a layout check.');
        const target = byId('studioClearance').valueAsNumber;
        if (!byId('studioClearance').reportValidity()) return;
        const items = shapes.map((shape, index) => ({shape, index, box: boundaries(shape)}));
        const pieces = items.filter(item => furniture.has(item.shape.type));
        const doors = items.filter(item => item.shape.type === 'door');
        if (!doors.length && pieces.length < 2) return studio.status('Draw a door or at least two furniture pieces before running a layout check.');
        const flags = new Set();
        const issues = [];
        const flag = (a, b, message) => {
            flags.add(a.index);
            flags.add(b.index);
            if (issues.length < 30) issues.push(message);
        };
        for (const door of doors) {
            for (const piece of pieces) {
                if (hitsSwing(door.shape, piece.box)) {
                    flag(door, piece, formatItem(piece.shape, piece.index) + ' intersects the swing of ' + formatItem(door.shape, door.index) + '.');
                }
            }
        }
        for (const [index, a] of pieces.entries()) {
            for (const b of pieces.slice(index + 1)) {
                const pair = formatItem(a.shape, a.index) + ' and ' + formatItem(b.shape, b.index);
                if (overlapping(a.box, b.box)) {
                    flag(a, b, pair + ' overlap.');
                    continue;
                }
                const gapX = Math.max(a.box[0] - b.box[2], b.box[0] - a.box[2], 0);
                const gapY = Math.max(a.box[1] - b.box[3], b.box[1] - a.box[3], 0);
                const gap = Math.hypot(gapX, gapY) * width / 960;
                if (gap < target) flag(a, b, pair + ' are ' + gap.toFixed(2) + ' m apart, below your ' + target + ' m target.');
            }
        }
        studio.highlight(flags);
        auditResults.replaceChildren(...issues.map(issue => {
            const li = document.createElement('li');
            li.textContent = issue;
            return li;
        }));
        studio.status(issues.length ? 'Affected items are outlined. Up to 30 findings are listed.' : 'No issues were found in the items checked.');
    });

    async function send(endpoint, data, editor) {
        const response = await fetch(endpoint, {
            method: editor ? 'PUT' : data ? 'POST' : 'GET',
            headers: {'Content-Type': 'application/json', ...(editor ? {Authorization: 'Bearer ' + editor} : {})},
            body: data ? JSON.stringify(data) : undefined
        });
        const result = await response.json();
        if (!response.ok) throw new Error(result.error || 'Project request failed.');
        return result;
    }

    function showRevisions(revisions) {
        const select = byId('studioRevision');
        select.replaceChildren(...revisions.map(revision => {
            const option = document.createElement('option');
            option.value = revision;
            option.textContent = 'Revision ' + revision;
            return option;
        }));
        byId('studioRevisions').hidden = false;
    }

    byId('studioOpenRevision').addEventListener('click', async () => {
        if (busy || !shared) return;
        busy = true;
        try {
            const revision = byId('studioRevision').value;
            const snapshot = await send('/api/projects/' + shared.id + '?revision=' + revision);
            studio.set(snapshot.drawing, {clearReference: true});
            shared = null;
            history.replaceState(null, '', location.pathname);
            byId('studioShareLinks').hidden = true;
            byId('studioRevisions').hidden = true;
            byId('studioShare').textContent = 'Share this copy';
            studio.status('Opened revision ' + snapshot.selected + ' as a copy.');
        } catch (error) {
            studio.status(error.message);
        } finally { busy = false; }
    });

    byId('studioShare').addEventListener('click', async () => {
        if (busy || !byId('planWidth').reportValidity()) return;
        busy = true;
        try {
            const drawing = {version: 1, ...studio.get()};
            if (shared?.editor) {
                const result = await send('/api/projects/' + shared.id, {drawing, revision: shared.revision}, shared.editor);
                shared.revision = result.revision;
                shared.revisions = [result.revision, ...shared.revisions].slice(0, 30);
            } else {
                shared = await send('/api/projects', {drawing});
                shared.revisions = [shared.revision];
            }
            showRevisions(shared.revisions);
            const url = new URL('/projects/' + shared.id, location.origin).href;
            byId('studioViewLink').value = url;
            byId('studioEditorLink').value = url + '#edit=' + encodeURIComponent(shared.editor);
            byId('studioShareLinks').hidden = false;
            studio.status('Shared revision ' + shared.revision + ' saved. The original reference photo was kept private.');
        } catch (error) {
            studio.status(error.message);
        } finally {
            busy = false;
        }
    });

    const id = new URLSearchParams(location.search).get('project');
    const editor = new URLSearchParams(location.hash.slice(1)).get('edit');
    if (id && /^[a-zA-Z0-9_-]{24,64}$/.test(id)) {
        send('/api/projects/' + id).then(result => {
            shared = {id, editor, revision: result.revision, revisions: result.revisions};
            showRevisions(result.revisions);
            studio.set(result.drawing, {clearReference: true});
            byId('studioShare').textContent = editor ? 'Save shared revision' : 'Share a separate copy';
            studio.status('Opened shared revision ' + result.revision + '.');
        }).catch(error => studio.status(error.message));
    }
};
