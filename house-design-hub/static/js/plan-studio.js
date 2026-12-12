/* The drawing stores canvas coordinates. CAD units are metres, with Y increasing upwards. */
(() => {
    const byId = id => document.getElementById(id);
    const canvas = byId('planCanvas'), ctx = canvas.getContext('2d');
    const width = byId('planWidth'), tool = byId('drawTool');
    const status = message => { byId('drawStatus').textContent = message; };
    let shapes = [], start = null, reference = null, loadId = 0;
    let flagged = new Set();
    function clearAudit() {
        flagged.clear();
        byId('studioAuditResults').replaceChildren();
    }
    const validPoint = p => Array.isArray(p) && p.length === 2 && p.every(Number.isFinite)
        && p[0] >= 0 && p[0] <= canvas.width && p[1] >= 0 && p[1] <= canvas.height;
    function draw() {
        ctx.fillStyle = '#faf9f4'; ctx.fillRect(0, 0, canvas.width, canvas.height);
        if (reference) {
            const scale = Math.min(canvas.width / reference.width, canvas.height / reference.height);
            const w = reference.width * scale, h = reference.height * scale;
            ctx.drawImage(reference, (canvas.width-w)/2, (canvas.height-h)/2, w, h);
        }
        for (const [index, shape] of shapes.entries()) {
            const [x,y] = shape.a, [endX,endY] = shape.b;
            ctx.strokeStyle = flagged.has(index) ? "#c11d2e" : shape.color; ctx.fillStyle = shape.color;
            ctx.lineWidth = shape.type === 'wall' ? 4 : 2;
            if (shape.type === 'wall') {
                ctx.beginPath(); ctx.moveTo(x,y); ctx.lineTo(endX,endY); ctx.stroke();
            } else if (shape.type === 'door') {
                const radius = Math.hypot(endX-x, endY-y);
                const angle = Math.atan2(endY-y, endX-x);
                ctx.beginPath();
                ctx.moveTo(x,y);
                ctx.arc(x,y,radius,angle,angle+Math.PI/2);
                ctx.closePath();
                ctx.stroke();
            } else {
                ctx.globalAlpha = shape.type === 'finish' ? .38 : .75;
                ctx.fillRect(x,y,endX-x,endY-y); ctx.globalAlpha = 1;
                ctx.strokeRect(x,y,endX-x,endY-y);
                if (!byId('studio-editing').open && shape.type !== 'finish') {
                    ctx.font = '16px sans-serif'; ctx.fillStyle = '#17241d';
                    ctx.fillText(shape.type, Math.min(x,endX)+4, Math.min(y,endY)+18);
                }
            }
            if (!byId('studio-editing').open) continue;
            ctx.font = 'bold 15px sans-serif';
            const label = shape.type + ' #' + (index + 1);
            const labelX = Math.min(canvas.width - ctx.measureText(label).width - 8, Math.min(x,endX)+4);
            const labelY = Math.min(canvas.height - 3, Math.min(y,endY)+18);
            ctx.fillStyle = '#faf9f4';
            ctx.fillRect(labelX-2,labelY-13,ctx.measureText(label).width+4,16);
            ctx.fillStyle = '#17241d';
            ctx.fillText(label,labelX,labelY);
        }
        if (start) {
            ctx.fillStyle = '#bb4824'; ctx.beginPath(); ctx.arc(...start,5,0,Math.PI*2); ctx.fill();
        }
        byId('detectWalls').disabled = !reference;
        if (byId('studioModel').open) drawModel();
    }
    // Orthographic projection with depth-sorted faces also works on devices without WebGL.
    function drawModel() {
        const preview=byId('studioPreview'), pen=preview.getContext('2d');
        const angle=Number(byId('studioAngle').value)*Math.PI/180;
        const cos=Math.cos(angle), sin=Math.sin(angle);
        const metres=width.valueAsNumber || 12;
        const unit=canvas.width/metres;
        const heightFor={wall:2.6,sofa:.85,desk:.74,table:.76,bed:.55,planting:.35,finish:.02};
        const faces=[];
        function project(x,y,z) {
            x-=canvas.width/2; y-=canvas.height/2;
            const depth=x*sin+y*cos;
            return [x*cos-y*sin,depth*.52-z*.85,depth+z*.6];
        }
        function face(points,color,shade) {
            faces.push({points,color,shade,depth:points.reduce((sum,p)=>sum+p[2],0)/points.length});
        }
        face([[0,0],[960,0],[960,640],[0,640]].map(p=>project(...p,0)),'#dedbd0',0);
        for (const s of shapes) {
            if (s.type === 'door') continue;
            let corners;
            if (s.type==='wall') {
                const dx=s.b[0]-s.a[0], dy=s.b[1]-s.a[1], length=Math.hypot(dx,dy);
                if (!length) continue;
                const u=-dy/length*unit*.07, v=dx/length*unit*.07;
                corners=[[s.a[0]+u,s.a[1]+v],[s.b[0]+u,s.b[1]+v],[s.b[0]-u,s.b[1]-v],[s.a[0]-u,s.a[1]-v]];
            } else corners=[s.a,[s.b[0],s.a[1]],s.b,[s.a[0],s.b[1]]];
            const top=corners.map(p=>project(...p,heightFor[s.type]*unit)), bottom=corners.map(p=>project(...p,0));
            for (let j=0;j<4;j++) {
                const next=(j+1)%4; face([bottom[j],bottom[next],top[next],top[j]],s.color,j%2===0?.16:.28);
            }
            face(top,s.color,0);
        }
        let left=Infinity,right=-Infinity,low=Infinity,high=-Infinity;
        for (const f of faces) for (const [x,y] of f.points) {
            left=Math.min(left,x);right=Math.max(right,x);low=Math.min(low,y);high=Math.max(high,y);
        }
        const zoom=Math.min(750/(right-left),430/(high-low));
        pen.fillStyle='#f3f3ef';pen.fillRect(0,0,800,480);
        const ground=faces.shift();faces.sort((a,b)=>a.depth-b.depth);faces.unshift(ground);
        for (const f of faces) {
            pen.beginPath();f.points.forEach(([x,y],i)=>{
                const px=400+(x-(left+right)/2)*zoom,py=240+(y-(low+high)/2)*zoom;
                if (i===0) pen.moveTo(px,py); else pen.lineTo(px,py);
            });
            pen.closePath();pen.fillStyle=f.color;pen.fill();
            if (f.shade) {pen.fillStyle='rgba(0,0,0,'+f.shade+')';pen.fill();}
        }
    }
    byId('studioAngle').oninput=drawModel;
    byId('studioModel').ontoggle=draw;
    byId('studio-editing').ontoggle=draw;
    width.onchange=()=>{clearAudit();draw();};
    byId('detectWalls').onclick=()=>{
        if (!reference) return;
        const layer=document.createElement('canvas');layer.width=480;layer.height=320;
        const pen=layer.getContext('2d'),ratio=Math.min(480/reference.width,320/reference.height);
        const w=reference.width*ratio,h=reference.height*ratio;
        pen.fillStyle='white';pen.fillRect(0,0,480,320);pen.drawImage(reference,(480-w)/2,(320-h)/2,w,h);
        const pixels=pen.getImageData(0,0,480,320).data;
        const lines=[];
        for (const horizontal of [true,false]) {
            const rows=horizontal?320:480, cols=horizontal?480:320;
            let previous=[];
            for (let row=0;row<rows;row++) {
                let first=-1; const runs=[];
                for (let col=0;col<=cols;col++) {
                    const index=4*(horizontal?row*480+col:col*480+row);
                    const ink=col<cols && pixels[index]+pixels[index+1]+pixels[index+2]<260;
                    if (ink && first<0) first=col;
                    if (!ink && first>=0) {
                        if (col-first>=18) {
                            runs.push([first,col]);
                            if (!previous.some(([a,b])=>Math.abs(a-first)<4 && Math.abs(b-col)<4)) {
                                const p=n=>horizontal?[2*n,2*row]:[2*row,2*n];
                                lines.push({type:'wall',color:'#47514c',a:p(first),b:p(col-1)});
                            }
                        }
                        first=-1;
                    }
                }
                previous=runs;
            }
        }
        if (!lines.length || lines.length>1000) {status('Use a clearer dark-line sketch or trace walls manually.');return;}
        shapes.push(...lines);clearAudit();draw();status(lines.length+' ink lines traced. Review the drawing before exporting.');
    };
    function place(p) {
        if (!validPoint(p)) { status('Choose a point inside the canvas.'); return; }
        if (!start) { start = p; status('Place the second point.'); }
        else {
            if (tool.value === 'door') {
                if (Math.abs(p[0]-start[0]) >= Math.abs(p[1]-start[1])) p[1] = start[1];
                else p[0] = start[0];
            }
            if (start[0]===p[0] && start[1]===p[1]) return;
            clearAudit();
            shapes.push({type:tool.value, color:byId('finishColour').value, a:start, b:p});
            start = null; status('Item placed.');
        }
        draw();
    }
    canvas.onclick = e => place([e.offsetX*canvas.width/canvas.clientWidth,e.offsetY*canvas.height/canvas.clientHeight]);
    byId('pointForm').onsubmit = e => {
        e.preventDefault();
        if (!width.reportValidity()) return;
        const scale = canvas.width / width.valueAsNumber;
        place([byId('pointX').valueAsNumber*scale,canvas.height-byId('pointY').valueAsNumber*scale]);
    };
    byId('undoPoint').onclick = () => { if (start) start=null; else shapes.pop(); clearAudit(); draw(); status('Drawing updated.'); };
    tool.onchange = () => { start=null; draw(); };
    function download(name,blob) {
        const link = document.createElement('a'); link.download=name;
        link.href=URL.createObjectURL(blob); link.click();
        setTimeout(() => URL.revokeObjectURL(link.href),1000);
    }
    byId('exportPng').onclick = () => canvas.toBlob(blob => download('house-design.png',blob));
    function loadImage(src) {
        const image = new Image(); image.src=src;
        return image.decode().then(() => image);
    }
    byId('referenceFile').onchange = async e => {
        const file=e.target.files[0]; if (!file) return;
        const ticket=++loadId, src=URL.createObjectURL(file);
        try {
            const image=await loadImage(src);
            if (ticket!==loadId) return;
            const surface=document.createElement('canvas');
            const scale=Math.min(1,1600/Math.max(image.width,image.height));
            surface.width=Math.max(1,Math.round(image.width*scale)); surface.height=Math.max(1,Math.round(image.height*scale));
            surface.getContext('2d').drawImage(image,0,0,surface.width,surface.height);
            reference=surface; draw(); status('Reference loaded.');
        } catch { status('Could not read this image.'); }
        finally { URL.revokeObjectURL(src); }
    };
    byId('saveDrawing').onclick = () => {
        if (!width.reportValidity()) return;
        const image=reference && (reference instanceof HTMLCanvasElement ? reference.toDataURL() : reference.src);
        download('house-project.json',new Blob([JSON.stringify({version:1,width:width.valueAsNumber,image,shapes})],{type:'application/json'}));
    };
    byId('openDrawing').onchange = async e => {
        const file=e.target.files[0]; if (!file) return;
        const ticket=++loadId;
        try {
            if (file.size>24*1024*1024) throw Error();
            const project=JSON.parse(await file.text());
            const types=Array.from(tool.options,o => o.value);
            if (project.version!==1 || !Number.isFinite(project.width) || project.width<.1 || project.width>1000 ||
                !Array.isArray(project.shapes) || project.shapes.length>20000 ||
                !project.shapes.every(s => types.includes(s.type) && /^#[a-f0-9]{6}$/i.test(s.color) && validPoint(s.a) && validPoint(s.b))) throw Error();
            if (project.image && !/^data:image\/png;base64,/.test(project.image)) throw Error();
            const image=project.image ? await loadImage(project.image) : null;
            if (ticket!==loadId) return;
            reference=image; shapes=project.shapes; start=null; width.value=project.width; clearAudit(); draw(); status('Project opened.');
        } catch { status('Choose a valid studio project file.'); }
    };
    async function exportCad(format) {
        if (!width.reportValidity()) return;
        if (!shapes.length) { status('Place a wall or item before exporting CAD geometry.'); return; }
        const scale=width.valueAsNumber/canvas.width;
        const records=['0','SECTION','2','ENTITIES'];
        const segments=[];
        function line(type,a,b) {
            segments.push([a[0]*scale,(canvas.height-a[1])*scale,b[0]*scale,(canvas.height-b[1])*scale]);
            records.push('0','LINE','8',type.toUpperCase(),'10',a[0]*scale,'20',(canvas.height-a[1])*scale,'30',0,
                '11',b[0]*scale,'21',(canvas.height-b[1])*scale,'31',0);
        }
        for (const {type,a,b} of shapes) {
            if (type==='wall' || type==='door') line(type,a,b);
            else {
                const corner=[a[0],b[1]], opposite=[b[0],a[1]];
                line(type,a,corner); line(type,corner,b); line(type,b,opposite); line(type,opposite,a);
            }
        }
        if (format === 'dwg') {
            try {
                const response = await fetch(byId('exportDwg').dataset.url, {method:'POST',
                    headers:{'Content-Type':'application/json'}, body:JSON.stringify(segments)});
                if (!response.ok) throw Error();
                download('house-plan-metres.dwg', await response.blob());
            } catch { status('DWG export failed. Try a smaller drawing or download DXF.'); }
            return;
        }
        records.push('0','ENDSEC','0','EOF','');
        download('house-plan-metres.dxf',new Blob([records.join('\r\n')],{type:'application/dxf'}));
    }
    byId('exportDxf').onclick = () => exportCad('dxf');
    byId('exportDwg').onclick = () => exportCad('dwg');
    window.attachPlanStudioTools({
        status, validPoint,
        get: () => ({width: width.valueAsNumber, shapes: structuredClone(shapes)}),
        set: (drawing, {clearReference = false} = {}) => {
            if (clearReference) { reference = null; loadId++; }
            shapes = drawing.shapes; width.value = drawing.width; start = null; clearAudit(); draw();
        },
        highlight: items => { flagged = items; draw(); }
    });
    if (location.hash === '#studio-editing' || new URLSearchParams(location.search).has('project')) byId('studio-editing').open = true;
    if (new URLSearchParams(location.search).get('from_plan') === '1') {
        try {
            const plan = JSON.parse(sessionStorage.getItem('studio-plan-handoff'));
            if (plan?.version === 1 && Number.isFinite(plan.width) && plan.width >= .1 && plan.width <= 1000
                    && Array.isArray(plan.shapes) && plan.shapes.length <= 300 &&
                    plan.shapes.every(shape => shape.type === 'wall' && shape.color === '#344951' &&
                        validPoint(shape.a) && validPoint(shape.b))) {
                width.value = plan.width;
                shapes = plan.shapes;
                status('Opened the generated ground-floor lines. Refine the trace before exporting.');
                sessionStorage.removeItem('studio-plan-handoff');
            }
        } catch { status('The generated drawing could not be opened in this browser.'); }
    }
    draw();
})();
