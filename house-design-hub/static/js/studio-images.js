(() => {
    const form = document.querySelector('#photoForm');
    const mode = form.elements.mode, file = form.elements.image;
    const status = document.querySelector('#photoStatus'), output = document.querySelector('#photoResult');
    const download = document.querySelector('#photoDownload');
    let objectUrl;
    function chooseMode() {
        /* Dec 2026 upload fix — the upload box stays enabled in every
           mode. The old code disabled the file input in "Generate an
           image" mode (the default) and hid its <label>: a disabled
           file input ignores input.click(), so clicking the upload
           strip did nothing on the live site. The input also has no
           <label> ancestor since the box became a <span>, so
           file.closest('label') threw here and killed this whole
           script — the Generate submit handler below never attached.
           Mode only changes what Generate does with the photo; it
           never gates uploading. (A photo is still required in the
           redesign/remove modes, where Generate has nothing to work
           on without one.) */
        file.required = mode.value !== 'generate';
    }
    mode.onchange = chooseMode;
    chooseMode();
    form.onsubmit = async event => {
        event.preventDefault();
        const data = new FormData(form), submit = form.querySelector('button[type="submit"]') || form.querySelector('button');
        status.textContent = 'Processing image…'; submit.disabled = true;
        output.hidden = download.hidden = true;
        try {
            const response = await fetch(form.action, {method:'POST', headers:{'X-Studio-Request':'image'}, body:data});
            if (!response.ok) throw Error((await response.json()).error);
            if (objectUrl) URL.revokeObjectURL(objectUrl);
            objectUrl = URL.createObjectURL(await response.blob());
            output.src = download.href = objectUrl;
            await output.decode();
            output.hidden = download.hidden = false;
            status.textContent = 'Your image is ready.';
        } catch (error) { status.textContent = error.message || 'Image processing failed.'; }
        finally { submit.disabled = false; }
    };
})();
