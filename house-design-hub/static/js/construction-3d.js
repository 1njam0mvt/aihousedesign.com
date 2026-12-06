/* Film timing follows the six equal-length chapters in the encoded turntable. */
(() => {
    const film = document.getElementById('constructionFilm');
    if (!film) return;
    const chapters = document.querySelectorAll('#buildModel .film-stages li');
    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    let inView = false, userPaused = false;
    function synchronize() {
        if (!inView || document.hidden || motion.matches || userPaused) {
            film.pause();
        } else {
            film.play().catch(() => {}); // Native controls remain available if autoplay is blocked.
        }
    }
    film.addEventListener('pause', () => {
        if (inView && !document.hidden && !motion.matches) userPaused = true;
    });
    film.addEventListener('play', () => { userPaused = false; });
    function showChapter() {
        const current = Math.min(chapters.length - 1, Math.floor(film.currentTime / film.duration * chapters.length)) || 0;
        chapters.forEach((item, index) => {
            if (index === current) item.setAttribute('aria-current', 'step');
            else item.removeAttribute('aria-current');
        });
    }
    film.addEventListener('timeupdate', showChapter);
    showChapter();
    new IntersectionObserver(([entry]) => {
        inView = entry.isIntersecting;
        synchronize();
    }).observe(film);
    motion.addEventListener('change', synchronize);
    document.addEventListener('visibilitychange', synchronize);
})();
