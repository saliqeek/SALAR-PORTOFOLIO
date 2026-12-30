/**
 * Build the static output folder for Cloudflare Pages.
 *
 * The site is already built (index.html, en/index.html, admin, media).
 * This script copies only the files the site needs into ./dist and adds
 * the Cloudflare headers file (_headers). It does not change any page.
 *
 *   node scripts/build_cloudflare.mjs
 */
import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1')), '..');
const OUT = path.join(ROOT, 'dist');

const ITEMS = [
  'index.html',
  'en',
  'admin',
  'media',
  'og-image.jpg',
  'og-image-fa.jpg',
  'sitemap.xml',
];

fs.rmSync(OUT, { recursive: true, force: true });
fs.mkdirSync(OUT, { recursive: true });

for (const item of ITEMS) {
  const src = path.join(ROOT, item);
  if (!fs.existsSync(src)) {
    console.error(`[build_cloudflare] Missing required file: ${item}`);
    process.exit(1);
  }
  fs.cpSync(src, path.join(OUT, item), { recursive: true });
}

// robots.txt lives in public/ in the source tree.
const robots = path.join(ROOT, 'public', 'robots.txt');
if (fs.existsSync(robots)) fs.copyFileSync(robots, path.join(OUT, 'robots.txt'));

// Cloudflare Pages reads _headers from the output directory.
const headers = path.join(ROOT, '_headers');
if (fs.existsSync(headers)) fs.copyFileSync(headers, path.join(OUT, '_headers'));

console.log('[build_cloudflare] dist/ is ready for Cloudflare Pages.');
