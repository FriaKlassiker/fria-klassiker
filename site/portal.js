/* Progressive enhancements: catalogue search and comfortable reading. */
(() => {
  'use strict';
  const catalog = document.querySelector('#bok-katalog');
  if (catalog) {
    const cards = [...catalog.querySelectorAll('.book-card')];
    const input = document.querySelector('#search-books');
    const buttons = [...document.querySelectorAll('.filter')];
    const counter = document.querySelector('#catalog-count');
    let current = 'alla';
    function update() {
      const q = (input?.value || '').trim().toLocaleLowerCase('sv-SE');
      let visible = 0;
      for (const card of cards) {
        const cats = (card.dataset.category || '').split(' ');
        const matchesGroup = current === 'alla' || cats.includes(current);
        const matchesText = (card.dataset.search || '').includes(q);
        card.hidden = !(matchesGroup && matchesText);
        if (!card.hidden) visible++;
      }
      if (counter) counter.textContent = `${visible} av ${cards.length} utgåvor`;
    }
    buttons.forEach(button => button.addEventListener('click', () => {
      current = button.dataset.filter || 'alla';
      buttons.forEach(b => b.setAttribute('aria-pressed', String(b === button)));
      update();
    }));
    input?.addEventListener('input', update);
    update();
  }
  const main = document.querySelector('.reader-main');
  if (main) {
    let scale = 1.09;
    document.querySelector('[data-reader-action="smaller"]')?.addEventListener('click', () => {
      scale = Math.max(.88, scale - .09); main.style.setProperty('--reader-font-size', `${scale.toFixed(2)}rem`);
    });
    document.querySelector('[data-reader-action="larger"]')?.addEventListener('click', () => {
      scale = Math.min(1.6, scale + .09); main.style.setProperty('--reader-font-size', `${scale.toFixed(2)}rem`);
    });
    const nightButton = document.querySelector('[data-reader-action="night"]');
    nightButton?.addEventListener('click', () => {
      const enabled = document.body.classList.toggle('reading-night');
      nightButton.setAttribute('aria-pressed', String(enabled));
      nightButton.textContent = enabled ? 'Ljust läsläge' : 'Mörkt läsläge';
    });
  }
  /* Interactive text-layer tabs (L1–L4, parallel, terminology, arguments). */
  const tabBar = document.querySelector('.layer-tabs');
  if (tabBar) {
    const tabs = [...tabBar.querySelectorAll('.layer-tab')];
    const panels = [...document.querySelectorAll('.layer-panel')];
    tabs.forEach(tab => tab.addEventListener('click', () => {
      const target = tab.dataset.tab;
      tabs.forEach(t => t.setAttribute('aria-selected', String(t === tab)));
      panels.forEach(p => { p.hidden = p.dataset.panel !== target; });
    }));
  }
  /* Live filters for terminology tables and argument cards. */
  document.querySelectorAll('.table-filter').forEach(input => {
    const wrap = document.querySelector(input.dataset.target);
    if (!wrap) return;
    const rows = [...wrap.querySelectorAll('tbody tr')];
    input.addEventListener('input', () => {
      const q = input.value.trim().toLocaleLowerCase('sv-SE');
      rows.forEach(r => { r.hidden = q !== '' && !(r.dataset.search || '').includes(q); });
    });
  });
  document.querySelectorAll('.card-filter').forEach(input => {
    const wrap = document.querySelector(input.dataset.target);
    if (!wrap) return;
    const cards = [...wrap.querySelectorAll('.arg-card')];
    input.addEventListener('input', () => {
      const q = input.value.trim().toLocaleLowerCase('sv-SE');
      cards.forEach(c => { c.hidden = q !== '' && !(c.dataset.search || '').includes(q); });
    });
  });
})();
