/* Filters and image viewer run in memory only. Navigation still works without JS. */
(() => {
  const one = (q) => document.querySelector(q);
  const all = (q) => Array.from(document.querySelectorAll(q));
  const menu = one('.hamb');
  const setMenu = (open) => {
    menu.setAttribute('aria-expanded', String(open));
    one('#primary').classList.toggle('open', open);
  };
  document.documentElement.classList.add('js');
  menu.addEventListener('click', () => setMenu(menu.getAttribute('aria-expanded') === 'false'));
  document.addEventListener('click', (e) => { if (!menu.contains(e.target)) setMenu(false); });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
      setMenu(false);
      menu.focus();
    }
  });
  const form = one('.find');
  if (form) {
    const input = one('.find input');
    const cards = all('.app');
    const filters = all('.filters button');
    const fold = (s) => s.toLowerCase().replace(/ß/g,'ss').normalize('NFD')
      .replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]/g,'');
    const fields = cards.map(el => fold(el.textContent + ' ' + el.dataset.words));
    let group = 0;
    const run = () => {
      const term = fold(input.value);
      let count = 0;
      cards.forEach((card, i) => {
        const match = (!group || filters[group].textContent === card.dataset.type)
          && (!term || fields[i].includes(term));
        card.hidden = !match;
        count += Number(match);
      });
      filters.forEach((btn, i) => btn.setAttribute('aria-pressed',String(group === i)));
      one('.empty').hidden = count !== 0;
      one('.results').textContent = term || group ? count + ' Treffer' : '';
    };
    form.hidden = false;
    one('.filters').hidden = false;
    input.addEventListener('input', () => {group=0;run();});
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      input.blur();
      run();
      const section = one('#apps');
      section.tabIndex = -1;
      section.focus({preventScroll:true});
      section.scrollIntoView();
    });
    filters.forEach((b, i) => b.addEventListener('click', () => {
      group = i;
      if (!i) input.value = '';
      run();
    }));
    one('.empty button').addEventListener('click', () => {
      input.value = '';
      group=0;
      run();
      filters[0].focus();
    });
    window.addEventListener('pageshow',run);
    run();
  }
  const viewer = one('#viewer');
  if (typeof viewer.showModal === 'function') {
    all('.shot').forEach((a) => a.addEventListener('click',(e) => {
      if(e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      const img = viewer.querySelector('img');
      img.src = a.href;
      img.alt = viewer.querySelector('p').textContent = a.dataset.caption;
      viewer.showModal();
    }));
    viewer.addEventListener('click', (e) => {if (e.target === viewer) viewer.close();});
  }
})();
