/**
 * Integration test for the standalone admin page (/admin/ and /en/admin/).
 *
 * This page shares one JavaScript bundle with the portfolio but contains only
 * a fraction of its DOM. The failure mode that motivated these tests: a single
 * unguarded element lookup throws, the rest of the bundle never runs, and the
 * page looks fine while nothing works. So the first assertion here is simply
 * "no errors were thrown".
 *
 * Run:  node scripts/test_admin.mjs      (fa)
 *       node scripts/test_admin.mjs en   (en)
 */
import { JSDOM, VirtualConsole } from 'jsdom';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '..');

const LOCALE = (process.argv[2] === 'en') ? 'en' : 'fa';
const file = LOCALE === 'en'
  ? path.join(ROOT, 'en', 'admin', 'index.html')
  : path.join(ROOT, 'admin', 'index.html');
const PAGE_DIR = path.dirname(file);
const html = fs.readFileSync(file, 'utf8');
const L = (fa, en) => (LOCALE === 'fa' ? fa : en);

const errors = [];
const vc = new VirtualConsole();
vc.on('jsdomError', e => {
  // Canvas is not implemented in jsdom; that is expected and harmless here.
  if (/getContext|not implemented/i.test(e.message)) return;
  errors.push(e.message);
});

const stubCtx = new Proxy({}, { get: () => () => stubCtx });

const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  pretendToBeVisual: true,
  url: `https://hvprofile.loc.cc/${LOCALE === 'en' ? 'en/' : ''}admin/`,
  virtualConsole: vc,
  // Same browser-API shims as test_site.mjs: jsdom implements none of these
  // and the bundle uses all of them.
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
    w.print = () => {};
  },
});
const { window } = dom;
const document = window.document;
const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
const fire = el => el && el.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));

let pass = 0, fail = 0;
const ok = (name, cond, detail = '') => {
  if (cond) { pass++; }
  else { fail++; console.log(`  \u2717 ${name}${detail ? '  \u2192 ' + detail : ''}`); }
};

await new Promise(r => setTimeout(r, 1500));

console.log('\n' + '\u2500'.repeat(62));
console.log(`  page: ${path.relative(ROOT, file)} (${LOCALE})`);
console.log('\u2500'.repeat(62));

/* ── the bundle must run cleanly ─────────────────────────────────────────── */
ok('no script errors', errors.length === 0, errors.slice(0, 3).join(' | '));

/* ── document shell ─────────────────────────────────────────────────────── */
ok('correct lang', new RegExp(`<html[^>]+lang="${LOCALE}"`).test(html));
ok('correct dir', new RegExp(`<html[^>]+dir="${L('rtl', 'ltr')}"`).test(html));
ok('is noindex', /name="robots"[^>]*content="noindex/.test(html),
   'a demo control panel must not be indexed');
ok('canonical points at itself',
   new RegExp(`rel="canonical" href="[^"]*/${LOCALE === 'en' ? 'en/' : ''}admin/"`).test(html));
ok('title localised', L(/[\u0600-\u06FF]/, /Engine Room/).test(
   html.match(/<title>([^<]*)<\/title>/)?.[1] || ''));
ok('not in sitemap', !fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8').includes('/admin'));

/* ── navigation back to the portfolio ───────────────────────────────────── */
ok('back link present', !!$('.nav-back'));
ok('back link resolves', (() => {
  const href = $('.nav-back')?.getAttribute('href');
  return href && fs.existsSync(path.resolve(PAGE_DIR, href, 'index.html'));
})());
ok('breadcrumb present', !!$('.crumbs') && $$('.crumbs a').length >= 1);
ok('language toggle present', !!$('#langBtn'));
ok('alternate locale exists', (() => {
  const alt = window.__ALT_URL__;
  if (!alt) return false;
  return fs.existsSync(path.resolve(PAGE_DIR, alt, 'index.html'));
})(), `__ALT_URL__=${window.__ALT_URL__}`);

/* ── the panel itself ───────────────────────────────────────────────────── */
ok('gate shown before login', !!$('#adminGate'));
ok('shell hidden before login', $('#adminShell').classList.contains('hidden'));

fire($('#adminLogin'));
await new Promise(r => setTimeout(r, 900));

ok('unlocks on sign-in', !$('#adminShell').classList.contains('hidden'));
ok('sidebar renders 6 views', $$('#adminNav button').length === 6,
   `${$$('#adminNav button').length}`);
ok('dashboard KPIs render', $$('.kpi').length === 5, `${$$('.kpi').length}`);
ok('traffic chart renders', !!$('#adminChart'));

// every view must produce content, not just the first
const views = $$('#adminNav button');
let rendered = 0;
for (const v of views) {
  fire(v);
  await new Promise(r => setTimeout(r, 60));
  if (($('#adminMain')?.textContent || '').trim().length > 40) rendered++;
}
ok('every view renders content', rendered === views.length, `${rendered}/${views.length}`);

fire($$('#adminNav button')[1]);
await new Promise(r => setTimeout(r, 80));
ok('projects view lists real projects',
   /Personal portfolio website|وب‌سایت شخصی و نمونه‌کار|Tabriz Metro|مترو تبریز/.test($('#adminMain').textContent));

fire($('#adminOut'));
await new Promise(r => setTimeout(r, 300));
ok('signs out', $('#adminShell').classList.contains('hidden'));

/* ── localisation of the panel chrome ───────────────────────────────────── */
const inLang = t => (LOCALE === 'fa'
  ? /[\u0600-\u06FF]/.test(t)
  : !/[\u0600-\u06FF]/.test(t));
ok('heading localised', inLang($('#admTitle').textContent));
ok('breadcrumb localised', inLang($('.crumbs').textContent));
fire($('#adminLogin'));
await new Promise(r => setTimeout(r, 700));
ok('sidebar localised', inLang($('#adminNav').textContent));
ok('dashboard localised', inLang($('#adminMain').textContent));

/* ── assets ─────────────────────────────────────────────────────────────── */
ok('all images resolve', (() => {
  const missing = $$('img[src]')
    .map(i => i.getAttribute('src'))
    .filter(s => s && !s.startsWith('data:'))
    .filter(s => !fs.existsSync(path.resolve(PAGE_DIR, s)));
  return missing.length === 0;
})());

console.log('\u2500'.repeat(62));
console.log(`  ${pass}/${pass + fail} checks passed`);
console.log(fail === 0 ? '  ALL GREEN\n' : `  ${fail} FAILED\n`);
process.exit(fail === 0 ? 0 : 1);
