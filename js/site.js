const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const nav = document.querySelector('.nav');

// Nav: solid blue + fade once the page scrolls
const sentinel = document.createElement('div');
sentinel.style.cssText = 'position:absolute;top:0;height:24px;width:1px';
document.body.prepend(sentinel);
new IntersectionObserver(([e]) => nav.classList.toggle('scrolled', !e.isIntersecting)).observe(sentinel);

// Scramble: letters shuffle and resolve left to right (Harmonic)
const GLYPHS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789*+-/_<>';
const scramble = (el) => {
  if (reduce || el.dataset.busy) return;
  const text = el.dataset.text || (el.dataset.text = el.textContent);
  el.dataset.busy = 1;
  el.style.minWidth = el.offsetWidth + 'px';
  let f = 0;
  const frames = 10 + text.length;
  const step = () => {
    const done = Math.floor((f / frames) * text.length * 1.15);
    el.textContent = [...text].map((ch, i) => (ch === ' ' || ch === '-' || i < done ? ch : GLYPHS[(Math.random() * GLYPHS.length) | 0])).join('');
    if (++f <= frames) return setTimeout(step, 32);
    el.textContent = text;
    el.style.minWidth = '';
    delete el.dataset.busy;
  };
  step();
};
$$('.n-cell').forEach((c) => {
  const s = c.querySelector('[data-scramble]');
  if (!s) return;
  c.addEventListener('mouseenter', () => scramble(s));
  c.addEventListener('focus', () => scramble(s));
});

// Dropdown: click toggles, hover opens, Esc / outside click closes
$$('[data-dd]').forEach((dd) => {
  const btn = dd.querySelector('.n-cell');
  const menu = dd.querySelector('.n-menu');
  let t, byHover = false;
  const set = (open) => { clearTimeout(t); menu.hidden = !open; btn.setAttribute('aria-expanded', open); if (!open) byHover = false; };
  // a click right after hover-open keeps it open instead of toggling it shut
  btn.addEventListener('click', () => { set(byHover || menu.hidden); byHover = false; scramble(btn.querySelector('[data-scramble]')); });
  if (matchMedia('(hover: hover)').matches) {
    dd.addEventListener('mouseenter', () => { if (menu.hidden) byHover = true; set(true); });
    dd.addEventListener('mouseleave', () => { t = setTimeout(() => set(false), 180); });
  }
  document.addEventListener('click', (e) => { if (!dd.contains(e.target)) set(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !menu.hidden) { set(false); btn.focus(); } });
});

// Phone menu (<details>): close on scrim, link or Esc
const phone = document.querySelector('.n-phone');
phone.querySelector('.n-scrim').addEventListener('click', () => (phone.open = false));
$$('.n-panel a', phone).forEach((a) => a.addEventListener('click', () => (phone.open = false)));
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') phone.open = false; });

// Reveal on scroll
const rvIO = new IntersectionObserver((es) => es.forEach((e) => {
  if (e.isIntersecting) { e.target.classList.add('in'); rvIO.unobserve(e.target); }
}), { threshold: 0.15 });
$$('.rv').forEach((el) => rvIO.observe(el));

const opps = JSON.parse(nav.dataset.opps);

// HUD clock
const clocks = $$('[data-clock]');
const tick = () => clocks.forEach((c) => (c.textContent = new Date().toLocaleTimeString('nl-NL')));
tick();
if (clocks.length) setInterval(tick, 1000);

// Hero field: dots = companies, a scanline sweeps, signals flash, the lock jumps between targets
$$('[data-field]').forEach((cv) => {
  const hero = cv.parentElement;
  const lock = hero.querySelector('[data-lock]');
  const ctx = cv.getContext('2d');
  const blue = getComputedStyle(document.documentElement).getPropertyValue('--blue-p').trim();
  let W, H, dots = [], pings = [], visible = true, t0 = performance.now();
  const aim = { x: -1, y: -1, tx: -1, ty: -1 };
  const size = () => {
    const dpr = Math.min(devicePixelRatio || 1, 2);
    W = hero.clientWidth; H = hero.clientHeight;
    cv.width = W * dpr; cv.height = H * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const gap = W < 600 ? 22 : 28;
    dots = [];
    for (let y = gap; y < H; y += gap) for (let x = gap / 2; x < W; x += gap) {
      // ponytail: deterministic jitter so the field doesn't shimmer on resize
      const j = Math.sin(x * 12.9898 + y * 78.233) * 43758.5453;
      const r = j - Math.floor(j);
      if (r < 0.62) dots.push({ x: x + (r - 0.3) * 8, y: y + (r - 0.5) * 6, r });
    }
  };
    // computed colour of color-mix() is 'color(srgb 0.3 ...)', so resolve it by painting one pixel
  const px = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  px.fillStyle = blue; px.fillRect(0, 0, 1, 1);
  const rgb = [...px.getImageData(0, 0, 1, 1).data].slice(0, 3).join(',');
  const draw = (now) => {
    if (!visible) return requestAnimationFrame(draw);
    const t = (now - t0) / 1000;
    const scan = ((t % 7) / 7) * (W + 200) - 100;
    ctx.clearRect(0, 0, W, H);
    const band = ctx.createLinearGradient(scan - 140, 0, scan, 0);
    band.addColorStop(0, `rgba(${rgb},0)`); band.addColorStop(1, `rgba(${rgb},.10)`);
    ctx.fillStyle = band; ctx.fillRect(scan - 140, 0, 140, H);
    ctx.fillStyle = `rgba(${rgb},.55)`; ctx.fillRect(scan, 0, 1, H);
    for (const d of dots) {
      const near = Math.max(0, 1 - Math.abs(d.x - scan) / 60);
      ctx.fillStyle = near > 0 ? `rgba(${rgb},${0.2 + near * 0.8})` : `rgba(255,255,255,${0.16 + d.r * 0.16})`;
      ctx.fillRect(d.x - 1, d.y - 1, 2, 2);
      if (near > 0.97 && d.r > 0.6 && Math.random() < 0.08) pings.push({ x: d.x, y: d.y, a: 1 });
    }
    pings = pings.filter((p) => (p.a -= 0.012) > 0);
    for (const p of pings) {
      const s = 4 + (1 - p.a) * 26;
      ctx.strokeStyle = `rgba(${rgb},${p.a})`; ctx.strokeRect(p.x - s / 2, p.y - s / 2, s, s);
      ctx.fillStyle = `rgba(${rgb},${p.a})`; ctx.fillRect(p.x - 2, p.y - 2, 4, 4);
    }
    if (aim.tx >= 0) {
      // HUD crosshair follows the lock
      aim.x = aim.x < 0 || reduce ? aim.tx : aim.x + (aim.tx - aim.x) * 0.06;
      aim.y = aim.y < 0 || reduce ? aim.ty : aim.y + (aim.ty - aim.y) * 0.06;
      ctx.fillStyle = `rgba(${rgb},.22)`;
      ctx.fillRect(0, aim.y, W, 1); ctx.fillRect(aim.x, 0, 1, H);
      ctx.font = '500 10px JBMono, monospace'; ctx.fillStyle = `rgba(${rgb},.8)`;
      ctx.fillText(`X ${String(Math.round(aim.x)).padStart(4, '0')}`, aim.x + 8, H - 14);
      ctx.fillText(`Y ${String(Math.round(aim.y)).padStart(4, '0')}`, 12, aim.y - 8);
    }
    if (!reduce) requestAnimationFrame(draw);
  };
  size();
  addEventListener('resize', size);
  new IntersectionObserver(([e]) => (visible = e.isIntersecting)).observe(hero);
  requestAnimationFrame(draw);

  if (!lock) return;
  const keys = (o) => ({ n: o.n, s: o.s, d: o.d, v: o.v });
  let k = 0;
  const jump = () => {
    const mobile = W < 860;
    // targets stay clear of the headline (bottom left) on desktop
    // callout must stay above the headline: top band only
    const x = mobile ? W * (0.12 + Math.random() * 0.3) : W * (0.55 + Math.random() * 0.3);
    let y = mobile ? H * (0.1 + Math.random() * 0.06) : H * (0.08 + Math.random() * 0.09);
    // keep the callout clear of the headline; on short screens show only the reticle
    const top = nav.getBoundingClientRect().bottom - hero.getBoundingClientRect().top + 40;
    const room = hero.querySelector('h1').getBoundingClientRect().top - hero.getBoundingClientRect().top - 20;
    const ch = lock.querySelector('.callout').offsetHeight;
    y = Math.max(top, Math.min(y, room - ch));
    lock.classList.toggle('bare', room - top < ch);
    aim.tx = x; aim.ty = y;
    lock.classList.remove('locked');
    lock.classList.toggle('flip', x > W * 0.7 || (mobile && x > W * 0.45));
    lock.style.setProperty('--s', '130px');
    lock.style.setProperty('--x', x + 'px');
    lock.style.setProperty('--y', y + 'px');
    const o = keys(opps[k++ % opps.length]);
    setTimeout(() => {
      Object.entries(o).forEach(([key, val]) => { const el = lock.querySelector(`[data-k="${key}"]`); if (el) el.textContent = val; });
      lock.querySelector('[data-k="id"]').textContent = String(1000 + Math.floor(Math.random() * 8999));
      lock.style.setProperty('--s', '46px');
      lock.classList.add('locked');
      pings.push({ x, y, a: 1 });
    }, reduce ? 0 : 1100);
  };
  lock.classList.add('on');
  jump();
  if (!reduce) setInterval(() => !document.hidden && visible && jump(), 5200);
});

// Statement: words light up while it scrolls through the viewport
$$('[data-words]').forEach((el) => {
  const walk = (node) => [...node.childNodes].forEach((n) => {
    if (n.nodeType !== 3) return walk(n);
    const f = document.createDocumentFragment();
    n.textContent.split(/(\s+)/).forEach((w) => {
      if (!w.trim()) return f.append(w);
      const s = document.createElement('span');
      s.className = 'w'; s.textContent = w; f.append(s);
    });
    n.replaceWith(f);
  });
  walk(el);
  const words = $$('.w', el);
  const paint = () => {
    const r = el.getBoundingClientRect();
    const p = reduce ? 1 : Math.min(1, Math.max(0, (innerHeight * 0.8 - r.top) / (r.height + innerHeight * 0.25)));
    words.forEach((w, i) => w.classList.toggle('on', i < p * words.length));
  };
  addEventListener('scroll', () => requestAnimationFrame(paint), { passive: true });
  paint();
});

// Sticky product window follows the step in the middle of the screen
$$('[data-scrolly]').forEach((box) => {
  const steps = $$('.sc-step', box);
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    box.dataset.step = e.target.dataset.s;
    steps.forEach((s) => s.classList.toggle('on', s === e.target));
  }), { rootMargin: '-45% 0px -45% 0px' });
  steps.forEach((s) => io.observe(s));
  steps[0].classList.add('on');
});

// Voorbeelden explorer: tabs (click, arrow keys)
$$('[data-explorer]').forEach((ex) => {
  const tabs = $$('[role=tab]', ex);
  const show = (tab, focus) => {
    tabs.forEach((t) => {
      const on = t === tab;
      t.setAttribute('aria-selected', on);
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
    });
    if (focus) tab.focus();
    tab.scrollIntoView({ block: 'nearest', inline: 'nearest' });
  };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => show(t));
    t.addEventListener('keydown', (e) => {
      const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
      if (d) { e.preventDefault(); show(tabs[(i + d + tabs.length) % tabs.length], true); }
    });
  });
});

// Pipeline check: gauge
$$('[data-check]').forEach((box) => {
  const inputs = $$('input', box);
  const LABEL = ['Vink aan wat je herkent.', 'Lekker warm. Signalen maken het nog scherper.', 'Lekker warm. Signalen maken het nog scherper.', 'Lauw. Hier liggen kansen.', 'Koud. Je mist de momenten die ertoe doen.', 'IJskoud. Tijd voor signalen.'];
  const arc = box.querySelector('.arc.val');
  inputs.forEach((i) => i.addEventListener('change', () => {
    const n = inputs.filter((x) => x.checked).length;
    arc.style.setProperty('--v', n * 20);
    box.querySelector('[data-g]').textContent = n;
    box.querySelector('[data-t]').textContent = LABEL[n];
  }));
});
