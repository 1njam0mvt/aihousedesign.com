'use strict';

for (const directory of document.querySelectorAll('[data-section-directory]')) {
    const filter = directory.querySelector('[data-section-filter]');
    const empty = directory.querySelector('[data-section-empty]');
    const items = [...directory.querySelectorAll('li')];
    filter.closest('label').hidden = false;
    const categories = directory.querySelector('[data-section-categories]');
    const buttons = [...directory.querySelectorAll('[data-section-category]')];
    let category = '';
    function applyFilter() {
        const words = filter.value.toLowerCase().trim().split(/\s+/);
        items.forEach(item => {
            const text = item.textContent.toLowerCase();
            item.hidden = (category && item.dataset.toolCategory !== category) || !words.every(word => text.includes(word));
        });
        empty.hidden = items.some(item => !item.hidden);
    }
    filter.addEventListener('input', applyFilter);
    if (categories) categories.hidden = false;
    buttons.forEach(button => button.addEventListener('click', () => {
        category = button.dataset.sectionCategory;
        buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
        applyFilter();
    }));
}

{/* The before/after comparison figure is a [data-ba-slider] now and is
   driven by tools-v1.js (drag handle / arrow keys). No range input. */}
