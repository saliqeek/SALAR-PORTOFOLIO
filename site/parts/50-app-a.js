/* ============================================================================
   PORTFOLIO OS — runtime
   Part A: utilities · preloader · 3D hero · ambient field · cursor · motion
   No external runtime dependencies. Everything degrades gracefully.
   ========================================================================= */
(() => {
'use strict';

/* The bundle is shared by the main site and the standalone /admin/ page, and
   each document contains only the sections it needs.

   A Proxy stand-in was tried first and rejected: an object is always truthy,
   so every existing `if (!el) return;` guard silently stopped working and the
   failures moved somewhere harder to see. Returning real null keeps those
   guards honest; the call sites that genuinely need protection use `?.`.

   $  -> Element | null   (unchanged semantics, explicit)
   $q -> Element | inert  for the handful of unconditional writes  */
const $  = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const lerp = (a, b, t) => a + (b - a) * t;
const mq = q => (typeof window.matchMedia === 'function'
  ? window.matchMedia(q)
  : { matches: false, addEventListener() {}, removeEventListener() {} });
const RM = mq('(prefers-reduced-motion: reduce)').matches;
const TOUCH = mq('(hover: none)').matches;
const esc = s => String(s).replace(/[&<>"']/g, c =>
  ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

const MEDIA_SRC = window.__MEDIA__ || {};
const img = (key, w) => {
  const m = MEDIA_SRC[key];
  if (!m) return '';
  // SVG covers are resolution-independent — no variants to choose between
  if (m.svg || !m.srcset) return m.src;
  if (!w) return m.src;
  const hit = m.srcset.find(s => s.w >= w) || m.srcset[m.srcset.length - 1];
  return hit.src;
};
const srcset = key => (MEDIA_SRC[key]?.srcset || []).map(s => `${s.src} ${s.w}w`).join(', ');
const isSvg = key => !!MEDIA_SRC[key]?.svg;
const lqip = key => MEDIA_SRC[key]?.lqip || '';

/* ────────────────────────────────────────────────── ICONS */
const ICONS = {
  home:'<path d="M3 10.5L12 3l9 7.5V20a1.5 1.5 0 01-1.5 1.5h-5V14h-5v7.5h-5A1.5 1.5 0 013 20z"/>',
  user:'<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.2 3.6-7 8-7s8 2.8 8 7"/>',
  layers:'<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
  briefcase:'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 012-2h4a2 2 0 012 2v2"/>',
  grid:'<rect x="3" y="3" width="7.5" height="7.5" rx="1.5"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="1.5"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="1.5"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1.5"/>',
  github:'<path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.9a3.4 3.4 0 00-.9-2.6c3-.3 6.2-1.5 6.2-6.7A5.2 5.2 0 0019.9 5a4.9 4.9 0 00-.1-3.6s-1.1-.3-3.6 1.4a12.3 12.3 0 00-6.4 0C7.3 1.1 6.2 1.4 6.2 1.4A4.9 4.9 0 006.1 5a5.2 5.2 0 00-1.4 3.6c0 5.2 3.2 6.4 6.2 6.7a3.4 3.4 0 00-.9 2.6V22"/>',
  pen:'<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 013 3L7 19l-4 1 1-4z"/>',
  sparkle:'<path d="M12 3l1.9 4.6L18.5 9l-4.6 1.9L12 15l-1.9-4.1L5.5 9l4.6-1.4z"/><path d="M18 15l.9 2.1 2.1.9-2.1.9-.9 2.1-.9-2.1-2.1-.9 2.1-.9z"/>',
  quote:'<path d="M9 11H5a3 3 0 013-3V6a5 5 0 00-5 5v7h6zM20 11h-4a3 3 0 013-3V6a5 5 0 00-5 5v7h6z"/>',
  mail:'<rect x="2.5" y="4.5" width="19" height="15" rx="2.5"/><path d="M3 7l9 6 9-6"/>',
  moon:'<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>',
  sun:'<circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
  globe:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a15 15 0 010 18M12 3a15 15 0 000 18"/>',
  download:'<path d="M12 3v12m0 0l-4-4m4 4l4-4M4 17v2a2 2 0 002 2h12a2 2 0 002-2v-2"/>',
  shield:'<path d="M12 22s8-3.5 8-10V5l-8-3-8 3v7c0 6.5 8 10 8 10z"/>',
  code:'<path d="M8 6l-6 6 6 6M16 6l6 6-6 6"/>',
  compass:'<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
  eye:'<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7-10-7-10-7z"/><circle cx="12" cy="12" r="3"/>',
  users:'<circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.6 3.1-6 7-6s7 2.4 7 6"/><path d="M17 5.5a3.5 3.5 0 010 6.9M18 20c0-2.2-.6-3.9-1.7-5.2"/>',
  zap:'<path d="M13 2L4.5 13H11l-1 9 8.5-11H12z"/>',
  check:'<path d="M20 6L9 17l-5-5"/>',
  star:'<path d="M12 2l2.9 6.3 6.6.8-4.9 4.6 1.3 6.7L12 17l-5.9 3.4 1.3-6.7L2.5 9.1l6.6-.8z"/>',
  fork:'<circle cx="6" cy="5" r="2.5"/><circle cx="18" cy="5" r="2.5"/><circle cx="12" cy="19" r="2.5"/><path d="M6 7.5v2a3 3 0 003 3h6a3 3 0 003-3v-2M12 12.5v4"/>',
  merge:'<circle cx="7" cy="6" r="2.5"/><circle cx="7" cy="18" r="2.5"/><circle cx="17" cy="12" r="2.5"/><path d="M7 8.5v7M9.5 6h2a3 3 0 013 3v.5"/>',
  tag:'<path d="M3 12V5a2 2 0 012-2h7l9 9-9 9z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
  pr:'<circle cx="7" cy="6" r="2.5"/><circle cx="7" cy="18" r="2.5"/><circle cx="17" cy="18" r="2.5"/><path d="M7 8.5v7M17 15.5V10l-4-4"/>',
  commit:'<circle cx="12" cy="12" r="3.5"/><path d="M2 12h6.5M15.5 12H22"/>',
  clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
  msg:'<path d="M21 11.5a8.4 8.4 0 01-9 8.4 8.4 8.4 0 01-3.8-.9L3 20.5l1.5-4.6A8.4 8.4 0 0121 11.5z"/>',
  chart:'<path d="M3 3v18h18"/><path d="M7 15l4-5 3 3 5-7"/>',
  settings:'<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.6 1.6 0 00.3 1.8l.1.1a2 2 0 11-2.8 2.8l-.1-.1a1.6 1.6 0 00-2.7 1.1V21a2 2 0 11-4 0v-.1A1.6 1.6 0 006.9 19l-.1.1A2 2 0 114 16.3l.1-.1a1.6 1.6 0 00-1.1-2.7H3a2 2 0 110-4h.1A1.6 1.6 0 004.6 6.9L4.5 6.8A2 2 0 117.3 4l.1.1a1.6 1.6 0 002.7-1.1V3a2 2 0 114 0v.1A1.6 1.6 0 0017.1 5l.1-.1A2 2 0 1120 7.7l-.1.1a1.6 1.6 0 001.1 2.7H21a2 2 0 110 4h-.1a1.6 1.6 0 00-1.5 1z"/>',
  plus:'<path d="M12 5v14M5 12h14"/>',
  edit:'<path d="M11 4H4a2 2 0 00-2 2v14a2 2 0 002 2h14a2 2 0 002-2v-7"/><path d="M18.5 2.5a2.1 2.1 0 013 3L12 15l-4 1 1-4z"/>',
  arrow:'<path d="M5 12h14M13 6l6 6-6 6"/>',
};
const ico = (n, w = 2) =>
  `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round">${ICONS[n] || ''}</svg>`;

/* ═══════════════════════════════════════════════ PRELOADER + BOOT */
const preloader = $('#preloader');
const preBar = $('#preBar'), prePct = $('#prePct'), preStatus = $('#preStatus');
const STATUS = ['Initialising', 'Compiling shaders', 'Loading assets', 'Building index', 'Warming cache', 'Ready'];

(function preName() {
  const el = $('#preName'); if (!el) return;
  [...'SALAR HAVIZARI'].forEach((ch, i) => {
    const s = document.createElement('span');
    s.textContent = ch === ' ' ? '\u00A0' : ch;
    s.style.animationDelay = (0.35 + i * 0.035) + 's';
    el.appendChild(s);
  });
})();

/* preloader particle vortex */
(function preVortex() {
  const c = $('#preCanvas'); if (!c || RM) return;
  const ctx = c.getContext('2d'); let raf, t = 0;
  const dpr = Math.min(devicePixelRatio || 1, 2);
  const P = Array.from({ length: 90 }, () => ({
    a: Math.random() * Math.PI * 2,
    r: 60 + Math.random() * 200,
    s: 0.004 + Math.random() * 0.012,
    z: Math.random(),
  }));
  function size() {
    const b = c.getBoundingClientRect();
    c.width = b.width * dpr; c.height = b.height * dpr;
  }
  size();
  function draw() {
    t += 1;
    const w = c.width, h = c.height, cx = w / 2, cy = h / 2;
    ctx.clearRect(0, 0, w, h);
    P.forEach(p => {
      p.a += p.s; p.r -= 0.35 + p.z;
      if (p.r < 20) { p.r = 200 + Math.random() * 120; p.a = Math.random() * Math.PI * 2; }
      const x = cx + Math.cos(p.a) * p.r * dpr, y = cy + Math.sin(p.a) * p.r * dpr * 0.55;
      const al = clamp((p.r - 20) / 200, 0, 1) * 0.7;
      ctx.beginPath();
      ctx.arc(x, y, (0.6 + p.z * 1.4) * dpr, 0, 7);
      ctx.fillStyle = `rgba(${p.z > .6 ? '139,92,246' : '76,141,255'},${al})`;
      ctx.fill();
    });
    raf = requestAnimationFrame(draw);
  }
  draw();
  window.__preStop = () => cancelAnimationFrame(raf);
})();

/* Secondary pages (/admin/) have no preloader: skip the whole boot sequence
   rather than tick an interval against elements that are not there. */
let progress = 0, booted = false;
const tick = preloader ? setInterval(() => {
  progress = Math.min(100, progress + Math.random() * 13 + 5);
  preBar.style.width = progress + '%';
  prePct.textContent = Math.floor(progress) + '%';
  preStatus.textContent = STATUS[Math.min(STATUS.length - 1, Math.floor(progress / 18))];
  if (progress >= 100) { clearInterval(tick); setTimeout(boot, 380); }
}, RM ? 60 : 190) : null;

if (!preloader) {
  // No splash on this page: mark the document ready immediately so any CSS
  // gated on [data-ready] applies, and skip the hero-only entrance work.
  document.body.dataset.ready = '1';
}

function boot() {
  if (booted) return; booted = true;
  window.__preStop && window.__preStop();
  preloader.classList.add('done');
  const curtain = $('#curtain');
  if (curtain) {
    requestAnimationFrame(() => curtain.classList.add('lift'));
    setTimeout(() => curtain.remove(), 1200);
  }
  setTimeout(() => preloader.remove(), 1200);
  document.body.dataset.ready = '1';
  heroIntro();
  startHero3D();
}

/* ═══════════════════════════════════════════ AMBIENT PARTICLE FIELD */
(function field() {
  const c = $('#field'); if (!c || RM) return;
  const ctx = c.getContext('2d', { alpha: true });
  const dpr = Math.min(devicePixelRatio || 1, 2);
  let W = 0, H = 0, pts = [], mouse = { x: -999, y: -999 };

  function size() {
    W = innerWidth; H = innerHeight;
    c.width = W * dpr; c.height = H * dpr;
    c.style.width = W + 'px'; c.style.height = H + 'px';
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const n = clamp(Math.round(W * H / 22000), 26, 88);
    pts = Array.from({ length: n }, () => ({
      x: Math.random() * W, y: Math.random() * H,
      vx: (Math.random() - .5) * .22, vy: (Math.random() - .5) * .22,
      r: Math.random() * 1.5 + .6,
    }));
  }
  size();
  addEventListener('resize', size, { passive: true });
  addEventListener('mousemove', e => { mouse.x = e.clientX; mouse.y = e.clientY; }, { passive: true });
  addEventListener('mouseleave', () => { mouse.x = mouse.y = -999; });

  let visible = true;
  document.addEventListener('visibilitychange', () => { visible = !document.hidden; });

  function frame() {
    requestAnimationFrame(frame);
    if (!visible) return;
    ctx.clearRect(0, 0, W, H);
    const light = document.documentElement.dataset.theme === 'light';
    const base = light ? '37,99,235' : '120,165,255';

    for (let i = 0; i < pts.length; i++) {
      const p = pts[i];
      p.x += p.vx; p.y += p.vy;
      if (p.x < 0 || p.x > W) p.vx *= -1;
      if (p.y < 0 || p.y > H) p.vy *= -1;

      const dx = p.x - mouse.x, dy = p.y - mouse.y;
      const d2 = dx * dx + dy * dy;
      if (d2 < 26000) {
        const f = (1 - d2 / 26000) * 0.9;
        p.x += dx / Math.sqrt(d2 + 1) * f; p.y += dy / Math.sqrt(d2 + 1) * f;
      }
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 7);
      ctx.fillStyle = `rgba(${base},${light ? .22 : .3})`; ctx.fill();

      for (let j = i + 1; j < pts.length; j++) {
        const q = pts[j], ax = p.x - q.x, ay = p.y - q.y, dd = ax * ax + ay * ay;
        if (dd < 15000) {
          ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y);
          ctx.strokeStyle = `rgba(${base},${(1 - dd / 15000) * (light ? .1 : .14)})`;
          ctx.lineWidth = .7; ctx.stroke();
        }
      }
    }
  }
  frame();
})();

/* ═══════════════════════════════════════════════ 3D HERO SCENE
   Hand-rolled 3D engine on Canvas2D: perspective projection, depth sorting,
   quaternion-free euler rotation. Zero dependencies, ~60fps, offline-safe.
   In the Next.js build this is replaced by React Three Fiber (see src/).      */
function startHero3D() {
  const c = $('#hero3d'); if (!c || RM) return;
  const ctx = c.getContext('2d', { alpha: true });
  const dpr = Math.min(devicePixelRatio || 1, 2);
  let W = 0, H = 0, t = 0, running = true;
  const mouse = { x: 0, y: 0, tx: 0, ty: 0 };

  /* — icosahedron geometry */
  const PHI = (1 + Math.sqrt(5)) / 2;
  let V = [
    [-1, PHI, 0], [1, PHI, 0], [-1, -PHI, 0], [1, -PHI, 0],
    [0, -1, PHI], [0, 1, PHI], [0, -1, -PHI], [0, 1, -PHI],
    [PHI, 0, -1], [PHI, 0, 1], [-PHI, 0, -1], [-PHI, 0, 1],
  ];
  const norm = Math.hypot(1, PHI);
  V = V.map(v => v.map(x => x / norm));
  const E = [[0,1],[0,5],[0,7],[0,10],[0,11],[1,5],[1,7],[1,8],[1,9],[2,3],[2,4],[2,6],[2,10],[2,11],
             [3,4],[3,6],[3,8],[3,9],[4,5],[4,9],[4,11],[5,9],[5,11],[6,7],[6,8],[6,10],[7,8],[7,10],
             [8,9],[10,11]];

  /* — orbiting satellites */
  const SAT = Array.from({ length: 22 }, (_, i) => ({
    a: (i / 22) * Math.PI * 2, r: 1.9 + (i % 4) * 0.42,
    y: (Math.random() - .5) * 2.1, s: 0.0022 + (i % 5) * 0.0009,
    sz: 1.1 + Math.random() * 2.1, hue: i % 3,
  }));

  function size() {
    const b = c.getBoundingClientRect();
    W = b.width; H = b.height;
    c.width = W * dpr; c.height = H * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  size();
  addEventListener('resize', size, { passive: true });

  addEventListener('mousemove', e => {
    mouse.tx = (e.clientX / innerWidth - .5) * 2;
    mouse.ty = (e.clientY / innerHeight - .5) * 2;
  }, { passive: true });

  const io = new IntersectionObserver(([e]) => { running = e.isIntersecting; }, { threshold: 0 });
  io.observe(c);

  function project(p, cx, cy, scale) {
    const z = p[2] + 4.2;
    const f = scale / z;
    return [cx + p[0] * f, cy + p[1] * f, z];
  }
  function rot(p, rx, ry) {
    let [x, y, z] = p;
    let c1 = Math.cos(ry), s1 = Math.sin(ry);
    [x, z] = [x * c1 - z * s1, x * s1 + z * c1];
    let c2 = Math.cos(rx), s2 = Math.sin(rx);
    [y, z] = [y * c2 - z * s2, y * s2 + z * c2];
    return [x, y, z];
  }

  function frame() {
    requestAnimationFrame(frame);
    if (!running || document.hidden) return;
    t += 0.0042;
    mouse.x = lerp(mouse.x, mouse.tx, 0.055);
    mouse.y = lerp(mouse.y, mouse.ty, 0.055);

    ctx.clearRect(0, 0, W, H);
    const light = document.documentElement.dataset.theme === 'light';
    const isNarrow = W < 900;
    const rtl = document.documentElement.dir === 'rtl';
    // hero copy flips side in RTL — the scene must follow the portrait
    const cx = isNarrow ? W * 0.5 : (rtl ? W * 0.335 : W * 0.665);
    const cy = isNarrow ? H * 0.34 : H * 0.48;
    const scale = Math.min(W, H) * (isNarrow ? 0.52 : 0.56);

    const rx = t * 0.7 + mouse.y * 0.42;
    const ry = t + mouse.x * 0.55;

    const pv = V.map(v => project(rot(v, rx, ry), cx, cy, scale));

    /* satellites behind */
    SAT.forEach(s => {
      s.a += s.s;
      const p = project(rot([Math.cos(s.a) * s.r, s.y, Math.sin(s.a) * s.r], rx * .6, ry * .8), cx, cy, scale);
      const depth = clamp((6.2 - p[2]) / 3.4, 0, 1);
      const col = s.hue === 0 ? '76,141,255' : s.hue === 1 ? '139,92,246' : '34,211,238';
      ctx.beginPath();
      ctx.arc(p[0], p[1], s.sz * depth * (isNarrow ? .8 : 1), 0, 7);
      ctx.fillStyle = `rgba(${col},${depth * (light ? .5 : .78)})`;
      ctx.fill();
      if (depth > .72) {
        ctx.beginPath(); ctx.arc(p[0], p[1], s.sz * depth * 4.5, 0, 7);
        ctx.fillStyle = `rgba(${col},${(depth - .72) * .18})`; ctx.fill();
      }
    });

    /* edges */
    E.forEach(([a, b]) => {
      const p = pv[a], q = pv[b];
      const depth = clamp((6.4 - (p[2] + q[2]) / 2) / 3, 0, 1);
      const g = ctx.createLinearGradient(p[0], p[1], q[0], q[1]);
      const o = depth * (light ? .5 : .82);
      g.addColorStop(0, `rgba(76,141,255,${o})`);
      g.addColorStop(1, `rgba(139,92,246,${o})`);
      ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]);
      ctx.strokeStyle = g; ctx.lineWidth = 0.5 + depth * 1.15; ctx.stroke();
    });

    /* vertices */
    pv.forEach(p => {
      const depth = clamp((6.4 - p[2]) / 3, 0, 1);
      ctx.beginPath(); ctx.arc(p[0], p[1], 1.4 + depth * 2.4, 0, 7);
      ctx.fillStyle = `rgba(${light ? '37,99,235' : '190,215,255'},${depth})`;
      ctx.fill();
      ctx.beginPath(); ctx.arc(p[0], p[1], (1.4 + depth * 2.4) * 3.6, 0, 7);
      ctx.fillStyle = `rgba(76,141,255,${depth * .1})`; ctx.fill();
    });

    /* core glow */
    const core = project([0, 0, 0], cx, cy, scale);
    const rg = ctx.createRadialGradient(core[0], core[1], 0, core[0], core[1], scale * .5);
    rg.addColorStop(0, `rgba(139,92,246,${light ? .07 : .17})`);
    rg.addColorStop(1, 'rgba(139,92,246,0)');
    ctx.fillStyle = rg;
    ctx.beginPath(); ctx.arc(core[0], core[1], scale * .5, 0, 7); ctx.fill();
  }
  frame();
}

/* ══════════════════════════════════════════════════ HERO INTRO */
function heroIntro() {
  /* Line-mask reveal. Deliberately NOT per-character: a transformed child
     inside a background-clip:text element gets its own composited layer,
     which makes the clipped gradient render as nothing. Masking the whole
     line keeps the gradient intact and reads more editorial. */
  const lines = $$('[data-split]');

  if (RM) {
    $$('[data-hero]').forEach(e => { e.style.opacity = 1; e.style.transform = 'none'; });
    lines.forEach(e => { e.style.opacity = 1; e.style.transform = 'none'; });
    return;
  }

  lines.forEach((el, i) => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(105%)';
    el.style.transition = 'opacity .85s cubic-bezier(.22,1,.36,1), transform 1.05s cubic-bezier(.22,1,.36,1)';
    setTimeout(() => { el.style.opacity = '1'; el.style.transform = 'none'; }, 200 + i * 135);
  });

  $$('[data-hero]').forEach(el => {
    const d = +el.dataset.hero;
    if (d === 2) return;
    el.style.opacity = '0';
    el.style.transform = d === 7 ? 'translateY(30px) scale(.97)' : 'translateY(22px)';
    el.style.transition = 'opacity .95s cubic-bezier(.22,1,.36,1), transform .95s cubic-bezier(.22,1,.36,1)';
    setTimeout(() => { el.style.opacity = '1'; el.style.transform = 'none'; }, 320 + d * 105);
  });
}

/* ══════════════════════════════════════════════ SCROLL REVEAL */
const revealIO = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('seen');
    if (e.target.hasAttribute('data-stagger')) {
      [...e.target.children].forEach((ch, i) => { ch.style.transitionDelay = (i * 62) + 'ms'; });
    }
    revealIO.unobserve(e.target);
  });
}, { threshold: 0.1, rootMargin: '0px 0px -8% 0px' });

const observeReveals = (root = document) =>
  $$('[data-reveal], [data-stagger]', root).forEach(el => {
    if (!el.classList.contains('seen')) revealIO.observe(el);
  });

/* ══════════════════════════════════════════ COUNTER ANIMATION */
function countUp(el, target, decimals = 0, suffix = '') {
  if (RM) { el.textContent = target.toFixed(decimals) + suffix; return; }
  const dur = 1700, t0 = performance.now();
  const step = now => {
    const p = clamp((now - t0) / dur, 0, 1);
    const e = 1 - Math.pow(1 - p, 4);
    el.textContent = (target * e).toFixed(decimals) + suffix;
    if (p < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}

/* ══════════════════════════════════════════════ CUSTOM CURSOR */
(function cursor() {
  if (TOUCH) return;
  const dot = $('#cDot'), ring = $('#cRing'), label = $('#cLabel');
  let mx = innerWidth / 2, my = innerHeight / 2, rx = mx, ry = my;

  let live = false;
  addEventListener('mousemove', e => {
    mx = e.clientX; my = e.clientY;
    if (!live) {                       // avoid a ring parked at 0,0 or centre
      live = true; rx = mx; ry = my;
      document.body.classList.add('cursor-live');
    }
    dot.style.transform = `translate(${mx}px,${my}px)`;
    label.style.left = mx + 'px'; label.style.top = (my - 42) + 'px';
  }, { passive: true });

  (function loop() {
    rx = lerp(rx, mx, .17); ry = lerp(ry, my, .17);
    ring.style.transform = `translate(${rx}px,${ry}px)`;
    requestAnimationFrame(loop);
  })();

  document.addEventListener('mouseover', e => {
    const t = e.target.closest('a,button,[data-cursor],input,textarea,select,.proj,.skill-card,.post');
    if (t) {
      ring.classList.add('hot');
      const txt = t.dataset.cursor;
      if (txt) { label.textContent = txt; label.classList.add('on'); }
    }
  });
  document.addEventListener('mouseout', e => {
    const t = e.target.closest('a,button,[data-cursor],input,textarea,select,.proj,.skill-card,.post');
    if (t) { ring.classList.remove('hot'); label.classList.remove('on'); }
  });
  addEventListener('mouseleave', () => { ring.classList.add('hide'); dot.style.opacity = 0; });
  addEventListener('mouseenter', () => { ring.classList.remove('hide'); dot.style.opacity = 1; });
})();

/* ══════════════════════════════════════ SPOTLIGHT ON CARDS */
document.addEventListener('mousemove', e => {
  const card = e.target.closest('.spot');
  if (!card) return;
  const r = card.getBoundingClientRect();
  card.style.setProperty('--mx', (e.clientX - r.left) + 'px');
  card.style.setProperty('--my', (e.clientY - r.top) + 'px');
}, { passive: true });

/* ═══════════════════════════════════ SCROLL PROGRESS + NAV STATE */
const nav = $('#nav'), sp = $('#scrollProgress');
let ticking = false;
addEventListener('scroll', () => {
  if (ticking) return;
  ticking = true;
  requestAnimationFrame(() => {
    const y = scrollY;
    const max = document.documentElement.scrollHeight - innerHeight;
    if (sp) sp.style.width = (max > 0 ? (y / max) * 100 : 0) + '%';
    if (nav) nav.classList.toggle('stuck', y > 40);
    ticking = false;
  });
}, { passive: true });

/* parallax on aurora */
if (!RM) {
  addEventListener('mousemove', e => {
    const x = (e.clientX / innerWidth - .5), y = (e.clientY / innerHeight - .5);
    $$('.aurora').forEach((a, i) => {
      const f = (i + 1) * 14;
      a.style.transform = `translate3d(${x * f}px,${y * f}px,0)`;
    });
  }, { passive: true });
}

/* portrait 3D tilt */
(function tilt() {
  const p = $('#portrait'); if (!p || RM || TOUCH) return;
  const wrap = p.parentElement; if (!wrap) return;   // absent on secondary pages
  wrap.addEventListener('mousemove', e => {
    const r = p.getBoundingClientRect();
    const x = (e.clientX - r.left) / r.width - .5;
    const y = (e.clientY - r.top) / r.height - .5;
    p.style.transform = `perspective(900px) rotateY(${x * 9}deg) rotateX(${-y * 9}deg) translateZ(14px)`;
  });
  wrap.addEventListener('mouseleave', () => { p.style.transform = ''; });
})();

/* Opened straight off disk?
   Under file:// the lazy-loading intersection logic never fires reliably and
   some browsers refuse cross-document SVG entirely, so covers appear blank
   while the page looks otherwise fine — which reads as "the images are
   broken". Say so plainly instead of letting the reader guess. */
(function fileProtocolNotice() {
  if (location.protocol !== 'file:') return;
  const fa = (window.__LOCALE__ || document.documentElement.lang) === 'fa';
  const el = document.createElement('div');
  el.setAttribute('role', 'status');
  el.style.cssText =
    'position:fixed;inset-inline:0;bottom:0;z-index:99999;padding:14px 18px;' +
    'font:14px/1.6 system-ui,sans-serif;text-align:center;color:#08101d;' +
    'background:#f5a524;box-shadow:0 -8px 30px rgba(0,0,0,.4)';
  el.innerHTML = fa
    ? 'این صفحه مستقیم از روی فایل باز شده و بخشی از تصاویر بارگذاری نمی‌شود. ' +
      'در پوشهٔ پروژه <b style="font-family:monospace">npm run serve</b> را اجرا کنید ' +
      'و <b style="font-family:monospace">localhost:8000</b> را باز کنید.'
    : 'This page was opened directly from disk, so some images will not load. ' +
      'Run <b style="font-family:monospace">npm run serve</b> in the project folder ' +
      'and open <b style="font-family:monospace">localhost:8000</b>.';
  addEventListener('DOMContentLoaded', () => document.body.appendChild(el));
})();

/* expose shared helpers to Part B */
window.__PF = { $, $$, clamp, lerp, RM, TOUCH, esc, ico, img, srcset, lqip, isSvg,
                observeReveals, countUp, revealIO };
})();
