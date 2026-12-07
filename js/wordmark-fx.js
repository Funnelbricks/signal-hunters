// Footer wordmark: the logo as a dot grid (data from brand/logo.py -> js/wordmark.js).
// Dots reveal left to right, bend away from the cursor and flip to : + * ▪ █ where the pointer has been; a click sends a ripple.
(() => {
  const host = document.querySelector('[data-wordmark]');
  if (!host || !window.WORDMARK) return;
  // ponytail: grid picked once at load; a phone rotated to landscape keeps the stacked version until reload
  const W = window.WORDMARK[host.clientWidth < 700 ? 'stack' : 'line'];
  host.style.aspectRatio = `${W.cols} / ${W.rows}`;
  const cv = host.querySelector('canvas');
  const ctx = cv.getContext('2d');
  const { cols, rows } = W;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const GLYPHS = [':', '+', '*', '▪', '█'];
  const SHOW = 0.35, REVEAL = 1.6, HEAT_R = 7.5, PUSH_R = 8, PUSH = 3, PUSH_MAX = 4, TRAIL = 0.35, RIPPLE = 1.2;

  // coverage 0..1, slightly thickened so thin strokes keep at least two dots
  const raw = Float32Array.from(W.cov, (ch) => +ch / 9);
  const cov = new Float32Array(raw.length);
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    let m = 0;
    for (let dr = -1; dr <= 1; dr++) for (let dc = -1; dc <= 1; dc++) {
      const rr = r + dr, cc = c + dc;
      if (rr >= 0 && rr < rows && cc >= 0 && cc < cols) m = Math.max(m, raw[rr * cols + cc]);
    }
    cov[r * cols + c] = Math.min(1, raw[r * cols + c] + m * 0.16);
  }
  const live = [];
  for (let i = 0; i < cov.length; i++) if (cov[i] >= SHOW) live.push(i);
  const hash = (a, b) => { let h = (a * 374761393 + b * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177; return ((h ^ (h >>> 16)) >>> 0) / 4294967295; };
  const seed = Float32Array.from(live, (i) => hash(i % cols, (i / cols) | 0));
  const heat = new Float32Array(live.length), ox = new Float32Array(live.length), oy = new Float32Array(live.length);
  const smooth = (x) => x * x * (3 - 2 * x);

  let cell = 1, dpr = 1, t0 = performance.now(), last = 0, raf = 0, running = false, visible = false;
  let ptr = null, lastMove = -9;
  const eased = { x: 0, y: 0, on: false };
  let trail = [], ripples = [];
  const now = () => (performance.now() - t0) / 1000;

  const frame = (t) => {
    const dt = Math.min(0.05, Math.max(0, t - last));
    last = t;
    const shown = Math.min(1, t / REVEAL);
    const cool = Math.exp(-dt * 8);
    if (ptr) {
      if (!eased.on) Object.assign(eased, { x: ptr.x, y: ptr.y, on: true });
      const px = eased.x, py = eased.y, k = 1 - Math.exp(-dt * 20);
      eased.x += (ptr.x - eased.x) * k; eased.y += (ptr.y - eased.y) * k;
      const steps = Math.min(40, Math.floor(Math.hypot(eased.x - px, eased.y - py) / (cell * 0.4)));
      for (let s = 1; s <= steps; s++) trail.push({ x: px + (eased.x - px) * s / steps, y: py + (eased.y - py) * s / steps, t });
    }
    trail = trail.filter((p) => t - p.t <= TRAIL).slice(-400);
    const fresh = Math.max(0, 1 - (t - lastMove) / 0.12) ** 2;
    const pushers = trail.map((p) => ({ x: p.x, y: p.y, w: (1 - (t - p.t) / TRAIL) ** 2 * 0.35 }));
    if (ptr && fresh > 0) pushers.push({ x: eased.x, y: eased.y, w: fresh });
    ripples = ripples.filter((r) => t - r.t <= RIPPLE);
    const rings = ripples.map((r) => ({ x: r.x, y: r.y, rad: (t - r.t) * cell * 13, str: (1 - (t - r.t) / RIPPLE) ** 1.5 }));
    const follow = 1 - Math.exp(-dt * 16);
    const pr = PUSH_R * cell, band = cell * 1.8, wave = cell * 3.2, amp = cell * 1.5;
    const pc = ptr && { c: ptr.x / cell - 0.5, r: ptr.y / cell - 0.5 };

    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, cols * cell, rows * cell);
    ctx.fillStyle = getComputedStyle(host).color;
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.font = `600 ${cell * 0.95}px ${getComputedStyle(host).fontFamily}`;
    for (let k = 0; k < live.length; k++) {
      const i = live[k], c = i % cols, r = (i / cols) | 0;
      if ((c / cols) * 0.8 + seed[k] * 0.2 > shown && seed[k] < 0.5) continue; // intro sweep
      let h = heat[k] * cool;
      if (pc) {
        const d = Math.hypot(c - pc.c, r - pc.r);
        if (d < HEAT_R) h = Math.max(h, smooth(1 - d / HEAT_R) * fresh);
      }
      let x = (c + 0.5) * cell, y = (r + 0.5) * cell, dx = 0, dy = 0;
      for (const p of pushers) {
        const vx = x - p.x, vy = y - p.y, d2 = vx * vx + vy * vy;
        if (d2 >= pr * pr || d2 < 1e-6) continue;
        const d = Math.sqrt(d2), f = smooth(1 - d / pr) * PUSH * cell * p.w;
        dx += (vx / d) * f; dy += (vy / d) * f;
      }
      const m = Math.hypot(dx, dy), cap = PUSH_MAX * cell;
      if (m > cap) { dx *= cap / m; dy *= cap / m; }
      for (const g of rings) {
        const vx = x - g.x, vy = y - g.y, d = Math.hypot(vx, vy), off = d - g.rad;
        if (d < 0.001 || Math.abs(off) >= band * 3) continue;
        const a = Math.exp(-((off / band) ** 2)) * g.str, s = Math.sin((off / wave) * Math.PI * 2) * a * amp;
        dx += (vx / d) * s; dy += (vy / d) * s; h = Math.max(h, a);
      }
      heat[k] = h < 0.02 ? 0 : h;
      ox[k] += (dx - ox[k]) * follow; oy[k] += (dy - oy[k]) * follow;
      x += ox[k]; y += oy[k];
      const g = GLYPHS[Math.round(heat[k] * GLYPHS.length) - 1];
      if (!g) { ctx.beginPath(); ctx.arc(x, y, cell * 0.18, 0, 6.2832); ctx.fill(); }
      else if (g === '█' || g === '▪') { const s = cell * (g === '█' ? 0.82 : 0.58); ctx.beginPath(); ctx.roundRect(x - s / 2, y - s / 2, s, s, cell * 0.16); ctx.fill(); }
      else ctx.fillText(g, x, y + 1);
    }
  };
  const loop = (ms) => { frame((ms - t0) / 1000); raf = requestAnimationFrame(loop); };
  const run = (on) => { if (on === running) return; running = on; on ? (raf = requestAnimationFrame(loop)) : cancelAnimationFrame(raf); };
  const size = () => {
    const w = host.clientWidth;
    if (!w) return;
    dpr = Math.min(2, devicePixelRatio || 1);
    cell = w / cols;
    cv.width = Math.round(w * dpr); cv.height = Math.round(rows * cell * dpr);
    if (reduce || !running) frame(reduce ? 99 : 0);
  };
  size();
  new ResizeObserver(size).observe(host);
  if (reduce) return;
  new IntersectionObserver(([e]) => {
    if (e.isIntersecting && !visible) t0 = performance.now();
    visible = e.isIntersecting;
    run(visible && !document.hidden);
  }, { threshold: 0.1 }).observe(host);
  document.addEventListener('visibilitychange', () => run(visible && !document.hidden));
  const at = (e) => { const b = cv.getBoundingClientRect(); return { x: e.clientX - b.left, y: e.clientY - b.top }; };
  host.addEventListener('pointermove', (e) => { ptr = at(e); lastMove = now(); }, { passive: true });
  host.addEventListener('pointerleave', () => { ptr = null; eased.on = false; });
  host.addEventListener('pointerdown', (e) => { ripples = [...ripples, { ...at(e), t: now() }].slice(-6); });
})();
