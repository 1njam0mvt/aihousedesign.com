/* Film timing follows the six equal-length chapters in the encoded turntable. */
(() => {
    const film = document.getElementById('constructionFilm');
    if (!film) return;
    const chapters = document.querySelectorAll('#buildModel .film-stages li');
    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    function applyMotionPreference() {
        film.autoplay = !motion.matches;
        if (motion.matches) film.pause();
        else film.play().catch(() => {}); // Browser autoplay restrictions can require native controls.
    }
    function showChapter() {
        const current = Math.min(chapters.length - 1, Math.floor(film.currentTime / film.duration * chapters.length)) || 0;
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
        const mini = seen && !visible && !dismissed && !film.paused &&
            !document.fullscreenElement && !document.pictureInPictureElement;
        player.classList.toggle('is-mini', mini);
        dismiss.hidden = !mini;
    }

    // Observe the space reserved for the film so docking never shifts the page.
    new IntersectionObserver(([entry]) => {
        visible = entry.isIntersecting;
        if (entry.intersectionRatio >= 0.25) {
            seen = true;
            dismissed = false;
        }
        updatePlayer();
    }, {threshold: [0, 0.25]}).observe(slot);

    document.getElementById('openBuildModel').addEventListener('click', () => {
        dismissed = false;
        if (!motion.matches) film.play().catch(() => {});
    });
    dismiss.addEventListener('click', () => {
        dismissed = true;
        film.pause();
        updatePlayer();
    });
    film.addEventListener('play', updatePlayer);
    film.addEventListener('enterpictureinpicture', updatePlayer);
    film.addEventListener('leavepictureinpicture', updatePlayer);
    document.addEventListener('fullscreenchange', updatePlayer);
    film.addEventListener('timeupdate', showChapter);
    showChapter();
    applyMotionPreference();
    motion.addEventListener('change', applyMotionPreference);
})();
