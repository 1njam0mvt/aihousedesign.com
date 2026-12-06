/* A staged architectural study, rendered on demand in a dedicated viewer. */
(function () {
    'use strict';
    const dialog = document.getElementById('buildModel');
    if (!dialog) return;
    const viewport = dialog.querySelector('.model-viewport');
    const stage = dialog.querySelector('#modelStage');
    const orbit = dialog.querySelector('#modelOrbit');
    let renderer, scene, camera, phases;
    let failed = false;

    function buildVilla() {
        phases = Array.from({length: 6}, () => {
            const group = new THREE.Group();
            scene.add(group);
            return group;
        });
        const palette = {};
        function material(color) {
            if (!palette[color]) {
                palette[color] = new THREE.MeshStandardMaterial({
                    color: new THREE.Color(color).convertSRGBToLinear(), roughness: .78
                });
            }
            return palette[color];
        }
        const box = new THREE.BoxGeometry(1, 1, 1);
        function block(group, x, y, z, w, h, d, color) {
            const mesh = new THREE.Mesh(box, material(color));
            mesh.scale.set(w, h, d);
            mesh.position.set(x, y, z);
            mesh.castShadow = mesh.receiveShadow = true;
            phases[group].add(mesh);
        }
        const concrete = 0xc3baab, stone = 0xe4ddc9, metal = 0x343c39;
        const cedar = 0xa06a40, glass = 0x47676c;
        // A stepped site plinth, terrace and two offset residential volumes.
        block(0, 0, -.32, 0, 17, .6, 13, 0x899575);
        block(0, 0, .06, -.5, 11, .24, 7, concrete);
        block(0, 1.6, .05, 3.8, 10, .19, 3, 0xc9b799);
        for (const x of [-4.8, 0, 4.8]) for (const z of [-3.4, 2.4]) {
            block(1, x, 1.5, z, .28, 2.8, .28, concrete);
        }
        block(1, 0, 2.96, -.5, 10.6, .32, 6.6, concrete);
        for (const x of [-4.2, 1.8]) for (const z of [-3, 1.3]) {
            block(1, x, 4.38, z, .22, 2.55, .22, concrete);
        }
        block(2, 0, 1.52, -3.38, 9.8, 2.64, .23, stone);
        block(2, -4.8, 1.52, -.45, .28, 2.64, 6, stone);
        block(2, -1, 4.37, -2.98, 6.6, 2.55, .25, stone);
        block(2, -4.2, 4.37, -.84, .24, 2.55, 4.5, stone);
        block(2, -2.9, 1.5, 2.45, 3.7, 2.7, .26, cedar);
        block(3, -1.2, 5.78, -.8, 7.6, .3, 5.5, metal);
        block(3, -1.2, 5.59, -.8, 7.5, .12, 5.4, cedar);
        // Recessed glazing, dark mullions, timber screen and terrace guard.
        for (const [x,y,z,w,h,d] of [
            [1.91,1.55,2.37,5.7,2.58,.12], [4.78,1.55,-.47,.12,2.58,5.8],
            [-1.13,4.36,1.34,6.12,2.45,.12], [1.92,4.36,-.84,.12,2.45,4.4]
        ]) {
            block(4,x,y,z,w,h,d,glass);
            for (let i=0;i<=4;i++) {
                block(4,x+(w>d ? w*(i/4-.5) : 0),y,z+(d>w ? d*(i/4-.5) : 0),
                    w>d ? .065 : .18,h,d>w ? .065 : .18,metal);
            }
        }
        for (let i=0;i<18;i++) block(4,-4.65+i*.2,1.53,2.64,.07,2.6,.13,cedar);
        block(4,-3.3,1.32,2.75,1,2.32,.12,0x544331);
        block(4,3.55,4,2.55,3.1,.08,.08,metal);
        for (const x of [2.05,3.55,5.05]) block(4,x,3.53,2.55,.06,.94,.06,metal);
        for (let i=0;i<12;i++) block(4,2.1+i*.26,5.36,.3,.12,.17,4.9,cedar);
        block(4,5,4.18,2.56,.11,2.53,.11,metal);
        block(5,1.6,.17,4,7.6,.12,2.25,0xefe8d6);
        block(5,1.6,.245,4,7.24,.04,1.93,0x498d91);
        for (let i=0;i<5;i++) block(5,-3.35,.075,3+i*.66,1.3,.12,.48,stone);
        const foliage = new THREE.IcosahedronGeometry(1,1);
        for (const [x,z,size] of [[-6,-3,1.15],[-6.6,.3,.9],[6.5,-2,1.18],[6,3.8,.72]]) {
            block(5,x,.82,z,.18,1.7,.18,cedar);
            for (const [dx,dy,dz,r,color] of [[0,2,0,1,0x546947],[.45,1.78,.16,.7,0x73845b],[-.36,1.86,-.28,.74,0x657c53]]) {
                const crown = new THREE.Mesh(foliage,material(color));
                crown.position.set(x+dx,dy*size,z+dz);
                crown.scale.setScalar(r*size); crown.castShadow = true;
                phases[5].add(crown);
            }
        }
    }

    function draw() {
        if (!dialog.open || !renderer || failed) return;
        const w = viewport.clientWidth, h = viewport.clientHeight;
        if (!w || !h) return;
        renderer.setSize(w,h,false);
        const halfHeight = Math.max(7.4, 11.5*h/w);
        camera.top = halfHeight; camera.bottom = -halfHeight;
        camera.right = halfHeight*w/h; camera.left = -camera.right;
        const angle = Number(orbit.value)*Math.PI/180;
        camera.position.set(25*Math.sin(angle),15,25*Math.cos(angle));
        camera.lookAt(0,1.8,0);
        camera.updateProjectionMatrix();
        phases.forEach((g,i) => { g.visible = i <= Number(stage.value); });
        renderer.render(scene,camera);
    }

    function showStill() {
        failed = true;
        if (renderer) renderer.domElement.hidden = true;
        const img = dialog.querySelector('.model-still');
        img.src = img.dataset.src; img.hidden = false;
        dialog.querySelector('.model-fallback').hidden = false;
        stage.parentElement.hidden = orbit.parentElement.hidden = true;
    }

    function initialize() {
        scene = new THREE.Scene();
        scene.background = new THREE.Color(0xd8ded9);
        camera = new THREE.OrthographicCamera(-10,10,7,-7,.1,100);
        renderer = new THREE.WebGLRenderer({antialias:true, powerPreference:'low-power'});
        renderer.setPixelRatio(Math.min(devicePixelRatio, 1.75));
        renderer.outputEncoding = THREE.sRGBEncoding;
        renderer.toneMapping = THREE.ACESFilmicToneMapping;
        renderer.toneMappingExposure = .95;
        renderer.shadowMap.enabled = true;
        renderer.shadowMap.type = THREE.PCFSoftShadowMap;
        const canvas = renderer.domElement;
        canvas.setAttribute('role','img');
        canvas.setAttribute('aria-label','Three-dimensional courtyard house with a timber facade, roof terrace and pool');
        viewport.appendChild(canvas);
        scene.add(new THREE.HemisphereLight(0xfff4dd,0x728073,.82));
        const sun = new THREE.DirectionalLight(0xffecd3,1.45);
        sun.position.set(-8,16,10); sun.castShadow = true;
        Object.assign(sun.shadow.camera,{left:-13,right:13,top:13,bottom:-13});
        sun.shadow.mapSize.set(1024,1024); sun.shadow.normalBias = .035;
        scene.add(sun);
        const floor = new THREE.Mesh(new THREE.PlaneGeometry(160,160),new THREE.MeshStandardMaterial({color:0xc6cfc4}));
        floor.rotation.x = -Math.PI/2; floor.position.y = -.63; floor.receiveShadow = true;
        scene.add(floor);
        buildVilla();
        let lastX;
        canvas.onpointerdown = e => { canvas.setPointerCapture(e.pointerId); lastX=e.clientX; };
        canvas.onpointermove = e => {
            if (!canvas.hasPointerCapture(e.pointerId)) return;
            orbit.value = ((Number(orbit.value)+(e.clientX-lastX)*.65+540)%360)-180;
            lastX=e.clientX; draw();
        };
        canvas.addEventListener('webglcontextlost',showStill);
        new ResizeObserver(draw).observe(viewport);
    }
    stage.onchange = orbit.oninput = draw;
    document.getElementById('openBuildModel').onclick = () => {
        dialog.showModal();
        try { if (!renderer && !failed) initialize(); draw(); }
        catch (error) { showStill(); }
    };
    document.getElementById('closeBuildModel').onclick = () => dialog.close();
})();
