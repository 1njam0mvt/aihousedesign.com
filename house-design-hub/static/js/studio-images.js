(() => {
    const form = document.querySelector('#photoForm');
    const mode = form.elements.mode, file = form.elements.image;
    const status = document.querySelector('#photoStatus'), output = document.querySelector('#photoResult');
    const download = document.querySelector('#photoDownload');
    let objectUrl;
    function chooseMode() {
        file.disabled = mode.value === 'generate';
        file.required = !file.disabled;
        file.closest('label').hidden = file.disabled;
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
