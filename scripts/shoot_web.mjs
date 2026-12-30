/* Visual check of the five-gateway work section + the web domain panel. */
import { chromium } from 'playwright';
import fs from 'node:fs';

const BASE = process.env.BASE || 'http://127.0.0.1:8099';
const out = 'shots';
fs.mkdirSync(out, { recursive: true });

const b = await chromium.launch();

async function shoot(name, url, w, h, fn) {
  const p = await b.newPage({ viewport: { width: w, height: h } });
  await p.goto(url, { waitUntil: 'networkidle' });
  // the preloader owns the viewport for ~2s; shooting before it clears
  // captures the loading screen instead of the page
  await p.waitForFunction(() => !document.querySelector('#preloader'), { timeout: 15000 })
        .catch(() => {});
  await p.waitForTimeout(900);
  if (fn) await fn(p);
  await p.screenshot({ path: `${out}/${name}.png` });
  const r = await p.evaluate(() => {
    const cards = [...document.querySelectorAll('.domain')].map(c => {
      const b = c.getBoundingClientRect();
      return { d: c.dataset.d, x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height) };
    });
    const projs = [...document.querySelectorAll('.proj')].length;
    const overflow = document.documentElement.scrollWidth > window.innerWidth + 1;
    return { cards, projs, overflow, sw: document.documentElement.scrollWidth, vw: window.innerWidth };
  });
  console.log(name, JSON.stringify(r));
  await p.close();
}

/* scrollIntoView() left the page at y=0 (smooth-scroll + reveal observers),
   so scroll explicitly and wait for the card to actually be on screen. */
const gotoWork = async p => {
  await p.evaluate(() => {
    const y = document.querySelector('#projFilters').getBoundingClientRect().top + window.scrollY;
    window.scrollTo({ top: y - 90, behavior: 'instant' });
  });
  await p.waitForTimeout(1200);
  await p.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))));
};

await shoot('web-gateways-desktop', BASE + '/', 1440, 1100, gotoWork);
await shoot('web-panel-desktop', BASE + '/', 1440, 1400, async p => {
  await gotoWork(p);
  await p.click('.domain[data-d="web"]');
  await p.waitForTimeout(900);
  await p.evaluate(() => {
    const y = document.querySelector('.dom-panel').getBoundingClientRect().top + window.scrollY;
    window.scrollTo({ top: y - 60, behavior: 'instant' });
  });
  await p.waitForTimeout(900);
});
await shoot('web-gateways-mobile', BASE + '/', 400, 900, gotoWork);
await shoot('web-gateways-en', BASE + '/en/', 1440, 1100, gotoWork);

await b.close();
