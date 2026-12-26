(() => {
    const form = document.querySelector('#photoForm');
    const mode = form.elements.mode, file = form.elements.image;
    const status = document.querySelector('#photoStatus'), output = document.querySelector('#photoResult');
    /* Dec 2026: #photoStatus no longer exists on tool pages (the status
       line below Generate was removed), but it still exists in the
       studio photo workflow (_photo_workflow.html). Guard the writes
       so this script never throws on a missing element.
       Dec 2026, G9: a failed Generate (e.g. the 503 when no server key
       is configured) failed silently on tool pages — the only status
       line the visitor sees is [data-upload-status] under the upload
       strip, so write the result there too, unhiding it. */
    const uploadStatus = document.querySelector('[data-upload-status]');
    const setStatus = t => {
        if (status) status.textContent = t;
        if (uploadStatus) { uploadStatus.hidden = false; uploadStatus.textContent = t; }
    };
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
        setStatus('Processing image…'); submit.disabled = true;
        output.hidden = download.hidden = true;
        try {
            const response = await fetch(form.action, {method:'POST', headers:{'X-Studio-Request':'image'}, body:data});
            if (!response.ok) throw Error((await response.json()).error);
            if (objectUrl) URL.revokeObjectURL(objectUrl);
            objectUrl = URL.createObjectURL(await response.blob());
            output.src = download.href = objectUrl;
            await output.decode();
            output.hidden = download.hidden = false;
            setStatus('Your image is ready.');
        } catch (error) { setStatus(error.message || 'Image processing failed.'); }
        finally { submit.disabled = false; }
    };
})();
