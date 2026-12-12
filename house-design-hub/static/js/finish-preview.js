'use strict';

for (const tool of document.querySelectorAll('[data-finish-preview]')) {
    const field = name => tool.querySelector('[data-finish-' + name + ']');
    const canvas = field('canvas');
    const ctx = canvas.getContext('2d');
    const status = message => { field('status').textContent = message; };
    let image, cursor;
    let points = [];
    let applied = false;
    let loadId = 0;

    function polygon() {
        ctx.beginPath();
        ctx.moveTo(...points[0]);
        points.slice(1).forEach(point => ctx.lineTo(...point));
    }

    function render({marker = false} = {}) {
        if (!image) return;
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        ctx.drawImage(image, 0, 0, canvas.width, canvas.height);
        if (applied) {
            ctx.save();
            polygon();
            ctx.closePath();
            ctx.globalCompositeOperation = 'color';
            ctx.globalAlpha = Number(field('strength').value) / 100;
            ctx.fillStyle = field('color').value;
            ctx.fill();
            ctx.restore();
        } else if (points.length) {
            polygon();
            ctx.lineWidth = 4;
            ctx.strokeStyle = '#fff';
            ctx.stroke();
            ctx.lineWidth = 2;
            ctx.strokeStyle = '#153a42';
            ctx.stroke();
            for (const point of points) {
                ctx.beginPath();
                ctx.arc(...point, 5, 0, Math.PI * 2);
                ctx.fillStyle = '#fff';
                ctx.fill();
                ctx.stroke();
            }
        }
        if (marker && !applied) {
            ctx.beginPath();
            ctx.arc(...cursor, 10, 0, Math.PI * 2);
            ctx.strokeStyle = '#fff';
            ctx.lineWidth = 5;
            ctx.stroke();
            ctx.strokeStyle = '#153a42';
            ctx.lineWidth = 2;
            ctx.stroke();
        }
    }

    function reset() {
        points = [];
        applied = false;
        field('download').disabled = true;
        render();
    }

    async function open(url) {
        const ticket = ++loadId;
        const photo = new Image();
        photo.src = url;
        try {
            await photo.decode();
            if (ticket !== loadId) return;
            const scale = Math.min(1, 1440 / Math.max(photo.naturalWidth, photo.naturalHeight));
            canvas.width = Math.max(1, Math.round(photo.naturalWidth * scale));
            canvas.height = Math.max(1, Math.round(photo.naturalHeight * scale));
            image = photo;
            cursor = [canvas.width / 2, canvas.height / 2];
            field('workspace').hidden = false;
            reset();
            status('Photo ready. Mark at least three corners.');
        } catch {
            if (ticket === loadId) status('Could not open that photo. Choose a JPEG, PNG or WebP.');
        }
    }

    function addPoint(point) {
        if (!image || applied || points.length >= 32) return;
        points.push(point);
        render();
        status(points.length + ' corners marked.');
    }

    field('file').addEventListener('change', async event => {
        const file = event.target.files[0];
        if (!file) return;
        if (file.size > 12_000_000) return status('Choose a photo under 12 MB.');
        const url = URL.createObjectURL(file);
        try { await open(url); } finally { URL.revokeObjectURL(url); }
    });
    field('example').addEventListener('click', () => open(tool.dataset.example));
    canvas.addEventListener('click', event => {
        const box = canvas.getBoundingClientRect();
        addPoint([(event.clientX - box.left) * canvas.width / box.width,
            (event.clientY - box.top) * canvas.height / box.height]);
    });
    canvas.addEventListener('keydown', event => {
        if (!image || applied) return;
        const arrows = {ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1]};
        if (event.key === 'Enter') {
            event.preventDefault();
            addPoint(cursor.slice());
        } else if (arrows[event.key]) {
            event.preventDefault();
            const [dx, dy] = arrows[event.key];
            const distance = event.shiftKey ? 3 : 18;
            cursor = [Math.max(0, Math.min(canvas.width, cursor[0] + distance * dx)),
                Math.max(0, Math.min(canvas.height, cursor[1] + distance * dy))];
            render({marker: true});
        }
    });
    canvas.addEventListener('blur', () => render());
    field('apply').addEventListener('click', () => {
        if (points.length < 3) return status('Mark at least three corners of the surface.');
        applied = true;
        field('download').disabled = false;
        render();
        status('Colour applied to the selected area.');
    });
    field('reset').addEventListener('click', () => {
        reset();
        status('Selection cleared.');
    });
    for (const name of ['color', 'strength']) field(name).addEventListener('input', () => render());
    field('download').addEventListener('click', () => {
        if (!applied) return;
        canvas.toBlob(blob => {
            if (!blob) return status('Could not create the preview file.');
            const url = URL.createObjectURL(blob);
            const link = document.createElement('a');
            link.href = url;
            link.download = 'finish-preview.png';
            link.click();
            setTimeout(() => URL.revokeObjectURL(url), 1000);
        }, 'image/png');
    });
}
