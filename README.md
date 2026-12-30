<div align="center">

# The Dev Portfolio

**A bilingual, zero-dependency developer portfolio that ships as two real pages.**

Persian and English are separate documents at separate URLs — each one correct
before a single line of JavaScript runs.

[![Checks](https://img.shields.io/badge/checks-316%20passing-22c55e?style=flat-square)](#testing)
[![Runtime deps](https://img.shields.io/badge/runtime%20deps-0-4c8dff?style=flat-square)](#why-no-framework)
[![Page weight](https://img.shields.io/badge/page-355%20KB-8b5cf6?style=flat-square)](#performance)
[![i18n](https://img.shields.io/badge/i18n-FA%20%C2%B7%20EN%20%C2%B7%20RTL-f5a524?style=flat-square)](#bilingual-architecture)
[![License](https://img.shields.io/badge/license-MIT-64748b?style=flat-square)](#license)

</div>

---

## What this is

A portfolio built as a product, not a template. One HTML file per language, no
build step at runtime, no React on the client — but with a full Next.js 15 +
Prisma + NextAuth backend architecture included for when you want the CMS.

```bash
git clone https://github.com/salarhavizari/the-dev-portfolio
cd the-dev-portfolio
npm run serve      # → localhost:8000 (فارسی) · localhost:8000/en (English)
```

That's it. No `npm install` needed to see it.

> ⚠️ **Serve it — don't double-click `index.html`.** Under the `file://`
> protocol lazy image loading and cross-document SVG behave differently across
> browsers, so covers can appear blank while the rest of the page looks fine.
> The page detects this and shows a banner telling you to run the server.

---

## Contents

- [Highlights](#highlights) · [Bilingual architecture](#bilingual-architecture) · [Performance](#performance)
- [Project structure](#project-structure) · [Editing content](#editing-content) · [Testing](#testing)
- [Full stack setup](#full-stack-setup) · [Deployment](#deployment) · [Design system](#design-system)

---

## Highlights

| | |
|---|---|
| 🌍 **Two real pages** | `/` (فارسی, RTL) and `/en` — reciprocal `hreflang`, per-locale metadata, own OG card |
| ⚡ **Zero runtime deps** | No React, no jQuery, no UI kit in the shipped page. CSS and JS inlined → one request |
| 🎨 **Custom 3D hero** | Hand-written perspective renderer on Canvas2D. Depth-sorted icosahedron, orbiting satellites |
| 🤖 **AI assistant** | Grounded knowledge base in both languages, with an OpenAI streaming RAG route for production |
| ⌘ **Command palette** | 28 entries — sections, case studies, actions — fully localised, keyboard driven |
| 📊 **CMS dashboard** | Auth gate, 6 views, live analytics chart, role display |
| 🖼 **Animated covers** | 50 bespoke SVG diagrams — each one draws the project it describes, and moves |
| 🧭 **3D domain gateway** | Five perspective-tilted cards collapse 50 projects into under two screens |
| ♿ **Accessible** | WCAG AA, full keyboard nav, `prefers-reduced-motion` honoured throughout |

<details>
<summary><b>Everything included</b> (click to expand)</summary>

**Sections** — cinematic preloader · hero with parallax 3D · about with tabbed
storytelling · animated journey timeline · 24 skills across 4 categories · 4 roles ·
6 projects with 6-part case studies · GitHub dashboard with contribution heatmap ·
6 essays · 5 services · testimonial carousel · admin panel · contact with booking slots

**Interactions** — magnetic cursor with contextual labels · scroll-linked reveals ·
card spotlight tracking · 3D tilt on skill cards · filtering + instant search ·
sliding case-study drawer · toast system · Konami code · console signature

**Craft** — dark/light themes · print-optimised résumé · deep-linkable case studies ·
honeypot + timing bot defence · single `<h1>` · every image dimensioned to prevent CLS

</details>

---

## Bilingual architecture

Most "bilingual" portfolios translate with JavaScript. That breaks SEO: crawlers see
one language, and a shared link opens in the wrong one.

This builds **two complete documents**:

| | URL | `<html>` | canonical | OG image |
|---|---|---|---|---|
| 🇮🇷 فارسی | `/` | `lang="fa" dir="rtl"` | `/` | `og-image-fa.jpg` |
| 🇬🇧 English | `/en` | `lang="en" dir="ltr"` | `/en` | `og-image.jpg` |

Both carry reciprocal `hreflang` (`fa`, `en`, `x-default` → `fa`), locale-correct
title, meta description, OpenGraph, Twitter card and Schema.org JSON-LD.
`sitemap.xml` lists both with `xhtml:link` alternates.

The **FA/EN** button swaps the DOM instantly, then navigates to the sibling URL
(preserving `#hash`). A returning visitor whose saved preference differs gets a
dismissible offer — never a silent redirect, which breaks the back button.

### Persian is typeset, not just mirrored

RTL is more than `direction: rtl`. What actually changed:

- **Vazirmatn** replaces Inter; tracking relaxes `-0.045em` → `-0.012em`, because
  tight negative tracking breaks Persian letter joining. Leading opens to 1.85.
- The italic serif accent renders **upright** — Persian has no italic tradition.
- Latin runs (brand names, code, metrics, ASCII architecture diagrams) are
  `unicode-bidi: isolate`d so they never reorder inside Persian sentences.
- Mixed-script labels use `unicode-bidi: plaintext` so trailing counts stay put.
- The 3D scene mirrors to the opposite axis to follow the flipped layout.
- Persian numerals (۱۲۳) in prose; Latin kept for versions and metrics.

---

## Performance

| Metric | Value | How |
|---|---|---|
| Page weight | **355 KB** | CSS + JS inlined — one request, zero round-trips |
| Images | **18 MB → 1.2 MB** | 28 WebP variants, responsive `srcset`, LQIP blur-up |
| Runtime dependencies | **0** | No framework ships to the browser |
| LCP | Hero portrait | `fetchpriority="high"` + `<link rel="preload">` |
| CLS | ~0 | Every image carries explicit `width`/`height` |
| Long tasks | Avoided | Canvas loops pause via `IntersectionObserver` + `visibilitychange` |

### Why no framework?

The 3D hero is a hand-written perspective renderer on Canvas2D — projected
vertices, depth-sorted edges, orbiting satellites. Three.js would have been
~600 KB gzipped for one decorative scene on one section.

This isn't framework skepticism. The `src/` tree is React 19 + Next.js 15 with a
React Three Fiber version of the same scene. The point is that the *shipped page*
shouldn't pay for tools it doesn't need.

---

## Project structure

```
the-dev-portfolio/
├── index.html              ← فارسی page (built)
├── en/index.html           ← English page (built)
├── sitemap.xml             ← both URLs + hreflang alternates
├── media/                  ← 28 optimised WebP + manifest
│
├── site/parts/             ← AUTHORING SOURCE — edit these
│   ├── 10-styles.css       ← design system: tokens → primitives → sections
│   ├── 20-data.js          ← English content (mirrors the Prisma schema)
│   ├── 22-data-fa.js       ← Persian content + 251 UI strings + AI KB
│   ├── 30-head.html        ← SEO, JSON-LD, OpenGraph
│   ├── 40-body.html        ← semantic markup
│   ├── 50-app-a.js         ← engine: preloader, 3D, cursor, motion
│   ├── 51-app-b.js         ← features: sections, ⌘K, AI, admin
│   └── 52-app-i18n.js      ← FA ⇄ EN engine
│
├── scripts/
│   ├── build_site.py       ← builds both pages + sitemap, verifies output
│   ├── gen_covers.py       ← 50 animated SVG project covers
│   ├── gen_projects.py     ← project catalogue, both languages in sync
│   ├── optimize_assets.py  ← PNG → responsive WebP + LQIP
│   ├── make_og_fa.py       ← Persian OG card (HarfBuzz shaping)
│   ├── test_site.mjs       ← 139-check suite, runs per page
│   └── serve.py            ← local static server
│
├── src/                    ← production Next.js 15 architecture
│   ├── middleware.ts       ← CSP w/ nonce, HSTS, locale, admin gate
│   ├── lib/                ← prisma · auth · mail · rate-limit · retrieval
│   ├── app/api/            ← contact · chat (streaming RAG) · github
│   └── components/three/   ← React Three Fiber hero
│
└── prisma/schema.prisma    ← full PostgreSQL model
```

> **Edit `site/parts/`, not the built HTML.** `index.html` is generated output.

---

## Editing content

All content lives in two mirrored files:

| | |
|---|---|
| `site/parts/20-data.js` | English — projects, skills, experience, posts, services |
| `site/parts/22-data-fa.js` | Persian — identical shape, plus 251 UI strings |

Both use the same structure, so adding a project means adding one object to each:

```js
{
  id: 'my-project', cat: 'Web Apps', yr: '2026',
  title: 'Project Name',
  img: 'project-nebula',          // key from media/manifest.json
  desc: 'One sentence on what it does and who it helped.',
  metrics: [{ v: '4B+', l: 'Events / month' }],
  stack: ['Next.js', 'TypeScript'],
  github: '…', live: '…',
  cs: {                            // full case study
    sub: 'The one-line thesis.',
    facts: [{ k: 'Role', v: 'Lead Engineer' }],
    challenge: '…', research: '…', design: '…',
    development: '…', architecture: '…', learned: '…',
    results: [{ v: '−73%', k: 'Infrastructure cost' }],
  },
}
```

Then rebuild and verify:

```bash
npm run site      # → index.html + en/index.html + sitemap.xml
npm run verify    # → both pages, 139 checks each
```

### Replacing the images

Drop PNGs into `assets-src/`, then:

```bash
npm run assets    # → responsive WebP + LQIP into media/
```

---

## Testing

The suite boots each page in **jsdom**, drives the real UI, and asserts behaviour —
not snapshots.

```bash
npm run verify        # both pages
npm run verify:fa     # Persian only
npm run verify:en     # English only
```

```
page: index.html (fa)         161/161 checks passed — ALL GREEN
page: en/index.html (en)      161/161 checks passed — ALL GREEN
page: admin/index.html (fa)    26/26  checks passed — ALL GREEN
page: en/admin/index.html (en) 26/26  checks passed — ALL GREEN
```

**Static checks** run against the raw HTML, proving each document is correct *as
served* — matching `lang`/`dir`, locale-correct metadata and JSON-LD, reciprocal
`hreflang`, and that **the sibling page actually exists on disk** (so `hreflang`
is never a broken promise).

**Runtime checks** cover every section rendering in its own language with no
cross-language leakage, filtering, search, the case-study drawer, ⌘K, the AI
assistant, form validation (rejects empty, accepts valid, honeypot absorbs bots),
admin login flow, and zero console errors.

Rendering is additionally verified in headless Chromium at 1600×1000 and 390×844,
in both themes and both languages.

> Three real bugs were caught by these checks during development: a Persian data
> seeder leaking onto the English page, an unresolved i18n key rendering raw, and
> an `hreflang` pointing at a page that didn't exist yet.

---

## Full stack setup

The static pages need nothing. For the CMS, API routes and database:

```bash
cp .env.example .env.local
npm install
npx prisma migrate dev      # PostgreSQL 15+ with pgvector
npm run db:seed
npm run dev                 # → localhost:3000
```

<details>
<summary><b>Environment variables</b></summary>

| Variable | Required | Purpose |
|---|:---:|---|
| `DATABASE_URL` | ✅ | PostgreSQL connection |
| `NEXTAUTH_SECRET` | ✅ | Session signing — `openssl rand -base64 32` |
| `NEXTAUTH_URL` | ✅ | Canonical URL for auth callbacks |
| `GITHUB_TOKEN` | — | Live GitHub dashboard (`read:user`, `public_repo`) |
| `OPENAI_API_KEY` | — | AI assistant; falls back to local knowledge base |
| `RESEND_API_KEY` | — | Contact email delivery |
| `UPSTASH_REDIS_REST_*` | — | Edge rate limiting; fails open if absent |
| `IP_HASH_SALT` | — | Salt for IP hashing — `openssl rand -hex 16` |

Every optional integration degrades gracefully.

</details>

<details>
<summary><b>Security</b></summary>

Implemented in `src/middleware.ts` and `src/app/api/*`:

- **CSP** with per-request nonce and `strict-dynamic`
- **HSTS** preload, `X-Frame-Options: DENY`, `nosniff`, restrictive `Permissions-Policy`
- **Validation** — Zod schemas with length ceilings on every endpoint
- **Rate limiting** — DB-backed (serverless-correct) on contact, Redis on chat
- **Bot defence** — honeypot field, submission-timing check, heuristic spam scoring
- **Privacy** — IPs salted and hashed, never stored raw
- **Auth** — NextAuth JWT, argon2id, constant-time comparison, RBAC
- **Origin checking** on state-changing requests

</details>

---

## Deployment

**Static** — the built pages need no runtime:

```bash
npx vercel --prod
# or: netlify deploy --prod --dir .
```

Any static host works. Ensure `/en` resolves to `en/index.html` (most hosts do
this automatically).

**Full platform** — set the env vars in your dashboard, then:

```bash
npx prisma migrate deploy
npx vercel --prod
```

---

## Design system

Tokens live at the top of `site/parts/10-styles.css`.

```css
--bg: #06070c;        --ink: #eef1f8;
--blue: #4c8dff;      --violet: #8b5cf6;      --cyan: #22d3ee;
--grad-brand: linear-gradient(115deg, blue, violet 52%, cyan);
--ease: cubic-bezier(.22, 1, .36, 1);
```

8px spatial rhythm · optical type scale with `clamp()` · glassmorphic surfaces ·
four-step elevation · light mode by token override only.

Fonts: **Inter** (UI) · **Instrument Serif** (accents) · **JetBrains Mono** (code)
· **Vazirmatn** (Persian).

---

## Notes

The persona, projects, metrics and testimonials are **realistic placeholders**
written to demonstrate the case-study system at full depth. Replace them in
`site/parts/20-data.js` and `22-data-fa.js` before publishing.

Portrait and project imagery are AI-generated for this build.

---

## License

MIT — see [LICENSE](LICENSE). Content, copy and brand assets are excluded.

<div align="center">
<sub>Built from scratch · 0 UI libraries · 1 designer · 1 engineer</sub>
</div>
