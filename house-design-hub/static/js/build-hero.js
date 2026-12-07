/* The hero controls follow the six equal chapters of the construction film. */
(() => {
    const root = document.getElementById('buildHero');
    const film = document.getElementById('heroConstructionFilm');
    if (!film || !root) return;
    const toggle = root.querySelector('#buildToggle');
    const steps = Array.from(root.querySelectorAll('.hero-v4-thumbs button'));
    const buttons = root.querySelectorAll('[data-build-step]');
    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    let previous = -1;

    function showStage() {
        const step = film.duration ? Math.min(steps.length - 1,
            Math.floor(film.currentTime / film.duration * steps.length)) : 0;
        if (step === previous) return;
        previous = step;
        root.dataset.step = String(step);
        root.querySelector('#buildStageText').textContent =
            String(step + 1).padStart(2, '0') + ' / ' + steps[step].textContent.trim();
        root.querySelector('#buildProgress').style.width = (step + 1) / steps.length * 100 + '%';
        buttons.forEach(button => {
            const active = Number(button.dataset.buildStep) === step;
            button.classList.toggle('active', active);
            button.setAttribute('aria-pressed', String(active));
        });
    }

    function showPlayback() {
        toggle.textContent = film.paused ? 'Play construction' : 'Pause construction';
        toggle.setAttribute('aria-label', toggle.textContent);
        toggle.dataset.state = film.paused ? 'play' : 'pause';
    }
    function play() {
        film.play().catch(showPlayback);
    }
    function applyPreference() {
        film.autoplay = !motion.matches;
        if (motion.matches) film.pause();
        else play();
    }
    buttons.forEach(button => button.addEventListener('click', () => {
        film.pause();
        const seek = () => { film.currentTime = Number(button.dataset.buildStep) * film.duration / steps.length; };
        if (film.readyState) seek();
        else film.addEventListener('loadedmetadata', seek, {once: true});
    }));
    toggle.addEventListener('click', () => film.paused ? play() : film.pause());
    film.addEventListener('timeupdate', showStage);
    film.addEventListener('play', showPlayback);
    film.addEventListener('pause', showPlayback);
    motion.addEventListener('change', applyPreference);
    showStage();
    showPlayback();
    applyPreference();
})();
