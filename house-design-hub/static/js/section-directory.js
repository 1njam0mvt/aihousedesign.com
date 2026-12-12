'use strict';

for (const directory of document.querySelectorAll('[data-section-directory]')) {
    const filter = directory.querySelector('[data-section-filter]');
    const empty = directory.querySelector('[data-section-empty]');
    const items = [...directory.querySelectorAll('li')];
    filter.closest('label').hidden = false;
    filter.addEventListener('input', () => {
        const words = filter.value.toLowerCase().trim().split(/\s+/);
        items.forEach(item => {
            const text = item.textContent.toLowerCase();
            item.hidden = !words.every(word => text.includes(word));
        });
        empty.hidden = items.some(item => !item.hidden);
    });
}

for (const comparison of document.querySelectorAll('[data-design-comparison]')) {
    const slider = comparison.querySelector('input');
    function reveal() {
        comparison.style.setProperty('--reveal', slider.value + '%');
    }
    slider.closest('label').hidden = false;
    slider.addEventListener('input', reveal);
    reveal();
}
