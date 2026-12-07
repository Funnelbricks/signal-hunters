const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $$ = (s, r = document) => [...r.querySelectorAll(s)];

// Mobile menu
const burger = document.querySelector('.burger');
burger.addEventListener('click', () => {
  const open = document.body.classList.toggle('menu-open');
  burger.setAttribute('aria-expanded', open);
  if (open) document.querySelector('.nav').classList.remove('hide');
});
$$('.links a').forEach((a) => a.addEventListener('click', () => { document.body.classList.remove('menu-open'); burger.setAttribute('aria-expanded', false); }));

// Nav turns light-on-dark while a [data-dark] block sits under it
const nav = document.querySelector('.nav');
const under = new Set();
const navIO = new IntersectionObserver((es) => {
  es.forEach((e) => (e.isIntersecting ? under.add(e.target) : under.delete(e.target)));
  nav.classList.toggle('on-dark', under.size > 0);
}, { rootMargin: '-40px 0px -' + (innerHeight - 42) + 'px 0px' });
$$('[data-dark]').forEach((el) => navIO.observe(el));

// Solid bar once scrolled (sentinel), hide on scroll down, back on any scroll up
const sentinel = document.createElement('div');
sentinel.style.cssText = 'position:absolute;top:0;height:40px;width:1px';
document.body.prepend(sentinel);
new IntersectionObserver(([e]) => nav.classList.toggle('stuck', !e.isIntersecting)).observe(sentinel);
let lastY = scrollY, ticking = false;
addEventListener('scroll', () => {
  if (ticking) return;
  ticking = true;
  requestAnimationFrame(() => {
    const y = scrollY, d = y - lastY;
    if (Math.abs(d) > 6) {
      nav.classList.toggle('hide', d > 0 && y > 140 && !document.body.classList.contains('menu-open'));
      lastY = y;
    }
    ticking = false;
  });
}, { passive: true });

// Reveal on scroll
const rvIO = new IntersectionObserver((es) => es.forEach((e) => {
  if (!e.isIntersecting) return;
  e.target.classList.add('in');
  rvIO.unobserve(e.target);
}), { threshold: 0.15 });
$$('.rv, .kick').forEach((el) => rvIO.observe(el));

// Statement: words light up as it scrolls through the viewport
$$('[data-words]').forEach((el) => {
  const walk = (node) => [...node.childNodes].forEach((n) => {
    if (n.nodeType === 3) {
      const f = document.createDocumentFragment();
      n.textContent.split(/(\s+)/).forEach((w) => {
        if (!w.trim()) return f.append(w);
        const s = document.createElement('span');
        s.className = 'w';
        s.textContent = w;
        f.append(s);
      });
      n.replaceWith(f);
    } else walk(n);
  });
  walk(el);
  const words = $$('.w', el);
  if (reduce) return words.forEach((w) => w.classList.add('on'));
  const paint = () => {
    const r = el.getBoundingClientRect();
    const p = Math.min(1, Math.max(0, (innerHeight * 0.85 - r.top) / (r.height + innerHeight * 0.35)));
    words.forEach((w, i) => w.classList.toggle('on', i < p * words.length));
  };
  addEventListener('scroll', () => requestAnimationFrame(paint), { passive: true });
  paint();
});

// Live feed: a new opportunity drops in at its warmth rank, the coldest row leaves
$$('[data-feed]').forEach((panel) => {
  if (reduce) return;
  const list = panel.querySelector('.frows');
  const pool = JSON.parse(panel.dataset.pool);
  const icon = (name) => (document.querySelector(`.ph-${name}`) || {}).outerHTML || '';
  const tick = () => {
    if (document.hidden) return;
    const rows = $$('li:not(.out)', list);
    const shown = rows.map((r) => r.querySelector('b').textContent);
    const free = pool.filter((p) => !shown.includes(p.n));
    const min = Math.min(...rows.map((r) => +r.style.getPropertyValue('--s')));
    // ponytail: example feed only; a fresh signal always lands above the coldest row so something visibly changes
    const it = { ...free[Math.floor(Math.random() * free.length)], v: min + 1 + Math.floor(Math.random() * (97 - min)) };
    const li = document.createElement('li');
    li.className = 'new';
    li.dataset.n = it.n;
    li.style.setProperty('--s', it.v);
    li.innerHTML = `<span class="sc">${it.v}</span><span class="co"><b>${it.n}</b><small>${icon(it.i)}${it.s}</small></span><span class="heat"><i></i></span>`;
    const after = rows.find((r) => +r.style.getPropertyValue('--s') < it.v);
    list.insertBefore(li, after || null);
    const last = rows[rows.length - 1];
    last.classList.add('out');
    setTimeout(() => last.remove(), 500);
    setTimeout(() => li.classList.remove('new'), 2400);
  };
  setInterval(tick, 3800);
});

// Story: three acts on a timer, tabs with arrow keys
$$('[data-story]').forEach((story) => {
  const tabs = $$('[role=tab]', story);
  const DUR = 6500;
  let act = 1, timer;
  const set = (n, focus) => {
    act = n;
    story.dataset.act = n;
    tabs.forEach((t, i) => {
      const on = i + 1 === n;
      t.classList.toggle('on', on);
      t.setAttribute('aria-selected', on);
      t.tabIndex = on ? 0 : -1;
      const bar = t.querySelector('.bar i');
      bar.style.animation = 'none';
      bar.offsetWidth;
      bar.style.animation = '';
    });
    if (focus) tabs[n - 1].focus();
    clearTimeout(timer);
    if (!reduce) timer = setTimeout(() => set(act % 3 + 1), DUR);
  };
  story.style.setProperty('--dur', DUR + 'ms');
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => set(i + 1));
    t.addEventListener('keydown', (e) => {
      const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
      if (d) { e.preventDefault(); set((act - 1 + d + 3) % 3 + 1, true); }
    });
  });
  if (reduce) return set(3);
  // start the cycle only once the story is on screen
  new IntersectionObserver(([e], io) => { if (e.isIntersecting) { set(1); io.disconnect(); } }, { threshold: 0.3 }).observe(story);
});

// Pipeline check: score ring
$$('[data-check]').forEach((box) => {
  const inputs = $$('input', box);
  const LABEL = ['Vink aan wat je herkent.', 'Lekker warm. Signalen maken het nog scherper.', 'Lekker warm. Signalen maken het nog scherper.', 'Lauw. Hier liggen kansen.', 'Koud. Je mist de momenten die ertoe doen.', 'IJskoud. Tijd voor signalen.'];
  const upd = () => {
    const n = inputs.filter((i) => i.checked).length;
    box.querySelector('.ring').style.setProperty('--p', n * 20);
    box.querySelector('[data-n]').textContent = n;
    box.querySelector('[data-t]').textContent = LABEL[n];
  };
  inputs.forEach((i) => i.addEventListener('change', upd));
});
