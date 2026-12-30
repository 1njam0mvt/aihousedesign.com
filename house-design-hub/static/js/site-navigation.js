(() => {
    const nav = document.getElementById('nav');
    const menus = [...nav.querySelectorAll('.site-menu')];
    const picker = nav.querySelector('.feature-picker');
    const categoryButtons = [...picker.querySelectorAll('button')];
    const groups = categoryButtons.map(button => document.getElementById(button.getAttribute('aria-controls')));

    function selectCategory(selected) {
        categoryButtons.forEach((button, index) => {
            const active = button === selected;
            button.setAttribute('aria-pressed', String(active));
            groups[index].hidden = !active;
        });
    }

    categoryButtons.forEach(button => button.addEventListener('click', () => selectCategory(button)));
    selectCategory(categoryButtons[0]);
    picker.hidden = false;

    function closeMenus(except) {
        menus.forEach(menu => {
            if (menu !== except) menu.open = false;
        });
    }

    // Give the mouse time to cross the gap between the header and its panel.
    let hoverClose;
    const desktopHover = matchMedia('(min-width: 1321px) and (any-hover: hover)');
    menus.forEach(menu => {
        menu.addEventListener('toggle', () => {
            if (menu.open) closeMenus(menu);
        });
        menu.addEventListener('pointerenter', event => {
            if (event.pointerType !== 'mouse' || !desktopHover.matches) return;
            clearTimeout(hoverClose);
            closeMenus(menu);
            menu.open = true;
        });
        menu.addEventListener('pointerleave', event => {
            if (event.pointerType !== 'mouse' || !desktopHover.matches) return;
            clearTimeout(hoverClose);
            hoverClose = setTimeout(() => {
                if (!menu.matches(':hover') && !menu.querySelector('.site-menu-panel').contains(document.activeElement)) {
                    menu.open = false;
                }
            }, 240);
        });
    });
    document.addEventListener('click', event => {
        if (!nav.contains(event.target) || event.target.closest('a[href]')) {
            closeMenus();
            if (nav.classList.contains('open') && nav.contains(event.target)) document.getElementById('menuBtn').click();
        }
        // Tap anywhere outside the open mobile menu closes it, so the
        // three-dot button does not have to be tapped again to dismiss it.
        if (nav.classList.contains('open') && !nav.contains(event.target) && !document.getElementById('menuBtn').contains(event.target)) {
            document.getElementById('menuBtn').click();
        }
    });
    document.addEventListener('keydown', event => {
        if (event.key !== 'Escape') return;
        const open = menus.find(menu => menu.open);
        if (open) {
            open.open = false;
            open.querySelector('summary').focus();
        } else if (nav.classList.contains('open') && nav.contains(event.target)) {
            const toggle = document.getElementById('menuBtn');
            toggle.click();
            toggle.focus();
        }
    });
})();
