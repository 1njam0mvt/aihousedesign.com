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
    film.addEventListener('timeupdate', showChapter);
    showChapter();
    applyMotionPreference();
    motion.addEventListener('change', applyMotionPreference);
})();
