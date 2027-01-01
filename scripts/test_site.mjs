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
  url: LOCALE === 'en' ? 'https://hvprofile.loc.cc/en' : 'https://hvprofile.loc.cc/',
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
ok('title set', L(/سالار حاویزری/, /Salar Havizari/).test(document.title));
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

ok('primary nav links rendered', $$('.nav-links > .nav-link').length === 5, `got ${$$('.nav-links > .nav-link').length}`);
ok('nav "more" dropdown holds 5 sections', $$('#navLinks .nav-drop-link').length === 5, `got ${$$('#navLinks .nav-drop-link').length}`);
ok('all 10 section links reachable from the header', $$('#navLinks a[href]').length === 10);
ok('drawer rendered', $$('#drawer a').length >= 10);
ok('roles rendered', $$('#roleTrack b').length === 4);
ok('marquee rendered', $$('#marquee span').length >= 30);
ok('story tabs', $$('.story-tab').length === 4);
ok('story panels', $$('.story-panel').length === 4);
ok('about facts strip', $$('#aboutFacts .fact').length === 4, `${$$('#aboutFacts .fact').length}`);
ok('journey nodes', $$('.jnode').length === 8, `${$$('.jnode').length}`);
ok('journey cards have tags', $$('.jnode .j-tags .tag').length >= 16);
ok('journey has markers', $$('.jnode .j-marker svg').length === 8);
ok('skill domains', $$('.dom-tab').length === 4, `${$$('.dom-tab').length}`);
ok('skill categories in domain', $$('#skillCats .chip').length === 5, `${$$('#skillCats .chip').length}`);
ok('skill cards', $$('#skillGrid .skill-card').length === 9, `${$$('#skillGrid .skill-card').length}`);
ok('experience cards', $$('.xp').length === 8, `${$$('.xp').length}`);
ok('experience route stops', $$('#xpRoute .xp-stop').length === 8, `${$$('#xpRoute .xp-stop').length}`);
ok('hybrid cards', $$('.hyb').length === 4, `${$$('.hyb').length}`);
ok('product core hub', $$('#corePills li').length === 5 && $('#coreTitle').textContent.trim().length > 0);
ok('product core layer lists', $$('#hybrid .hyb-inside li').length >= 20, `${$$('#hybrid .hyb-inside li').length}`);
ok('leadership rows', $$('.lead').length === 6, `${$$('.lead').length}`);
ok('leadership step rail', $$('#leadFlow .lead-step').length === 6, `${$$('#leadFlow .lead-step').length}`);
ok('leadership deliverables', $$('#leadList .lead-out li').length >= 18, `${$$('#leadList .lead-out li').length}`);
ok('leadership has tags', $$('.lead-tags .tag').length >= 20);
ok('hybrid has tags', $$('.hyb-tags .tag').length >= 12);
ok('domain gateways', $$('.domain').length === 3, `${$$('.domain').length}`);
ok('projects collapsed by default', $$('.proj').length === 0, `${$$('.proj').length} showing`);
ok('gateways show project counts', $$('.dom-count b').length === 3);
ok('all 10 real projects reachable', (() => {
  const seen = new Set();
  for (const d of ['web', 'mobile', 'robotics']) {
    const b = document.querySelector(`.domain[data-d="${d}"]`);
    if (!b) return false;
    b.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    $$('.proj').forEach(p => seen.add(p.dataset.id));
    const back = $('#domClose'); if (back) back.click();
  }
  return seen.size === 10;
})(), 'reachable project count');
ok('every project has a real cover', (() => {
  const bad = [];
  for (const d of ['web', 'mobile', 'robotics']) {
    const b = document.querySelector(`.domain[data-d="${d}"]`);
    b.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    $$('.proj').forEach(p => { if (!p.querySelector('.proj-media img')) bad.push(p.dataset.id); });
    const back = $('#domClose'); if (back) back.click();
  }
  return bad.length === 0;
})(), 'project cover missing');
ok('public projects link to their source', (() => {
  document.querySelector('.domain[data-d="web"]').dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
  const n = $$('.proj .proj-link[target="_blank"]').length;
  const back = $('#domClose'); if (back) back.click();
  return n === 3;
})());
ok('confidential work note present', /[\u0600-\u06FF]|confidential/i.test($('#projConf')?.textContent || ''));
ok('github profile link', $$('#ghStats a').length === 1);
ok('github repos', $$('#ghRepos .repo').length === 6, `${$$('#ghRepos .repo').length}`);
ok('github status pill present', /online|offline|آنلاین|آفلاین/i.test($('#ghStatus')?.textContent || ''));
ok('tool directory renders groups inside skills', $$('#skills #toolDir .tool-group').length === 3);
ok('skills carry brand logos', $$('#skillGrid .sk-logo').length >= 6, `${$$('#skillGrid .sk-logo').length}`);
ok('skill logo files exist', (() => {
  const bad = [];
  $$('#skillGrid .sk-logo, #toolDir .tool-logo').forEach(el => {
    const m = (el.getAttribute('style') || '').match(/url\('([^']+)'\)/);
    if (!m) return bad.push('no url');
    const p = path.resolve(PAGE_DIR, m[1].replace(/^\//, ''));
    if (!fs.existsSync(p)) bad.push(m[1]);
  });
  return bad.length === 0;
})(), 'logo masks must point at real SVG files on disk');
ok('tool chips carry logos', $$('#toolDir .tool-logo').length >= 20, `${$$('#toolDir .tool-logo').length}`);
ok('blog posts', $$('#blogGrid .post').length === 6);
ok('blog cards are readable', $$('#blogGrid .post .post-more').length === 6);
ok('blog note opens in the sheet', (() => {
  const post = $('#blogGrid .post[data-post="0"]');
  post.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
  const on = $('#sheet').classList.contains('on');
  const text = $('#sheet .post-body')?.textContent || '';
  const title = $('#sheet h2')?.textContent || '';
  if ($('#sheetX')) $('#sheetX').click();
  return on && text.trim().length > 200 && title.trim().length > 5 && !$('#sheet').classList.contains('on');
})());
ok('services', $$('#svcGrid .svc').length === 13, `${$$('#svcGrid .svc').length}`);
ok('faq items', $$('#faqGrid > .faq-item').length === 5, `${$$('#faqGrid > .faq-item').length}`);
ok('faq heading', ($('#faqTitle')?.textContent || '').trim().length > 0);
ok('faq is an accordion with the first item open', (() => {
  const items = $$('#faqGrid .faq-item');
  return items.length === 5 && items[0].classList.contains('open') &&
    items[0].querySelector('.faq-q').getAttribute('aria-expanded') === 'true' &&
    items.slice(1).every(i => i.querySelector('.faq-q').getAttribute('aria-expanded') === 'false');
})());
ok('faq toggles open one item at a time', (() => {
  const items = $$('#faqGrid .faq-item');
  items[1].querySelector('.faq-q').click();
  const opened = items[1].classList.contains('open') && !items[0].classList.contains('open') &&
    items[1].querySelector('.faq-q').getAttribute('aria-expanded') === 'true';
  items[0].querySelector('.faq-q').click();
  return opened && items[0].classList.contains('open');
})());
ok('service price bands shown on every service card', (() => {
  document.querySelector('#svcFilter .svc-chip[data-g="all"]').click();
  return $$('#svcGrid .svc-price').length === 12;
})(), `${$$('#svcGrid .svc-price').length}`);
ok('pricing guide band renders four ranges', $$('#svcPricing .svc-price-card').length === 4, `${$$('#svcPricing .svc-price-card').length}`);
ok('service filter chips', $$('#svcFilter .svc-chip').length === 6, `${$$('#svcFilter .svc-chip').length}`);
ok('services carry a group label', $$('#svcGrid .svc-g').length === 12, `${$$('#svcGrid .svc-g').length}`);
ok('service filter works', (() => {
  const chips = $$('#svcFilter .svc-chip');
  const b = chips.find(c => c.dataset.g === 'ai');
  if (!b) return false;
  b.click();
  const n = $$('#svcGrid .svc').length;
  chips[0].click();
  return n === 3 && $$('#svcGrid .svc').length === 13;
})(), 'ai filter should show 2 services + CTA, then back to 13');
ok('testimonials are empty, not invented', $$('.tst-slide').length === 1 && $$('.tst-empty').length === 1);
ok('testimonial empty steps', $$('#voices .tst-step').length === 3, `${$$('#voices .tst-step').length}`);
ok('testimonial dots hidden', $$('#tstDots button').length === 0);
ok('no booking slots', !$('#slots'));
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

// Reserved slots must not point at missing covers. They show a labelled
// placeholder instead of a broken image.
ok('placeholder slots have no broken image', (() => {
  const b = document.querySelector('.domain[data-d="web"]');
  if (b) b.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
  const bad = $$('.proj--ph').filter(p => p.querySelector('.proj-media img')).length;
  const hasNote = $$('.proj--ph .proj-ph-note').length === $$('.proj--ph').length;
  const back = $('#domClose'); if (back) back.click();
  return bad === 0 && hasNote;
})());

// A cover that fails to decode should degrade to a labelled placeholder,
// never to a black rectangle the reader reads as a broken page.
ok('covers declare a failure fallback',
   /img-failed/.test(html), 'onerror handler + .img-failed style must both ship');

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

ok('no project claims an unverified case study', (() => {
  const b = document.querySelector('.domain[data-d="android"]');
  if (b) b.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
  const bad = $$('.proj[role="button"], .proj[data-cursor]').length;
  const back = document.querySelector('#domClose'); if (back) back.click();
  return bad === 0 && !/\u3010/.test(html);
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


// The catalogue is now two-level: two category gateways, slots on demand.
// Most project assertions need a domain opened first.
const openDomain = (id = 'web') => {
  const b = document.querySelector(`.domain[data-d="${id}"]`);
  if (b) fire(b);
  return $$('.proj').length;
};

// restore the page's own language before continuing
window.__setLocale(LOCALE);
await new Promise(r => setTimeout(r, 350));

// project filter
const n = openDomain('web');
ok('domain opens its projects', n === 3, `${n} shown`);
ok('domain panel has a close control', !!$('#domClose'));
if ($('#domClose')) $('#domClose').click();

// search
const search = $('#projSearch');
search.value = L('مترو', 'metro');
search.dispatchEvent(new window.Event('input', { bubbles: true }));
await new Promise(r => setTimeout(r, 250));
const found = $$('.proj').filter(p => !p.classList.contains('gone'));
ok('search spans all domains', found.length === 3, `${found.length} results`);
search.value = '';
search.dispatchEvent(new window.Event('input', { bubbles: true }));
await new Promise(r => setTimeout(r, 250));

// real projects without a case study do not open an empty sheet
openDomain('web');
fire($('.proj[data-id="web-portfolio"]'));
ok('project without a case study opens no sheet', !$('#sheet').classList.contains('on'));
if ($('#domClose')) $('#domClose').click();

// nav "More" dropdown opens and closes
const moreBtn = $('.nav-more-btn');
fire(moreBtn);
ok('nav dropdown opens', $('.nav-more').classList.contains('open') && moreBtn.getAttribute('aria-expanded') === 'true');
fire(moreBtn);
ok('nav dropdown closes', !$('.nav-more').classList.contains('open') && moreBtn.getAttribute('aria-expanded') === 'false');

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

// testimonials: an honest empty state, with no invented quotes
ok('testimonials empty state shown', /[\u0600-\u06FF]|reference/i.test($('.tst-empty')?.textContent || ''));
ok('testimonial arrows hidden when empty', !$('#tstNext') || $('.tst-nav').hidden);

// command palette
const kd = (key, opts = {}) => window.dispatchEvent(new window.KeyboardEvent('keydown',
  { key, bubbles: true, cancelable: true, ...opts }));
kd('k', { metaKey: true });
ok('cmdk opens', $('#cmdk').classList.contains('on'));
ok('cmdk populated', $$('.cmdk-item').length > 10, `${$$('.cmdk-item').length} items`);
const ci = $('#cmdkInput');
ci.value = L('مترو', 'metro');
ci.dispatchEvent(new window.Event('input', { bubbles: true }));
ok('cmdk searches', $$('.cmdk-item').length >= 1 && /Metro|مترو/i.test($('#cmdkList').textContent));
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
ok('page: about tabs', inLang(txt('.story-tab')));
ok('page: about body', inLang($$('.story-panel')[0].textContent));
ok('page: journey', inLang(txt('.jnode')));
ok('page: skill categories', inLang(txt('#skillCats .chip')));
ok('page: skill domains', inLang(txt('.dom-tab')));
ok('page: skill notes', inLang(txt('#skillGrid .small')));
ok('page: experience', inLang(txt('.xp-card')));
ok('page: hybrid core', inLang(txt('.hyb h3') + ' ' + txt('.hyb p')));
ok('page: leadership', inLang(txt('.lead h3') + ' ' + txt('.lead p')));
openDomain('web');
ok('page: project descriptions', inLang(txt('.proj-desc')));
ok('page: project titles', inLang(txt('.proj h3')));
ok('page: project action links', inLang(txt('.proj-link')));
if ($('#domClose')) $('#domClose').click();
ok('page: blog', inLang($('#blogGrid').textContent));
ok('page: services', inLang($('#svcGrid').textContent));
ok('page: testimonials', inLang($('.tst-empty').textContent));
ok('page: github repos', inLang($('#ghRepos').textContent));
ok('page: tool directory', inLang($('#toolDir').textContent));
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

ok('page: 10 real projects across three domains', (() => {
  let t = 0;
  for (const d of ['web','mobile','robotics']) { t += openDomain(d); if ($('#domClose')) $('#domClose').click(); }
  return t === 10;
})());
ok('page: pricing band', inLang(txt('#svcPricing')));
ok('page: faq accordion', inLang(txt('#faqGrid')));
ok('page: project links have locale text', inLang(txt('.proj-conf')));
ok('page: testimonials empty', $$('.tst-slide').length === 1 && $$('.tst-empty').length === 1);
ok('page: skill cards render', $$('#skillGrid .skill-card').length >= 6);
ok('page: github lives only on the profile', $$('#ghStats a[href*="github.com/saliqeek"]').length === 1);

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
ok('page: gateway opens', openDomain('web') === 3);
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
   new RegExp(`canonical" href="https://hvprofile\\.loc\\.cc/${LOCALE === 'en' ? 'en' : ''}"`).test(html));
ok('JSON-LD name localised', L(/"name": "سالار حاویزری"/, /"name": "Salar Havizari"/).test(html));
ok('JSON-LD inLanguage order',
   new RegExp(`"inLanguage": \\["${LOCALE}"`).test(html));
ok('preloader localised', L(/در حال آماده‌سازی/, /Initialising/).test(html));
ok('skip link localised', L(/رفتن به محتوای اصلی/, /Skip to main content/).test(html));
ok('Vazirmatn available', /family=Vazirmatn/.test(html));

// reciprocal hreflang on BOTH pages — the core of a real bilingual site
ok('hreflang fa present', /hreflang="fa" href="https:\/\/hvprofile\.loc\.cc\/"/.test(html));
ok('hreflang en present', /hreflang="en" href="https:\/\/hvprofile\.loc\.cc\/en"/.test(html));
ok('hreflang x-default → fa', /hreflang="x-default" href="https:\/\/hvprofile\.loc\.cc\/"/.test(html));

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
  return x.includes('<loc>https://hvprofile.loc.cc/</loc>')
      && x.includes('<loc>https://hvprofile.loc.cc/en</loc>');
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
