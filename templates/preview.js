const trialCards = document.querySelectorAll('article:has(img[data-logo])');
if (trialCards.length && 'IntersectionObserver' in window) {
  const observer = new IntersectionObserver(entries => {
    for (const {target: card, isIntersecting} of entries) {
      if (!isIntersecting) continue;
      observer.unobserve(card);
      const [image, detail] = card.querySelectorAll('img[data-logo]');
      const fallback = () => {
        image.remove();
        detail.remove();
      };
      const timeout = setTimeout(fallback, 10000);
      image.onload = () => {
        clearTimeout(timeout);
        image.hidden = false;
        detail.src = image.src;
        detail.hidden = false;
      };
      image.onerror = () => {
        clearTimeout(timeout);
        fallback();
      };
      image.src = image.dataset.logo;
    }
  });
  for (const card of trialCards) observer.observe(card);
}

for (const button of document.querySelectorAll('[data-open]')) {
  const dialog = document.getElementById(button.dataset.open);
  button.onclick = () => dialog.showModal();
  dialog.querySelector('.close').onclick = () => dialog.close();
}

function setupBrowse() {
  const query = document.querySelector('#query');
  const order = document.querySelector('#order');
  const grid = document.querySelector('#results');
  const cards = [...grid.children];
  const buttons = [...document.querySelectorAll('[data-type]')];
  for (const button of buttons) {
    button.hidden = !!button.dataset.type && !cards.some(card => card.dataset.category === button.dataset.type);
  }
  const reset = document.querySelector('#reset');
  const count = document.querySelector('#count');
  const empty = document.querySelector('#empty');
  const params = new URLSearchParams(location.search);
  let type = params.get('type') || '';
  if (!buttons.some(button => !button.hidden && button.dataset.type === type)) type = '';
  query.value = (params.get('q') || '').slice(0, 100);
  order.value = params.get('sort') || 'default';
  if (!order.value) order.value = 'default';

  function refresh() {
    const terms = query.value.trim().toLowerCase().split(/\s+/);
    const matches = cards.filter(card => {
      const text = card.dataset.search.toLowerCase();
      card.hidden = (type && card.dataset.category !== type) || !terms.every(term => text.includes(term));
      return !card.hidden;
    });
    if (order.value === 'name') {
      matches.sort((a, b) => a.dataset.name.localeCompare(b.dataset.name, 'en'));
    } else if (order.value === 'date') {
      matches.sort((a, b) => b.dataset.date.localeCompare(a.dataset.date));
    }
    grid.append(...matches);
    count.textContent = matches.length + (matches.length === 1 ? ' result' : ' results');
    empty.hidden = matches.length !== 0;
    reset.hidden = !type && !query.value;
    for (const button of buttons) button.setAttribute('aria-pressed', button.dataset.type === type);
    const state = new URLSearchParams();
    if (type) state.set('type', type);
    if (query.value) state.set('q', query.value);
    if (order.value !== 'default') state.set('sort', order.value);
    history.replaceState(null, '', location.pathname + (state.size ? '?' + state : ''));
  }

  for (const button of buttons) {
    button.onclick = () => { type = button.dataset.type; refresh(); };
  }
  query.oninput = refresh;
  order.onchange = refresh;
  reset.onclick = () => {
    query.value = '';
    type = '';
    refresh();
    query.focus();
  };
  document.addEventListener('keydown', event => {
    if (event.key === '/' && event.target !== query && !document.querySelector('dialog[open]')) {
      event.preventDefault();
      query.focus();
    }
  });
  refresh();
}

if (document.querySelector('#results')) setupBrowse();
