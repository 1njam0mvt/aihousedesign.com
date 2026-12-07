/* Film timing follows the six equal-length chapters in the encoded turntable. */
(() => {
    const film = document.getElementById('constructionFilm');
    if (!film) return;
    const chapters = document.querySelectorAll('#buildModel .film-stages li');
    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    const animation = film.parentElement.querySelector('.film-loop');
    const loopPause = film.parentElement.querySelector('.loop-pause');
    let animationStart = 0;
    let chapterTimer;
    let lastChapter = -1;
    let requestedPause = false;
    let startupTimer;
    let lastControlInteraction = -Infinity;
    film.addEventListener('pointerdown', () => { lastControlInteraction = performance.now(); });
    film.addEventListener('keydown', () => { lastControlInteraction = performance.now(); });

    function useImageLoop() {
        if (requestedPause || dismissed || motion.matches || !animation.hidden) return;
        clearTimeout(startupTimer);
        film.pause();
        animation.src = animation.dataset.src;
        animation.hidden = false;
        loopPause.hidden = false;
        animationStart = performance.now();
        chapterTimer = setInterval(showChapter, 250);
        updatePlayer();
    }

    function stopImageLoop() {
        animation.hidden = true;
        animation.removeAttribute('src');
        loopPause.hidden = true;
        clearInterval(chapterTimer);
    }

    function startFilm() {
        if (motion.matches || requestedPause || dismissed || !animation.hidden) return;
        const startTime = film.currentTime;
        clearTimeout(startupTimer);
        startupTimer = setTimeout(() => {
            if (!document.hidden && (film.paused || film.currentTime === startTime)) useImageLoop();
        }, 1800);
        film.play().catch(useImageLoop);
    }

    function applyMotionPreference() {
        film.autoplay = !motion.matches;
        if (motion.matches) {
            stopImageLoop();
            film.pause();
        } else startFilm();
    }

    function showChapter() {
        const fraction = animation.hidden ? film.currentTime / film.duration :
            ((performance.now() - animationStart) % 18000) / 18000;
        const current = Math.min(chapters.length - 1, Math.floor(fraction * chapters.length)) || 0;
        if (lastChapter === current) return;
        lastChapter = current;
        chapters.forEach((item, index) => {
            if (index === current) item.setAttribute('aria-current', 'step');
            else item.removeAttribute('aria-current');
        });
    }
    const slot = document.getElementById('constructionFilmSlot');
    const player = film.parentElement;
    const dismiss = player.querySelector('.dismiss-mini');
    let seen = false;
    let dismissed = false;
    let visible = false;

    function updatePlayer() {
        const mini = seen && !visible && !dismissed && (!film.paused || !animation.hidden) &&
            !document.fullscreenElement && !document.pictureInPictureElement;
        if (mini !== player.classList.contains('is-mini')) {
            player.classList.toggle('is-mini', mini);
            if (!motion.matches) player.animate([
                {transform: mini ? 'translateY(12px) scale(.94)' : 'scale(.985)', opacity: .85},
                {transform: 'none', opacity: 1}
            ], {duration: 190, easing: 'ease-out'});
        }
        dismiss.hidden = !mini;
    }

    // Observe the space reserved for the film so docking never shifts the page.
    new IntersectionObserver(([entry]) => {
        // Separate thresholds prevent flicker when the slot grazes the viewport edge.
        if (entry.intersectionRatio >= 0.25) visible = true;
        else if (entry.intersectionRatio <= 0.04) visible = false;
        if (entry.intersectionRatio >= 0.25) {
            seen = true;
            startFilm();
        }
        updatePlayer();
    }, {threshold: [0, 0.04, 0.25]}).observe(slot);

    document.getElementById('openBuildModel').addEventListener('click', () => {
        dismissed = false;
        requestedPause = false;
        startFilm();
    });
    dismiss.addEventListener('click', () => {
        dismissed = true;
        stopImageLoop();
        film.pause();
        updatePlayer();
    });
    loopPause.addEventListener('click', () => {
        requestedPause = true;
        const elapsed = (performance.now() - animationStart) / 1000 % 18;
        stopImageLoop();
        if (film.readyState) film.currentTime = elapsed;
        updatePlayer();
    });
    film.addEventListener('pause', () => {
        if (!animation.hidden || motion.matches || dismissed || document.hidden) return;
        if (performance.now() - lastControlInteraction < 1200) requestedPause = true;
        else if (visible) useImageLoop();
    });
    film.addEventListener('play', () => {
        requestedPause = false;
        updatePlayer();
    });
    document.addEventListener('visibilitychange', () => {
        if (!document.hidden && film.paused) startFilm();
    });
    film.addEventListener('error', useImageLoop);
    film.addEventListener('enterpictureinpicture', updatePlayer);
    film.addEventListener('leavepictureinpicture', updatePlayer);
    document.addEventListener('fullscreenchange', updatePlayer);
    film.addEventListener('timeupdate', showChapter);
    showChapter();
    applyMotionPreference();
    motion.addEventListener('change', applyMotionPreference);
})();
