/**
 * Add a brand logo to every skill card and download the logos locally.
 *
 *   node scripts/fetch_skill_icons.mjs
 *
 * Logos come from Simple Icons (CC0) via jsDelivr and are stored in
 * media/skill-icons/<slug>.svg. Skills with no brand logo keep their
 * monogram badge. The `logo` field is written into both data files at the
 * same position, so FA and EN stay parallel.
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const OUT = path.join(ROOT, 'media', 'skill-icons');
const CDN = 'https://cdn.jsdelivr.net/npm/simple-icons@13/icons/';

/* category → slug per skill, in data order (null = keep the monogram) */
const SKILL_SLUGS = {
  'Embedded': ['arm', null, 'rust', 'espressif', null, 'arduino', 'raspberrypi'],
  'Industrial': ['siemens', null, null, null, null, null],
  'Electronics': ['altiumdesigner', null, null, null, 'proteus', null],
  'Protocols': [null, null, null, null, null, null],
  'Backend': ['python', 'django', 'laravel', 'wordpress', 'go', 'nodedotjs', 'springboot', 'apachekafka', 'graphql'],
  'Databases': ['postgresql', 'mysql', 'influxdb', 'mongodb', 'redis', 'elasticsearch', null],
  'DevOps & Cloud': ['docker', 'kubernetes', 'linux', 'githubactions', 'terraform', 'prometheus', 'cloudflare'],
  'Security': ['owasp', 'auth0', 'letsencrypt', null, null, 'hashicorp'],
  'Frontend & 3D': ['react', 'threedotjs', 'opengl', 'greensock', 'storybook', null, 'figma'],
  'Performance & SEO': ['pagespeedinsights', null, 'cloudflare', 'webpack', null],
  'Mobile & Desktop': ['flutter', 'react', 'kotlin', 'swift', 'tauri', 'electron', 'bluetooth', 'sqlite'],
  'Game & Graphics': ['unity', 'unrealengine', 'vulkan', null, 'blender', 'google', 'socketdotio'],
  'Systems & Tooling': ['cplusplus', 'rust', 'go', null, 'gnubash'],
  'Machine Learning': ['pytorch', 'tensorflow', 'scikitlearn', null, null, 'huggingface', null],
  'Vision & NLP': ['opencv', null, null, 'spacy', 'openai'],
  'LLM & Generative': ['openai', 'langchain', 'langchain', null, 'anthropic', 'ollama', 'n8n'],
  'Edge AI': ['tensorflow', 'tensorflow', null, null],
  'Engineering Practice': ['jira', 'mermaid', 'opensourceinitiative', 'latex', 'opensourceinitiative', 'openapiinitiative', 'mermaid', 'semver', 'vitest'],
};

function inject(file) {
  const p = path.join(ROOT, 'site', 'parts', file);
  const src = fs.readFileSync(p, 'utf8');
  const start = src.indexOf('  skills: {');
  const end = src.indexOf('skillDomains:');
  if (start < 0 || end < 0) throw new Error('skills block not found in ' + file);
  const lines = src.slice(start, end).split('\n');
  let cat = null, idx = 0, added = 0, missing = 0;
  const out = lines.map(line => {
    const m = line.match(/^\s*'([^']+)':\s*\[/);
    if (m && SKILL_SLUGS[m[1]]) { cat = m[1]; idx = 0; return line; }
    if (/^\s*\{ n: /.test(line) && cat) {
      const slug = SKILL_SLUGS[cat][idx++];
      if (!slug) return line;
      if (/\blogo:/.test(line)) return line;
      const r = line.replace(/(k: '[^']*',)/, `$1 logo: '${slug}',`);
      if (r === line) { console.log('  ! no k field:', line.trim().slice(0, 60)); return line; }
      added++;
      return r;
    }
    return line;
  });
  for (const [c, arr] of Object.entries(SKILL_SLUGS)) {
    const n = (src.slice(start, end).match(new RegExp(`'${c.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}': \\[`, 'g')) || [])
      .reduce((a, _m, off) => a + 1, 0); // just presence check below
    void n;
  }
  fs.writeFileSync(p, src.slice(0, start) + out.join('\n') + src.slice(end));
  console.log(`${file}: ${added} logos injected`);
}

/* logos used by the "Additional languages & tools" chips (51-app-b.js) */
const TOOL_SLUGS = [
  'ruby', 'scala', 'r', 'lua', 'perl', 'gnubash', 'apple', 'solidity', 'elixir', 'erlang',
  'julia', 'haskell', 'fsharp', 'ocaml', 'clojure', 'zig', 'v', 'crystal', 'fortran',
  'apachegroovy', 'delphi', 'vuedotjs', 'angular', 'svelte', 'astro', 'express', 'nestjs',
  'dotnet', 'electron', 'qt', 'amazonwebservices', 'firebase', 'supabase', 'mariadb',
  'powershell', 'matlab', 'microsoftsqlserver', 'cobol', 'prolog', 'nasm',
];

/* brands Simple Icons does not carry: taken from Devicon via Iconify (single-path SVGs) */
const EXTRA_ICONS = {
  powershell: 'devicon-plain:powershell',
  matlab: 'devicon-plain:matlab',
  microsoftsqlserver: 'devicon-plain:microsoftsqlserver',
  cobol: 'devicon:cobol',
  prolog: 'devicon-plain:prolog',
  nasm: 'devicon-plain:nasm',
};
const EXTRA_COLORS = {
  powershell: '#5391fe', matlab: '#e16737', microsoftsqlserver: '#ee352c',
  cobol: '#005ca5', prolog: '#f46c30', nasm: '#113b6a',
};

async function downloadExtra() {
  for (const [slug, id] of Object.entries(EXTRA_ICONS)) {
    const [prefix, name] = id.split(':');
    const r = await fetch(`https://api.iconify.design/${prefix}/${name}.svg`);
    if (!r.ok) { console.log('  ! extra icon failed:', slug, r.status); continue; }
    const svg = (await r.text()).replace(/\s(width|height)="1em"/g, '').replace(/\s+/g, ' ').trim();
    fs.writeFileSync(path.join(OUT, slug + '.svg'), svg);
  }
  console.log(`extra icons: ${Object.keys(EXTRA_ICONS).length} written`);
}

async function download() {
  fs.mkdirSync(OUT, { recursive: true });
  const slugs = [...new Set([...Object.values(SKILL_SLUGS).flat(), ...TOOL_SLUGS].filter(Boolean))];
  let ok = 0, fail = [];
  await Promise.all(slugs.map(async slug => {
    const dest = path.join(OUT, slug + '.svg');
    try {
      const r = await fetch(CDN + slug + '.svg');
      if (!r.ok) throw new Error('HTTP ' + r.status);
      let svg = await r.text();
      // drop the <title> (the card already has a visible label) and keep it tiny
      svg = svg.replace(/<title>[\s\S]*?<\/title>/, '').replace(/\s+/g, ' ').trim();
      fs.writeFileSync(dest, svg);
      ok++;
    } catch (e) {
      fail.push(slug + ' (' + e.message + ')');
    }
  }));
  console.log(`icons: ${ok} downloaded, ${fail.length} failed${fail.length ? ': ' + fail.join(', ') : ''}`);
}

/* brand colour per slug, written to 55-tool-colors.js for the tool tiles */
async function writeColors() {
  const j = await (await fetch('https://cdn.jsdelivr.net/npm/simple-icons@13/_data/simple-icons.json')).json();
  const arr = j.icons || j;
  const byTitle = {};
  for (const ic of arr) {
    byTitle[ic.title.toLowerCase().replace(/[^a-z0-9]/g, '')] = '#' + ic.hex.toLowerCase();
  }
  for (const ic of arr) {              // slug differs from slugified title for a few brands
    if (['C++', '.NET', 'F#', 'Node.js', 'Socket.io', 'Three.js', 'Vue.js'].includes(ic.title)) {
      byTitle[ic.title.toLowerCase().replace(/[^a-z0-9+.#]/g, '').replace(/[+.#]/g, 'dot').replace(/dot+/g, 'dot')] = '#' + ic.hex.toLowerCase();
    }
  }
  const out = {};
  const files = fs.readdirSync(OUT).filter(f => f.endsWith('.svg')).map(f => f.slice(0, -4)).sort();
  for (const s of files) if (byTitle[s]) out[s] = byTitle[s];
  Object.assign(out, EXTRA_COLORS);
  const dest = path.join(ROOT, 'site', 'parts', '55-tool-colors.js');
  fs.writeFileSync(dest, '/* Brand colours for the icon tiles (Simple Icons, CC0). Generated by scripts/fetch_skill_icons.mjs. */\nconst TOOL_COLORS = ' + JSON.stringify(out) + ';\n');
  console.log(`colours: ${Object.keys(out).length} written`);
}

inject('20-data.js');
inject('22-data-fa.js');
await download();
await downloadExtra();
await writeColors();
