/**
 * Headless integration test for index.html.
 * Boots the page in jsdom, runs the preloader to completion, then asserts
 * that every section rendered, interactions work, and no errors were thrown.
 */
import { JSDOM, VirtualConsole } from 'jsdom';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '..');

// Which page? default = Persian (canonical). `node test_site.mjs en` = English.
const LOCALE = (process.argv[2] === 'en') ? 'en' : 'fa';
const file = LOCALE === 'en'
  ? path.join(ROOT, 'en', 'index.html')
  : path.join(ROOT, 'index.html');
const PAGE_DIR = path.dirname(file);
const html = fs.readFileSync(file, 'utf8');
const L = (fa, en) => (LOCALE === 'fa' ? fa : en);

const errors = [];
const logs = [];
const vc = new VirtualConsole();
vc.on('jsdomError', e => {
  // canvas is not implemented in jsdom; that's expected and non-fatal
  if (/not implemented|getContext/i.test(e.message)) return;
  errors.push('jsdomError: ' + e.message);
});
vc.on('error', (...a) => errors.push('error: ' + a.join(' ')));
vc.on('log', (...a) => logs.push(a.join(' ')));

// Browser APIs jsdom lacks must exist BEFORE inline scripts parse.
const stubCtx = new Proxy({}, {
  get: (t, p) => {
    if (p === 'createLinearGradient' || p === 'createRadialGradient')
      return () => ({ addColorStop() {} });
    if (p === 'getImageData') return () => ({ data: new Uint8ClampedArray(4) });
    if (p === 'canvas') return null;
    return () => {};
  },
});

const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  pretendToBeVisual: true,
  url: LOCALE === 'en' ? 'https://salarhavizari.com/en' : 'https://salarhavizari.com/',
  virtualConsole: vc,
  beforeParse(w) {
    w.HTMLCanvasElement.prototype.getContext = () => stubCtx;
    w.matchMedia = q => ({
      matches: /prefers-color-scheme: dark/.test(q),
      media: q, onchange: null,
      addEventListener() {}, removeEventListener() {},
      addListener() {}, removeListener() {}, dispatchEvent() { return false; },
    });
    w.scrollTo = () => {};
    w.Element.prototype.scrollIntoView = function () {};
    w.IntersectionObserver = class {
      constructor(cb) { this.cb = cb; }
      observe(el) { this.cb([{ isIntersecting: true, target: el }], this); }
      unobserve() {} disconnect() {}
    };
    w.requestAnimationFrame = cb => setTimeout(() => cb(Date.now()), 0);
    w.cancelAnimationFrame = id => clearTimeout(id);
    if (!w.navigator.clipboard) {
      Object.defineProperty(w.navigator, 'clipboard', {
        value: { writeText: () => Promise.resolve() }, configurable: true,
      });
    }
    w.print = () => {};
  },
});
const { window } = dom;
const { document } = window;

const results = [];
const ok = (name, cond, extra = '') =>
  results.push({ name, pass: !!cond, extra: cond ? '' : extra });

await new Promise(r => window.addEventListener('load', r, { once: true }));
// let the preloader interval complete (progress ticks every ~190ms, needs ~10 ticks)
await new Promise(r => setTimeout(r, 4000));

const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];

/* ── structure */
ok('title set', L(/سالار حویزری/, /Salar Havizari/).test(document.title));
ok('JSON-LD present', $('script[type="application/ld+json"]'));
ok('JSON-LD parses', (() => {
  try { JSON.parse($('script[type="application/ld+json"]').textContent); return true; }
  catch { return false; }
})());
ok('canonical link', $('link[rel="canonical"]'));
ok('og:image', $('meta[property="og:image"]'));
ok('skip link', $('.skip-link'));

/* ── rendered sections */
// The header avatar is the site's primary trust signal and must survive
// both locales and the relative-path rewrite that /en/ pages go through.
ok('header avatar present and resolvable', (() => {
  const a = $('.nav-avatar img');
  if (!a) return false;
  const src = a.getAttribute('src');
  if (!src || /MEDIA_AVATAR/.test(src)) return false;
  return fs.existsSync(path.resolve(PAGE_DIR, src.replace(/^\//, '')));
})(), 'nav avatar must point at a real file on disk');

ok('nav links rendered', $$('.nav-link').length === 10, `got ${$$('.nav-link').length}`);
ok('drawer rendered', $$('#drawer a').length >= 10);
ok('hero stats rendered', $$('#heroStats .stat').length === 4);
ok('roles rendered', $$('#roleTrack b').length === 4);
ok('marquee rendered', $$('#marquee span').length >= 30);
ok('story tabs', $$('.story-tab').length === 4);
ok('story panels', $$('.story-panel').length === 4);
ok('journey nodes', $$('.jnode').length === 8, `${$$('.jnode').length}`);
ok('skill domains', $$('.dom-tab').length === 4, `${$$('.dom-tab').length}`);
ok('skill categories in domain', $$('#skillCats .chip').length === 4, `${$$('#skillCats .chip').length}`);
ok('skill cards', $$('#skillGrid .skill-card').length === 7, `${$$('#skillGrid .skill-card').length}`);
ok('experience cards', $$('.xp').length === 4);
ok('hybrid cards', $$('.hyb').length === 3, `${$$('.hyb').length}`);
ok('leadership rows', $$('.lead').length === 6, `${$$('.lead').length}`);
ok('leadership has tags', $$('.lead-tags .tag').length >= 20);
ok('hybrid has tags', $$('.hyb-tags .tag').length >= 12);
ok('domain gateways', $$('.domain').length === 5, `${$$('.domain').length}`);
ok('projects collapsed by default', $$('.proj').length === 0, `${$$('.proj').length} showing`);
ok('gateways carry reference sites', $$('.dom-ref').length >= 15, `${$$('.dom-ref').length}`);
ok('gateways show project counts', $$('.dom-count b').length === 5);
ok('all 50 projects reachable', (() => {
  const seen = new Set();
  for (const d of ['hw', 'sw', 'ai', 'ops', 'web']) {
    const b = document.querySelector(`.domain[data-d="${d}"]`);
    b.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    $$('.proj').forEach(p => seen.add(p.dataset.id));
    const back = $('#domClose'); if (back) back.click();
  }
  return seen.size === 50;
})(), 'reachable project count');
ok('github heatmap cells', $$('#heat i').length === 371, `got ${$$('#heat i').length}`);
ok('github stats', $$('#ghStats .gh-stat').length === 4);
ok('github repos', $$('#ghRepos .repo').length === 5);
ok('language keys', $$('#langKeys .lang-key').length === 6);
ok('activity items', $$('#ghActivity li').length === 5);
ok('blog posts', $$('#blogGrid .post').length === 6);
ok('services', $$('#svcGrid .svc').length === 5);
ok('faq items', $$('#faqGrid > div').length === 3);
ok('testimonials', $$('.tst-slide').length === 4);
ok('testimonial dots', $$('#tstDots button').length === 4);
ok('booking slots', $$('#slots .slot').length === 6);
ok('year filled', /^20\d\d$/.test($('#year').textContent));

/* ── images resolve to real files */
const imgs = $$('img[src]');
let missing = [];
imgs.forEach(i => {
  const src = i.getAttribute('src');
  if (src.startsWith('data:')) return;
  const p = path.resolve(PAGE_DIR, src.replace(/^\//, ''));
  if (!fs.existsSync(p)) missing.push(src);
});
ok('all <img> src exist on disk', missing.length === 0, missing.join(', '));

// Covers are the first thing a reader sees in the work section. When every
// one of them was loading="lazy" the section rendered as empty frames until
// the reader scrolled — and under file:// they never resolved at all, which
// looks exactly like "the images are broken". The first row must be eager.
ok('first project covers load eagerly', (() => {
  const b = document.querySelector('.domain[data-d="hw"]');
  if (b) b.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
  const im = $$('.proj-media img');
  if (im.length < 4) return false;
  const eager = im.slice(0, 4).every(i => i.getAttribute('loading') === 'eager');
  const back = $('#domClose'); if (back) back.click();
  return eager;
})(), 'above-the-fold covers must not wait for an intersection callback');

// A cover that fails to decode should degrade to a labelled placeholder,
// never to a black rectangle the reader reads as a broken page.
ok('covers declare a failure fallback',
   /img-failed/.test(html), 'onerror handler + .img-failed style must both ship');
// Every project must own its cover. Six covers rotating across forty projects
// (the previous state) made unrelated projects look identical.
ok('every project has a unique cover', (() => {
  const srcs = new Set();
  for (const d of ['hw', 'sw', 'ai', 'ops', 'web']) {
    const b = document.querySelector(`.domain[data-d="${d}"]`);
    if (b) b.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    $$('.proj-media img').forEach(i => srcs.add(i.getAttribute('src')));
    const back = document.querySelector('#domClose'); if (back) back.click();
  }
  return srcs.size === 50;
})());

// An SVG with a raw '<' in a text node is invalid XML and renders as nothing,
// while still returning HTTP 200 — so file existence alone proves little.
ok('covers are animated', (() => {
  // Motion must exist in the artwork itself, not only on the card.
  let animated = 0;
  for (const f of fs.readdirSync(path.join(ROOT, 'media', 'covers'))) {
    if (!f.endsWith('.svg')) continue;
    const t = fs.readFileSync(path.join(ROOT, 'media', 'covers', f), 'utf8');
    if (/class="(pulse|drift|blink|draw)/.test(t) || /<animate/.test(t)) animated++;
  }
  return animated === 50;
})(), 'animated cover count');

// Regression guard. A Persian string inside an SVG <text> node resolves
// against the *viewer's* font. The covers use a monospace stack, which has no
// Arabic glyphs — the browser fell back, lost the cursive joins, and rendered
// "ادامه" as four disconnected letters. Persian in artwork must be outlines.
ok('no unshaped Persian in SVG text nodes', (() => {
  const bad = [];
  for (const f of fs.readdirSync(path.join(ROOT, 'media', 'covers'))) {
    if (!f.endsWith('.svg')) continue;
    const src = fs.readFileSync(path.join(ROOT, 'media', 'covers', f), 'utf8');
    for (const m of src.matchAll(/<text[^>]*>([\s\S]*?)<\/text>/g)) {
      if (/[\u0600-\u06FF]/.test(m[1])) bad.push(f);
    }
  }
  return bad.length === 0;
})(), 'Persian must be converted to <path> outlines — see scripts/fa_svg_text.py');

ok('covers honour reduced motion', (() => {
  // An animation a user cannot switch off is an accessibility failure.
  const t = fs.readFileSync(path.join(ROOT, 'media', 'covers', 'kiln.svg'), 'utf8');
  return /prefers-reduced-motion/.test(t);
})());

ok('project content is 2026', (() => {
  let txt = '';
  for (const d of ['hw', 'sw', 'ai', 'ops', 'web']) {
    const b = document.querySelector(`.domain[data-d="${d}"]`);
    if (b) b.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    txt += $$('.proj-desc').map(e => e.textContent).join(' ') +
           $$('.proj-stack .tag').map(e => e.textContent).join(' ');
    const back = document.querySelector('#domClose'); if (back) back.click();
  }
  // themes that did not exist in the previous generation of the catalogue
  const modern = ['RISC-V', 'CRA', 'SBOM', 'VLM', 'WebGPU', 'eBPF',
                  'Post-Quantum', 'پساکوانتومی', 'Matter', 'TSN'];
  return modern.filter(m => txt.includes(m)).length >= 5;
})());

ok('all SVG covers are well-formed XML', (() => {
  const bad = [];
  for (const f of fs.readdirSync(path.join(ROOT, 'media', 'covers'))) {
    if (!f.endsWith('.svg')) continue;
    const t = fs.readFileSync(path.join(ROOT, 'media', 'covers', f), 'utf8');
    const textNodes = [...t.matchAll(/>([^<>]*)</g)].map(m => m[1]);
    if (textNodes.some(n => /[<>]/.test(n))) bad.push(f);
    if (!t.trimEnd().endsWith('</svg>')) bad.push(f);
  }
  return bad.length === 0;
})());

ok('images have alt', $$('img').every(i => i.hasAttribute('alt')));
ok('images have dimensions', $$('img').every(i => i.hasAttribute('width') && i.hasAttribute('height')));

/* ── srcset targets exist */
let badSet = [];
$$('img[srcset]').forEach(i => {
  i.getAttribute('srcset').split(',').forEach(part => {
    const u = part.trim().split(' ')[0];
    if (!u) return;
    if (!fs.existsSync(path.resolve(PAGE_DIR, u.replace(/^\//, '')))) badSet.push(u);
  });
});
ok('all srcset entries exist', badSet.length === 0, badSet.join(', '));

/* ── interactions */
const fire = (el, type = 'click') => el && el.dispatchEvent(new window.MouseEvent(type, { bubbles: true }));

// theme toggle
const before = document.documentElement.dataset.theme;
fire($('#themeBtn'));
ok('theme toggles', document.documentElement.dataset.theme !== before);
fire($('#themeBtn'));

// language toggle performs an optimistic DOM swap, then navigates to the
// sibling page. jsdom cannot follow a file:// navigation, so we assert the
// swap and that a navigation was attempted toward the right sibling.
let navTarget = null;
window.__navigate = (u) => { navTarget = u; };
fire($('#langBtn'));
await new Promise(r => setTimeout(r, 400));
ok('toggle swaps DOM', document.documentElement.lang === L('en', 'fa'));
ok('toggle targets sibling page', navTarget !== null
   && navTarget.startsWith(L('en/', '../')), String(navTarget));


// The catalogue is now two-level: four domain gateways, projects on demand.
// Most project assertions need a domain opened first.
const openDomain = (id = 'ai') => {
  const b = document.querySelector(`.domain[data-d="${id}"]`);
  if (b) fire(b);
  return $$('.proj').length;
};

// restore the page's own language before continuing
window.__setLocale(LOCALE);
await new Promise(r => setTimeout(r, 350));

// project filter
const n = openDomain('ai');
ok('domain opens its projects', n === 10, `${n} shown`);
ok('domain panel has a close control', !!$('#domClose'));
if ($('#domClose')) $('#domClose').click();

// search
const search = $('#projSearch');
search.value = 'tauri';
search.dispatchEvent(new window.Event('input', { bubbles: true }));
await new Promise(r => setTimeout(r, 250));
const found = $$('.proj').filter(p => !p.classList.contains('gone'));
ok('search spans all domains', found.length >= 1 && found.length < 50, `${found.length} results`);
search.value = '';
search.dispatchEvent(new window.Event('input', { bubbles: true }));
await new Promise(r => setTimeout(r, 250));

// case study sheet
openDomain('sw');
fire($('.proj[data-id="fleetops"]'));
ok('case sheet opens', $('#sheet').classList.contains('on'));
ok('case sheet has content', /Physical-AI Fleet|ناوگان هوش فیزیکی/.test($('#sheet').textContent));
ok('case sheet has stack', /WebGPU/.test($('#sheet').textContent));
ok('case sheet localised', L(/[\u0600-\u06FF]/, /real-time platform|autonomous devices/i).test($('#sheet').textContent));
ok('case sheet 8 sections', ($('#sheet').textContent.match(/0[1-8]/g) || []).length >= 8);
fire($('#sheetX'));
ok('case sheet closes', !$('#sheet').classList.contains('on'));

// story tabs
fire($$('.story-tab')[3]);
ok('story tab switches', $$('.story-panel')[3].classList.contains('on'));
ok('values render', $$('.value').length === 4);

// every category must be reachable through some domain — otherwise skills
// silently disappear from the site
ok('all 18 categories reachable', (() => {
  const seen = new Set();
  for (let i = 0; i < $$('.dom-tab').length; i++) {
    fire($$('.dom-tab')[i]);
    $$('#skillCats .chip').forEach(c => seen.add(c.dataset.c));
  }
  fire($$('.dom-tab')[0]);
  return seen.size === 18;
})(), 'reachable count');

// skills category
fire($$('#skillCats .chip')[1]);
ok('skill category switches', $$('#skillGrid .skill-card').length >= 4);

// testimonials
fire($('#tstNext'));
ok('testimonial advances', $$('#tstDots button')[1].classList.contains('on'));

// command palette
const kd = (key, opts = {}) => window.dispatchEvent(new window.KeyboardEvent('keydown',
  { key, bubbles: true, cancelable: true, ...opts }));
kd('k', { metaKey: true });
ok('cmdk opens', $('#cmdk').classList.contains('on'));
ok('cmdk populated', $$('.cmdk-item').length > 10, `${$$('.cmdk-item').length} items`);
const ci = $('#cmdkInput');
ci.value = L('ناوگان', 'fleet');
ci.dispatchEvent(new window.Event('input', { bubbles: true }));
ok('cmdk searches', $$('.cmdk-item').length >= 1 && /Fleet|ناوگان/i.test($('#cmdkList').textContent));
kd('Escape');
ok('cmdk closes', !$('#cmdk').classList.contains('on'));

// AI assistant
fire($('#aiFab'));
ok('ai panel opens', $('#aiPanel').classList.contains('on'));
await new Promise(r => setTimeout(r, 400));
ok('ai greets', $$('#aiBody .msg').length >= 1);
const sBtn = $$('#aiSugg button')[1];
fire(sBtn);
await new Promise(r => setTimeout(r, 1400));
const msgs = $$('#aiBody .msg');
ok('ai answers', msgs.length >= 3, `${msgs.length} messages`);
ok('ai answer relevant', /React|Next\.js|Node/.test($('#aiBody').textContent));
ok('ai answers in page language', L(/[\u0600-\u06FF]/, /React|stack|projects/i).test($('#aiBody').textContent));
fire($('#aiClose'));

// contact form validation
const form = $('#contactForm');
form.dispatchEvent(new window.Event('submit', { bubbles: true, cancelable: true }));
ok('form blocks empty submit', $$('.field.bad').length >= 3, `${$$('.field.bad').length} bad`);
$('#fName').value = 'Ada Lovelace';
$('#fEmail').value = 'ada@company.com';
$('#fMsg').value = 'I would like to discuss a platform architecture engagement for Q4.';
form.dispatchEvent(new window.Event('submit', { bubbles: true, cancelable: true }));
await new Promise(r => setTimeout(r, 100));
ok('valid form accepted', $$('.field.bad').length === 0);

// honeypot
$('#fWebsite').value = 'spam';
$('#fName').value = ''; 
form.dispatchEvent(new window.Event('submit', { bubbles: true, cancelable: true }));
ok('honeypot blocks bots', $$('.field.bad').length === 0);
$('#fWebsite').value = '';

// The admin panel moved to its own page (/admin/); scripts/test_admin.mjs
// covers it. Here we only assert it is no longer inlined and is reachable.
ok('admin panel not inlined on the portfolio page', !$('#adminGate'));
ok('admin page linked from the footer', (() => {
  const a = [...$$('.foot-col a')].find(x => (x.getAttribute('href') || '').includes('admin'));
  if (!a) return false;
  const rel = a.getAttribute('href');
  return fs.existsSync(path.join(PAGE_DIR, rel, 'index.html'));
})(), 'footer must point at a built admin page');

// konami
['ArrowUp','ArrowUp','ArrowDown','ArrowDown','ArrowLeft','ArrowRight','ArrowLeft','ArrowRight','b','a']
  .forEach(k => kd(k));
ok('konami easter egg', document.body.classList.contains('hire-mode'));

// preloader gone
ok('preloader removed', !$('#preloader'));
// "SALAR HAVIZARI" is one <span> per character in a flex row. Under dir="rtl"
// flex lays items right-to-left and the name painted as "IRAZIVAH RALAS".
// The RTL override must pin the run back to LTR. (Checked in the stylesheet:
// by the time the DOM is asserted the preloader has already been removed.)
ok('preloader name pinned to LTR under rtl',
   /html\[dir='rtl'\]\s*\.pre-name\s*\{[^}]*direction:\s*ltr/.test(html),
   'per-character spans would otherwise reverse on the Persian page');
ok('body marked ready', document.body.dataset.ready === '1');

/* ── a11y basics */
ok('single h1', $$('h1').length === 1, `${$$('h1').length} h1s`);
ok('all buttons labelled', $$('button').every(b =>
  b.textContent.trim() || b.getAttribute('aria-label')));
ok('form inputs labelled', $$('#contactForm input:not([type=hidden]), #contactForm textarea, #contactForm select')
  .every(i => document.querySelector(`label[for="${i.id}"]`)));
ok('external links safe', $$('a[target="_blank"]').every(a =>
  (a.getAttribute('rel') || '').includes('noopener')));
ok('lang attribute', document.documentElement.lang === LOCALE);
ok('direction', document.documentElement.dir === L('rtl', 'ltr'));

/* ── the page renders entirely in its own language ─────────────────────── */
const FA = /[\u0600-\u06FF]/;
const inLang = (t) => (LOCALE === 'fa' ? FA.test(t) : !FA.test(t) && /[A-Za-z]{3}/.test(t));
const langBtn = $('#langBtn');

ok('page: dir', document.documentElement.dir === L('rtl', 'ltr'));
ok('page: lang', document.documentElement.lang === LOCALE);
ok('page: toggle shows current lang', langBtn.textContent.trim() === L('FA', 'EN'));

const txt = (sel) => $$(sel).map(e => e.textContent).join(' ');
ok('page: nav', inLang(txt('.nav-link')));
ok('page: hero headline', inLang($('#heroTitle').textContent));
ok('page: hero lede', inLang($('#heroLede').textContent));
ok('page: hero buttons', inLang($('.hero-actions').textContent));
ok('page: availability badge', inLang($('#availBadge').textContent));
ok('page: roles', inLang(txt('#roleTrack b')));
ok('page: stat labels', inLang(txt('#heroStats .l')));
ok('page: about tabs', inLang(txt('.story-tab')));
ok('page: about body', inLang($$('.story-panel')[0].textContent));
ok('page: journey', inLang(txt('.jnode')));
ok('page: skill categories', inLang(txt('#skillCats .chip')));
ok('page: skill domains', inLang(txt('.dom-tab')));
ok('page: skill notes', inLang(txt('#skillGrid .small')));
ok('page: experience', inLang(txt('.xp-card')));
ok('page: hybrid core', inLang(txt('.hyb h3') + ' ' + txt('.hyb p')));
ok('page: leadership', inLang(txt('.lead h3') + ' ' + txt('.lead p')));
openDomain('ai');
ok('page: project descriptions', inLang(txt('.proj-desc')));
ok('page: project categories', inLang(txt('.proj-cat')));
if ($('#domClose')) $('#domClose').click();
ok('page: blog', inLang($('#blogGrid').textContent));
ok('page: services', inLang($('#svcGrid').textContent));
ok('page: testimonials', inLang(txt('.tst-quote')));
ok('page: github activity', inLang($('#ghActivity').textContent));
ok('page: contact labels', inLang(txt('#contactForm label')));
ok('page: form placeholder', inLang($('#fMsg').getAttribute('placeholder') || ''));
ok('page: budget options', inLang($('#fBudget').textContent));
ok('page: footer', inLang($('.foot-cta').textContent));
ok('page: section eyebrows', inLang(txt('.eyebrow b')));

// Every section <h2> individually. The previous language check sampled a few
// elements and missed three headings that were rendering Persian on /en for
// weeks: the translation map in build_site.py had drifted from the markup.
ok('page: every section heading localised', (() => {
  const bad = [];
  document.querySelectorAll('.section-head h2').forEach(h => {
    const t = h.textContent.trim();
    if (!t) return;
    const persian = /[\u0600-\u06FF]/.test(t);
    if (LOCALE === 'en' ? persian : !persian) bad.push(t.slice(0, 34));
  });
  if (bad.length) console.log('    untranslated:', bad.join(' | '));
  return bad.length === 0;
})(), 'a heading rendering in the wrong language');

ok('page: 50 projects across domains', (() => {
  let t = 0;
  for (const d of ['hw','sw','ai','ops','web']) { t += openDomain(d); if ($('#domClose')) $('#domClose').click(); }
  return t === 50;
})());
ok('page: 4 testimonials', $$('.tst-slide').length === 4);
ok('page: skill cards render', $$('#skillGrid .skill-card').length >= 6);
ok('page: heatmap intact', $$('#heat i').length === 371);

// case study in the page language
openDomain('ai');
fire($('.proj[data-id="defectvision"]'));
ok('page: case opens', $('#sheet').classList.contains('on'));
ok('page: case subtitle', inLang($('.cs-sub')?.textContent || ''));
ok('page: case section labels', inLang(txt('.cs-sec h3')));
ok('page: case has facts', $$('.cs-fact').length >= 1);

// Case studies were placeholder text for weeks. Assert real prose, and assert
// it is per-project: identical copy across projects is the failure mode a
// simple "not empty" check would miss.
ok('case studies contain no placeholders', !/【/.test(html),
   'unfilled 【...】 markers are shipping to readers');

ok('case-study prose is per-project', (() => {
  const seen = new Map();
  for (const [dom, ids] of [['hw', ['kiln', 'vibe', 'gateway']],
                            ['ai', ['defectvision', 'predmaint']],
                            ['web', ['atelier', 'kinetik']]]) {
    openDomain(dom);
    for (const id of ids) {
      const card = $(`.proj[data-id="${id}"]`);
      if (!card) continue;
      fire(card);
      const challenge = $('.cs-sec p')?.textContent.trim() || '';
      const arch = $('.cs-arch')?.textContent.trim() || '';
      if (challenge.length < 120 || arch.length < 80) return false;
      if (seen.has(challenge)) return false;      // duplicated across projects
      seen.set(challenge, id);
      fire($('#sheetX'));
    }
    if ($('#domClose')) $('#domClose').click();
  }
  return seen.size >= 6;
})(), 'each project needs its own challenge text and architecture diagram');
fire($('#sheetX'));

// assistant answers in the page language
fire($('#aiFab'));
await new Promise(r => setTimeout(r, 400));
ok('page: ai greeting', inLang($('#aiBody').textContent));
fire($$('#aiSugg button')[1]);
await new Promise(r => setTimeout(r, 1500));
ok('page: ai answer', inLang($$('#aiBody .msg.ai')[1]?.textContent || ''));
fire($('#aiClose'));

// Palette in the page language. The language-switch row deliberately shows the
// OTHER language's endonym ("تغییر به فارسی" / "Switch to English") so speakers
// recognise it — exclude that one row from the language check.
kd('k', { metaKey: true });
const paletteText = $$('.cmdk-item')
  .filter(el => !/act:lang/.test(el.outerHTML) && !/فارسی|Persian/.test(el.textContent))
  .map(el => el.textContent).join(' ');
ok('page: palette localised', inLang(paletteText));
ok('page: palette offers other language', /فارسی|Persian|English/.test($('#cmdkList').textContent));
kd('Escape');

// gateways localised and functional
ok('page: gateways localised', inLang($$('.domain h3').map(c => c.textContent).join(' ')));
ok('page: gateway descriptions localised', inLang($$('.domain > .dom-layer > p').map(c => c.textContent).join(' ')));
ok('page: gateway opens', openDomain('hw') === 10);
if ($('#domClose')) $('#domClose').click();

// admin localisation is asserted in scripts/test_admin.mjs

/* ── the served document is already correct, before any JS runs ─────────── */
const doc = html.split('<script>')[0];
ok('HTML ships correct lang', new RegExp(`<html[^>]+lang="${LOCALE}"`).test(html));
ok('HTML ships correct dir', new RegExp(`<html[^>]+dir="${L('rtl', 'ltr')}"`).test(html));
ok('title localised', L(/<title>[^<]*[\u0600-\u06FF]/, /<title>Salar Havizari/).test(html));
// Assert the language of the description, not its exact wording — pinning the
// copy here meant every rewrite broke the test for no real reason.
ok('meta description localised', (() => {
  const m = html.match(/<meta name="description" content="([^"]+)"/);
  if (!m) return false;
  const hasPersian = /[\u0600-\u06FF]/.test(m[1]);
  return LOCALE === 'fa' ? hasPersian : !hasPersian && m[1].length > 80;
})());
ok('og:title localised',
   L(/og:title" content="[^"]*[\u0600-\u06FF]/, /og:title" content="Salar Havizari/).test(html));
ok('og:locale correct', new RegExp(`og:locale" content="${L('fa_IR', 'en_US')}"`).test(html));
ok('og:image matches locale',
   L(/og:image" content="[^"]*og-image-fa\.jpg/, /og:image" content="[^"]*\/og-image\.jpg/).test(html));
ok('canonical is self',
   new RegExp(`canonical" href="https://salarhavizari\\.com/${LOCALE === 'en' ? 'en' : ''}"`).test(html));
ok('JSON-LD name localised', L(/"name": "سالار حویزری"/, /"name": "Salar Havizari"/).test(html));
ok('JSON-LD inLanguage order',
   new RegExp(`"inLanguage": \\["${LOCALE}"`).test(html));
ok('preloader localised', L(/در حال آماده‌سازی/, /Initialising/).test(html));
ok('skip link localised', L(/رفتن به محتوای اصلی/, /Skip to main content/).test(html));
ok('Vazirmatn available', /family=Vazirmatn/.test(html));

// reciprocal hreflang on BOTH pages — the core of a real bilingual site
ok('hreflang fa present', /hreflang="fa" href="https:\/\/salarhavizari\.com\/"/.test(html));
ok('hreflang en present', /hreflang="en" href="https:\/\/salarhavizari\.com\/en"/.test(html));
ok('hreflang x-default → fa', /hreflang="x-default" href="https:\/\/salarhavizari\.com\/"/.test(html));

// no mixed-language leakage in the visible document
ok('no language leak in document', LOCALE === 'fa'
   ? /[\u0600-\u06FF]/.test(doc)
   : !/ساختن تجربه‌های|گفتگو کنیم|نمونه‌کارها/.test(doc));

// the sibling page must exist — hreflang must never be a broken promise
const sibling = LOCALE === 'fa'
  ? path.join(ROOT, 'en', 'index.html')
  : path.join(ROOT, 'index.html');
ok('sibling page exists on disk', fs.existsSync(sibling));
ok('sitemap lists both pages', (() => {
  const sm = path.join(ROOT, 'sitemap.xml');
  if (!fs.existsSync(sm)) return false;
  const x = fs.readFileSync(sm, 'utf8');
  return x.includes('<loc>https://salarhavizari.com/</loc>')
      && x.includes('<loc>https://salarhavizari.com/en</loc>');
})());

/* ── no runtime errors */
ok('no runtime errors', errors.length === 0, errors.slice(0, 5).join(' | '));

/* ── report */
const pass = results.filter(r => r.pass).length;
const fail = results.filter(r => !r.pass);
console.log(`\n${'─'.repeat(62)}`);
console.log(`  page: ${LOCALE === 'fa' ? 'index.html (fa)' : 'en/index.html (en)'}`);
results.forEach(r => {
  if (!r.pass) console.log(`  ✗ ${r.name}${r.extra ? '  → ' + r.extra : ''}`);
});
console.log(`${'─'.repeat(62)}`);
console.log(`  ${pass}/${results.length} checks passed`);
dom.window.close();               // stop timers so node can exit
if (fail.length) { console.log(`  ${fail.length} FAILED\n`); process.exit(1); }
console.log('  ALL GREEN\n');
process.exit(0);
