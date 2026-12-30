/* ============================================================================
   PORTFOLIO OS — runtime
   Part B: section rendering · filtering · case studies · AI · cmdk · admin
   ========================================================================= */
(() => {
'use strict';
const { $, $$, clamp, RM, TOUCH, esc, ico, img, srcset, lqip, isSvg,
        observeReveals, countUp } = window.__PF;

/* 52-app-i18n.js installs window.__T. Until then, resolve against the page's
   own string table so nothing ever renders a raw key like "blog.min". */
const T = k => {
  if (window.__T) return window.__T(k);
  const loc = window.__LOCALE__ || document.documentElement.lang || 'fa';
  if (loc === 'fa' && typeof UI_FA !== 'undefined' && UI_FA[k] != null) return UI_FA[k];
  if (typeof EN_UI_EARLY !== 'undefined' && EN_UI_EARLY[k] != null) return EN_UI_EARLY[k];
  return k;
};

/* Counts computed at runtime (project totals, result counts) are plain Latin
   digits. Authored Persian copy uses Persian digits, so an un-localised "10"
   sitting next to "۱۰ پروژه" reads as a bug. Convert only when the page is fa. */
const FA_DIGITS = '۰۱۲۳۴۵۶۷۸۹';
const nfmt = n => {
  const loc = window.__T ? (window.__locale ? window.__locale() : null) : null;
  const l = loc || window.__LOCALE__ || document.documentElement.lang || 'fa';
  return l === 'fa'
    ? String(n).replace(/[0-9]/g, d => FA_DIGITS[+d])
    : String(n);
};

/* keys, not literals — resolved per locale (52-app-i18n.js re-renders on switch) */
const NAV_ITEMS = [
  ['nav.about', '#about'], ['nav.skills', '#skills'], ['nav.hybrid', '#hybrid'], ['nav.experience', '#experience'], ['nav.leadership', '#leadership'],
  ['nav.work', '#work'], ['nav.opensource', '#github'], ['nav.writing', '#blog'],
  ['nav.services', '#services'], ['nav.contact', '#contact'],
];

/* ══════════════════════════════════════════════════ NAV + DRAWER */
/* Secondary pages (e.g. /admin/) ship a reduced header with no section nav
   and no mobile drawer. Guard rather than assume the elements exist. */
if ($('#navLinks')) $('#navLinks').innerHTML = NAV_ITEMS.map(([k, h]) =>
  `<a class="nav-link" href="${h}">${esc(T(k))}</a>`).join('');

if ($('#drawer')) $('#drawer').innerHTML = NAV_ITEMS.map(([k, h], i) =>
  `<a href="${h}"><span>${esc(T(k))}</span><i>0${i + 1}</i></a>`).join('') +
  `<div style="display:flex;gap:10px;margin-top:28px">
     <a href="#contact" class="btn btn--glow" style="flex:1">${esc(T('nav.cta'))}</a>
   </div>`;

/* The mobile drawer only exists on pages with the full section nav. */
const burger = $('#burger'), drawer = $('#drawer');
if (burger && drawer) {
  burger.addEventListener('click', () => {
    const open = drawer.classList.toggle('on');
    burger.classList.toggle('x', open);
    burger.setAttribute('aria-expanded', open);
    document.documentElement.classList.toggle('is-locked', open);
  });
  drawer.addEventListener('click', e => {
    if (e.target.closest('a')) {
      drawer.classList.remove('on'); burger.classList.remove('x');
      document.documentElement.classList.remove('is-locked');
    }
  });
}

/* scroll spy */
const spy = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (!e.isIntersecting) return;
    const id = '#' + e.target.id;
    $$('.nav-link').forEach(l => l.classList.toggle('active', l.getAttribute('href') === id));
  });
}, { rootMargin: '-45% 0px -50% 0px' });
NAV_ITEMS.forEach(([, h]) => { const el = $(h); if (el) spy.observe(el); });

/* ══════════════════════════════════════════════════════ HERO BITS */
if ($('#availBadge')) $('#availBadge').textContent = DATA.identity.availability;

function renderStats({ animate = true } = {}) {
  if (!$('#heroStats')) return;
  $('#heroStats').innerHTML = DATA.stats.map(s =>
    `<div class="stat"><div class="n" data-count="${s.n}" data-dec="${s.decimals || 0}" data-suffix="${s.suffix}">0</div>
     <div class="l">${esc(s.label)}</div></div>`).join('');
  if (!animate) {
    $$('#heroStats [data-count]').forEach(el => {
      el.textContent = (+el.dataset.count).toFixed(+el.dataset.dec) + el.dataset.suffix;
    });
    return;
  }
  const io = new IntersectionObserver(e => {
    if (!e[0].isIntersecting) return;
    $$('#heroStats [data-count]').forEach(el =>
      countUp(el, +el.dataset.count, +el.dataset.dec, el.dataset.suffix));
    io.disconnect();
  }, { threshold: .4 });
  const hs = $('#heroStats'); if (!hs) return; io.observe(hs);
}
renderStats();

/* role swap */
let roleTimer = null;
function renderRoles() {
  const track = $('#roleTrack'); if (!track) return;
  const list = DATA.identity.roles;
  clearInterval(roleTimer);
  track.innerHTML = list.map((r, i) => `<b class="${i === 0 ? 'in' : ''}">${esc(r)}</b>`).join('');
  const els = [...track.children];
  if (RM || els.length < 2) {
    if (els[0]) { els[0].style.opacity = 1; els[0].style.transform = 'none'; }
    return;
  }
  let i = 0;
  roleTimer = setInterval(() => {
    els[i].classList.remove('in'); els[i].classList.add('out');
    const prev = i; i = (i + 1) % els.length;
    els[i].classList.remove('out'); els[i].classList.add('in');
    setTimeout(() => els[prev].classList.remove('out'), 620);
  }, 2600);
}
renderRoles();

/* marquee */
function renderMarquee() {
  if (!$('#marquee')) return;
  const items = DATA.marquee.map(m => `<span>${esc(m)}</span>`).join('');
  $('#marquee').innerHTML = items + items;
}
renderMarquee();

/* ═══════════════════════════════════════════════════════ ABOUT */
function renderAbout() {
  const nav = $('#storyNav'), panels = $('#storyPanels');
  nav.innerHTML = DATA.story.tabs.map((t, i) =>
    `<button class="story-tab ${i === 0 ? 'on' : ''}" role="tab" data-t="${t.id}"
             aria-selected="${i === 0}" tabindex="${i === 0 ? 0 : -1}">
       <span class="t"><i>${t.idx}</i>${esc(t.t)}</span>
       <span class="d">${esc(t.d)}</span>
     </button>`).join('');

  panels.innerHTML = DATA.story.tabs.map((t, i) => `
    <div class="story-panel ${i === 0 ? 'on' : ''}" data-p="${t.id}" role="tabpanel">
      ${t.body.map(p => `<p class="body">${p}</p>`).join('')}
      ${t.pull ? `<blockquote class="pull">${esc(t.pull)}</blockquote>` : ''}
      ${t.values ? `<div class="value-grid">${t.values.map(v => `
        <div class="value">
          <h4>${ico(v.i, 1.8)}${esc(v.t)}</h4>
          <p>${esc(v.d)}</p>
        </div>`).join('')}</div>` : ''}
    </div>`).join('');

  nav.addEventListener('click', e => {
    const b = e.target.closest('.story-tab'); if (!b) return;
    $$('.story-tab', nav).forEach(x => {
      const on = x === b;
      x.classList.toggle('on', on);
      x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1;
    });
    $$('.story-panel', panels).forEach(p => p.classList.toggle('on', p.dataset.p === b.dataset.t));
  });

  const rail = $('#journeyRail'); if (!rail) return;
  rail.innerHTML = DATA.story.journey.map(j => `
    <div class="jnode">
      <div class="yr">${esc(j.yr)}</div>
      <div class="tt">${esc(j.t)}</div>
      <div class="dd">${esc(j.d)}</div>
    </div>`).join('');

  /* RTL: a horizontally scrollable grid starts at scrollLeft 0, which in RTL is
     the RIGHT edge in some engines and the LEFT in others. Pin it to the first
     milestone explicitly so the timeline always begins at the beginning. */
  requestAnimationFrame(() => {
    const rtl = document.documentElement.dir === 'rtl';
    rail.scrollLeft = rtl ? rail.scrollWidth : 0;
  });

  const jio = new IntersectionObserver(e => {
    if (!e[0].isIntersecting) return;
    rail.style.setProperty('--jp', '100%');
    $$('.jnode', rail).forEach((n, i) => setTimeout(() => n.classList.add('lit'), 220 + i * 260));
    jio.disconnect();
  }, { threshold: .35 });
  jio.observe(rail);
}

/* ═══════════════════════════════════════════════════════ SKILLS */
function renderSkills() {
  const domains = DATA.skillDomains || [];
  const domEl = $('#skillDomains'), catsEl = $('#skillCats'), grid = $('#skillGrid');
  if (!domains.length) return;

  let activeDomain = domains[0];
  let activeCat = activeDomain.cats[0];

  /* Built once. Subsequent switches only toggle classes — rebuilding the row
     would destroy the button the user just focused, which breaks keyboard nav. */
  function buildDomains() {
    domEl.innerHTML = domains.map(d => {
      const n = d.cats.reduce((a, c) => a + ((DATA.skills[c] || []).length), 0);
      return `<button class="dom-tab ${d === activeDomain ? 'on' : ''}" role="tab"
                data-d="${esc(d.id)}" aria-selected="${d === activeDomain}">
                ${esc(d.t)}<span class="ct">${n}</span></button>`;
    }).join('');
  }

  function markDomain() {
    $$('.dom-tab', domEl).forEach(b => {
      const on = b.dataset.d === activeDomain.id;
      b.classList.toggle('on', on);
      b.setAttribute('aria-selected', on);
    });
  }

  function paintCats() {
    catsEl.innerHTML = activeDomain.cats.map(c =>
      `<button class="chip ${c === activeCat ? 'on' : ''}" role="tab"
         data-c="${esc(c)}" aria-selected="${c === activeCat}">
         ${esc(c)}<span class="ct">${(DATA.skills[c] || []).length}</span></button>`).join('');
  }

  function paintGrid() {
    const list = DATA.skills[activeCat] || [];
    grid.innerHTML = list.map((s, i) => `
      <article class="skill-card spot" data-tilt style="animation:panelIn .5s ${i * 40}ms both var(--ease)">
        <div class="row">
          <span class="sk-ico">${esc(s.k)}</span>
          <span class="lvl">${s.lvl}%</span>
        </div>
        <span class="yrs">${s.yrs}y</span>
        <h3>${esc(s.n)}</h3>
        <p class="small" style="margin-top:6px;font-size:.78rem;line-height:1.5">${esc(s.note)}</p>
        <div class="bar"><i data-w="${s.lvl}"></i></div>
      </article>`).join('');
    requestAnimationFrame(() =>
      $$('.bar i', grid).forEach((b, i) =>
        setTimeout(() => b.style.width = b.dataset.w + '%', 100 + i * 50)));
    bindTilt();
  }

  buildDomains(); paintCats(); paintGrid();

  domEl.onclick = e => {
    const b = e.target.closest('.dom-tab'); if (!b) return;
    const d = domains.find(x => x.id === b.dataset.d); if (!d || d === activeDomain) return;
    activeDomain = d; activeCat = d.cats[0];
    markDomain(); paintCats(); paintGrid();
  };

  catsEl.onclick = e => {
    const b = e.target.closest('.chip'); if (!b || b.dataset.c === activeCat) return;
    activeCat = b.dataset.c;
    paintCats(); paintGrid();
  };

  function bindTilt() {
    if (RM || TOUCH) return;
    $$('[data-tilt]', grid).forEach(card => {
      card.addEventListener('mousemove', e => {
        const r = card.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        card.style.transform =
          `perspective(700px) rotateY(${x * 11}deg) rotateX(${-y * 11}deg) translateY(-4px)`;
      });
      card.addEventListener('mouseleave', () => { card.style.transform = ''; });
    });
  }
}

/* ══════════════════════════════════════════════ HYBRID CORE */
function renderHybrid() {
  const el = $('#hybGrid'); if (!el || !DATA.hybrid) return;
  el.innerHTML = DATA.hybrid.map(h => `
    <article class="card hyb spot edge">
      <div class="hyb-top">
        <span class="hyb-ico">${ico(h.i, 1.9)}</span>
        <span class="hyb-n">${esc(h.n)}</span>
      </div>
      <h3>${esc(h.t)}</h3>
      <p>${esc(h.d)}</p>
      <div class="hyb-tags">${h.tags.map(t => `<span class="tag tag--blue">${esc(t)}</span>`).join('')}</div>
    </article>`).join('');
}

/* ═════════════════════════════════════════════════════ EXPERIENCE */
function renderExperience() {
  const list = $('#xpList'); if (!list) return;
  list.innerHTML = DATA.experience.map(x => `
    <article class="xp" data-reveal>
      <div class="card xp-card spot edge">
        <div class="xp-top">
          <div class="xp-co">
            <span class="co-mark">${esc(x.mark)}</span>
            <div>
              <div class="xp-role">${esc(x.role)}</div>
              <div class="xp-meta">${esc(x.co)} · ${esc(x.place)} · ${esc(x.type)}</div>
            </div>
          </div>
          <span class="xp-when">${esc(x.when)}</span>
        </div>
        <div class="xp-body">
          <p>${esc(x.body)}</p>
          <ul class="xp-wins">
            ${x.wins.map(w => `<li>${ico('check', 2.4)}<span>${esc(w)}</span></li>`).join('')}
          </ul>
          <div class="xp-tech">${x.tech.map(t => `<span class="tag">${esc(t)}</span>`).join('')}</div>
        </div>
      </div>
    </article>`).join('');

  const nodes = $$('.xp', list);
  const io = new IntersectionObserver(e => {
    e.forEach(en => { if (en.isIntersecting) en.target.classList.add('lit'); });
    const lit = nodes.filter(n => n.classList.contains('lit')).length;
    list.style.setProperty('--xp', (lit / nodes.length) * 100 + '%');
  }, { rootMargin: '-25% 0px -35% 0px' });
  nodes.forEach(n => io.observe(n));
  observeReveals(list);
}

/* ══════════════════════════════════════════════ LEADERSHIP */
function renderLeadership() {
  const el = $('#leadList'); if (!el || !DATA.leadership) return;
  el.innerHTML = DATA.leadership.map(l => `
    <article class="lead spot">
      <div class="lead-n">${ico(l.i, 2)}<span>${esc(l.n)}</span></div>
      <div>
        <h3>${esc(l.t)}</h3>
        <p>${esc(l.d)}</p>
      </div>
      <div class="lead-tags">${l.tags.map(t => `<span class="tag">${esc(t)}</span>`).join('')}</div>
    </article>`).join('');
}

/* ═══════════════════════════════════════════════════════ PROJECTS */
function renderProjects() {
  const grid = $('#projGrid'), filters = $('#projFilters'), search = $('#projSearch');
  const domains = DATA.projectDomains || [];
  const ALL = T('work.all') || 'All';

  /* ── level 1: four 3D domain gateways ─────────────────────────────────── */
  function paintDomains() {
    filters.innerHTML = domains.map(d => {
      const items = DATA.projects.filter(p => p.cat === d.cat);
      const spec = items[0];
      return `
      <article class="domain" data-d="${esc(d.id)}" style="--acc:${d.accent}">
        ${spec ? `<span class="dom-spec"><img src="${img(spec.img)}" alt="" loading="eager" decoding="async" width="1200" height="675"></span>` : ''}
        <span class="dom-layer">
          <span class="dom-head">
            <span class="dom-ico">${ico(d.icon, 1.9)}</span>
            <span class="dom-num">${esc(d.n)}</span>
          </span>
          <h3>${esc(d.t)}</h3>
          <p>${esc(d.d)}</p>
          <span class="dom-tags">${d.tags.map(t => `<span class="tag">${esc(t)}</span>`).join('')}</span>
          <span class="dom-refs">
            ${d.refs.map(r => `<a class="dom-ref" href="${esc(r.u)}" target="_blank" rel="noopener noreferrer"
                 title="${esc(r.d)}" onclick="event.stopPropagation()">${ico('arrow', 2)}${esc(r.n)}</a>`).join('')}
          </span>
          <span class="dom-foot">
            <span class="dom-count"><b>${nfmt(items.length)}</b>${esc(T('work.projects'))}</span>
            <button type="button" class="dom-go" aria-expanded="false" aria-controls="domPanel">${esc(T('work.explore'))}${ico('arrow', 2.2)}</button>
          </span>
        </span>
      </article>`;
    }).join('');
    bindParallax();
  }

  /* pointer-driven tilt: the card is a stage, layers sit at different Z */
  function bindParallax() {
    if (RM || TOUCH) return;
    $$('.domain', filters).forEach(card => {
      card.addEventListener('mousemove', e => {
        const r = card.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - .5;
        const y = (e.clientY - r.top) / r.height - .5;
        card.style.transform =
          `rotateY(${x * 9}deg) rotateX(${-y * 9}deg) translateZ(22px)`;
      });
      card.addEventListener('mouseleave', () => { card.style.transform = ''; });
    });
  }

  /* ── level 2: the projects inside one domain ──────────────────────────── */
  let openDomain = null, q = '';

  function cardHTML(p, i) {
    return `
    <article class="proj ${p.wide ? 'wide' : ''} spot" data-id="${p.id}" data-cat="${esc(p.cat)}"
             style="--i:${i}"
             data-cursor="${esc(T('work.caseCursor'))}" tabindex="0" role="button"
             aria-label="${esc(p.title)}"
             data-search="${esc((p.title + ' ' + p.cat + ' ' + p.desc + ' ' + p.stack.join(' ')).toLowerCase())}">
      <div class="proj-media">
        <img src="${img(p.img)}" alt="${esc(p.title)} — ${esc(T('work.coverAlt'))}"
             loading="${i < 4 ? 'eager' : 'lazy'}" decoding="async" width="1200" height="675"
             onerror="this.closest('.proj-media')?.classList.add('img-failed')"
             style="${lqip(p.img) ? `background:url('${lqip(p.img)}') center/cover no-repeat` : 'background:var(--surface-2)'}">
        <span class="proj-cat">${esc(p.cat)}</span>
        <span class="proj-yr">${esc(p.yr)}</span>
      </div>
      <div class="proj-body">
        <h3 class="h3">${esc(p.title)}<span class="arw">${ico('arrow', 2.4)}</span></h3>
        <p class="proj-desc">${esc(p.desc)}</p>
        <div class="proj-foot">
          <div class="proj-metrics">
            ${p.metrics.map(m => `<div class="metric"><div class="mv"><b>${esc(m.v)}</b></div><div class="ml">${esc(m.l)}</div></div>`).join('')}
          </div>
          <div class="proj-stack">${p.stack.slice(0, 4).map(t => `<span class="tag">${esc(t)}</span>`).join('')}</div>
        </div>
      </div>
    </article>`;
  }

  function paintPanel() {
    if (!openDomain) { grid.innerHTML = ''; grid.classList.remove('on'); return; }
    const d = domains.find(x => x.id === openDomain);
    let items = DATA.projects.filter(p => p.cat === d.cat);
    if (q) items = items.filter(p =>
      (p.title + ' ' + p.desc + ' ' + p.stack.join(' ')).toLowerCase().includes(q));

    grid.className = 'dom-panel on';
    grid.innerHTML = `
      <div class="dom-panel-head" style="--acc:${d.accent}">
        <h3>${esc(d.t)}</h3>
        <span class="c">${nfmt(items.length)} ${esc(T('work.projects'))}</span>
        <button class="dom-close" id="domClose">${ico('arrow', 2.2)}${esc(T('work.back'))}</button>
      </div>
      <div class="proj-grid">
        ${items.length
          ? items.map(cardHTML).join('')
          : `<div class="no-results"><p style="font-size:1.05rem;margin-bottom:8px">${esc(T('work.none1'))}</p>
             <p class="small">${esc(T('work.none2'))}</p></div>`}
      </div>`;

    $('#domClose').onclick = () => { openDomain = null; closePanel(); };
  }

  function closePanel() {
    grid.classList.remove('on');
    grid.innerHTML = '';
    $$('.domain .dom-go', filters).forEach(b => b.setAttribute('aria-expanded', 'false'));
    filters.style.display = '';
    $('#work').scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'start' });
  }

  filters.addEventListener('click', e => {
    if (e.target.closest('.dom-ref')) return;      // reference links open normally
    const b = e.target.closest('.domain'); if (!b) return;
    openDomain = b.dataset.d;
    $$('.domain', filters).forEach(x => {
      const go = x.querySelector('.dom-go');
      if (go) go.setAttribute('aria-expanded', String(x === b));
    });
    paintPanel();
    requestAnimationFrame(() =>
      grid.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'start' }));
  });

  let deb;
  search.addEventListener('input', () => {
    clearTimeout(deb);
    deb = setTimeout(() => {
      q = search.value.trim().toLowerCase();
      if (!q) { if (openDomain) paintPanel(); return; }
      // searching jumps straight to results across every domain
      const hits = DATA.projects.filter(p =>
        (p.title + ' ' + p.cat + ' ' + p.desc + ' ' + p.stack.join(' ')).toLowerCase().includes(q));
      grid.className = 'dom-panel on';
      grid.innerHTML = `
        <div class="dom-panel-head" style="--acc:var(--blue)">
          <h3>${esc(T('work.results'))}</h3>
          <span class="c">${nfmt(hits.length)} ${esc(T('work.projects'))}</span>
          <button class="dom-close" id="domClose">${ico('arrow', 2.2)}${esc(T('work.back'))}</button>
        </div>
        <div class="proj-grid">
          ${hits.length
            ? hits.map(cardHTML).join('')
            : `<div class="no-results"><p style="font-size:1.05rem;margin-bottom:8px">${esc(T('work.none1'))}</p>
               <p class="small">${esc(T('work.none2'))}</p></div>`}
        </div>`;
      $('#domClose').onclick = () => { search.value = ''; q = ''; openDomain = null; closePanel(); };
    }, 140);
  });

  grid.addEventListener('click', e => {
    const c = e.target.closest('.proj'); if (c) openCase(c.dataset.id);
  });
  grid.addEventListener('keydown', e => {
    if (e.key !== 'Enter' && e.key !== ' ') return;
    const c = e.target.closest('.proj'); if (c) { e.preventDefault(); openCase(c.dataset.id); }
  });

  paintDomains();
  grid.innerHTML = '';
  grid.className = 'dom-panel';
}

/* ══════════════════════════════════════════════ LEADERSHIP */
function renderLeadership() {
  const el = $('#leadList'); if (!el || !DATA.leadership) return;
  el.innerHTML = DATA.leadership.map(l => `
    <article class="lead spot">
      <div class="lead-n">${ico(l.i, 2)}<span>${esc(l.n)}</span></div>
      <div>
        <h3>${esc(l.t)}</h3>
        <p>${esc(l.d)}</p>
      </div>
      <div class="lead-tags">${l.tags.map(t => `<span class="tag">${esc(t)}</span>`).join('')}</div>
    </article>`).join('');
}

/* ═══════════════════════════════════════════════════════ PROJECTS */
/* ═══════════════════════════════════════════════════ CASE STUDY SHEET */
const sheet = $('#sheet'), sheetBack = $('#sheetBack');
let lastFocus = null;

function openCase(id) {
  const p = DATA.projects.find(x => x.id === id); if (!p) return;
  const cs = p.cs;
  lastFocus = document.activeElement;

  sheet.innerHTML = `
    <div class="sheet-close">
      <div style="display:flex;align-items:center;gap:12px;min-width:0">
        <span class="tag tag--blue tag--dot">${esc(p.cat)}</span>
        <span class="small" style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${esc(p.title)}</span>
      </div>
      <div style="display:flex;gap:8px">
        <a class="btn btn--ghost btn--sm" href="${p.github}" target="_blank" rel="noopener noreferrer">
          ${ico('github', 1.8)} GitHub</a>
        <a class="btn btn--primary btn--sm" href="${p.live}" target="_blank" rel="noopener noreferrer">
          ${esc(T('cs.live'))} ${ico('arrow', 2.2)}</a>
        <button class="icon-btn" id="sheetX" aria-label="${esc(T('cs.close'))}">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M18 6L6 18M6 6l12 12"/></svg>
        </button>
      </div>
    </div>

    <div class="cs-hero">
      <img src="${img(p.img)}" alt="${esc(p.title)}" width="1200" height="675">
    </div>

    <div class="cs-body">
      <h2 class="h1 cs-title">${esc(p.title)}</h2>
      <p class="cs-sub">${esc(cs.sub)}</p>

      <div class="cs-facts">
        ${cs.facts.map(f => `<div class="cs-fact"><div class="k">${esc(f.k)}</div><div class="v">${esc(f.v)}</div></div>`).join('')}
      </div>

      ${[['01',T('cs.challenge'),'challenge'],['02',T('cs.research'),'research'],
         ['03',T('cs.design'),'design'],['04',T('cs.development'),'development']].map(([i, t, k]) => `
        <section class="cs-sec">
          <h3 class="h2"><span class="idx">${i}</span>${t}</h3>
          <p>${esc(cs[k])}</p>
        </section>`).join('')}

      <section class="cs-sec">
        <h3 class="h2"><span class="idx">05</span>${esc(T('cs.architecture'))}</h3>
        <div class="cs-arch">${esc(cs.architecture)}</div>
      </section>

      <section class="cs-sec">
        <h3 class="h2"><span class="idx">06</span>${esc(T('cs.results'))}</h3>
        <div class="cs-results">
          ${cs.results.map(r => `<div class="cs-res"><div class="v">${esc(r.v)}</div><div class="k">${esc(r.k)}</div></div>`).join('')}
        </div>
      </section>

      <section class="cs-sec">
        <h3 class="h2"><span class="idx">07</span>${esc(T('cs.learned'))}</h3>
        <p>${esc(cs.learned)}</p>
      </section>

      <section class="cs-sec">
        <h3 class="h2"><span class="idx">08</span>${esc(T('cs.stack'))}</h3>
        <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:16px">
          ${p.stack.map(s => `<span class="tag tag--blue">${esc(s)}</span>`).join('')}
        </div>
      </section>

      <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:var(--s8);padding-top:var(--s6);border-top:1px solid var(--hairline)">
        <a href="#contact" class="btn btn--glow" id="csContact">${esc(T('cs.discuss'))}</a>
        <button class="btn btn--ghost" id="csNext">${esc(T('cs.next'))} ${ico('arrow', 2.2)}</button>
      </div>
    </div>`;

  sheetBack.classList.add('on');
  sheet.classList.add('on');
  document.documentElement.classList.add('is-locked');
  sheet.scrollTop = 0;
  sheet.focus();

  $('#sheetX').onclick = closeCase;
  $('#csContact').onclick = e => { e.preventDefault(); closeCase(); setTimeout(() => $('#contact').scrollIntoView({ behavior: 'smooth' }), 380); };
  $('#csNext').onclick = () => {
    const i = DATA.projects.findIndex(x => x.id === id);
    openCase(DATA.projects[(i + 1) % DATA.projects.length].id);
  };
  history.replaceState(null, '', '#case-' + id);
}

function closeCase() {
  sheet.classList.remove('on'); sheetBack.classList.remove('on');
  document.documentElement.classList.remove('is-locked');
  history.replaceState(null, '', '#work');
  lastFocus && lastFocus.focus();
}
// The case-study sheet only exists on pages that list projects.
if (sheetBack) sheetBack.addEventListener('click', closeCase);

/* ═════════════════════════════════════════════════════ GITHUB */
function renderGithub() {
  if (!$('#ghStats')) return;
  const G = DATA.github;

  /* deterministic pseudo-random heatmap (stable across reloads) */
  const heat = $('#heat');
  let seed = 20260727;
  const rnd = () => (seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff;
  let cells = '';
  for (let w = 0; w < 53; w++) {
    for (let d = 0; d < 7; d++) {
      const weekend = d === 0 || d === 6;
      const r = rnd() * (weekend ? .55 : 1.25);
      const l = r > .95 ? 4 : r > .7 ? 3 : r > .45 ? 2 : r > .2 ? 1 : 0;
      cells += `<i${l ? ` data-l="${l}"` : ''} title="${Math.round(r * 11)} contributions"></i>`;
    }
  }
  heat.innerHTML = cells;

  $('#ghStats').innerHTML = G.stats.map(s =>
    `<div class="gh-stat"><div class="v">${esc(s.v)}</div><div class="k">${esc(s.k)}</div></div>`).join('');

  $('#langBar').innerHTML = G.langs.map(l =>
    `<i style="width:0;background:${l.c}" data-w="${l.p}" title="${esc(l.n)} ${l.p}%"></i>`).join('');
  const lio = new IntersectionObserver(e => {
    if (!e[0].isIntersecting) return;
    $$('#langBar i').forEach(i => i.style.width = i.dataset.w + '%');
    lio.disconnect();
  }, { threshold: .5 });
  const lb = $('#langBar'); if (lb) lio.observe(lb);

  $('#langKeys').innerHTML = G.langs.map(l =>
    `<div class="lang-key"><span class="lang-dot" style="background:${l.c}"></span>${esc(l.n)}<b>${l.p}%</b></div>`).join('');

  $('#ghRepos').innerHTML = G.repos.map(r => `
    <a class="repo" href="https://github.com/${esc(G.user)}/${esc(r.n)}" target="_blank" rel="noopener noreferrer">
      <span class="repo-ico">${ico('code', 2)}</span>
      <span style="flex:1;min-width:0">
        <span class="nm">${esc(r.n)} <span class="tag" style="font-size:.6rem;padding:2px 7px">Public</span></span>
        <span class="ds">${esc(r.d)}</span>
        <span class="mt">
          <span><span class="lang-dot" style="background:${r.c}"></span>${esc(r.l)}</span>
          <span>${ico('star', 2)}${esc(r.s)}</span>
          <span>${ico('fork', 2)}${esc(r.f)}</span>
        </span>
      </span>
    </a>`).join('');

  $('#ghActivity').innerHTML = G.activity.map(a =>
    `<li><span class="ic">${ico(a.i, 2)}</span><span>${a.t}</span><span class="dt">${esc(a.d)}</span></li>`).join('');
}

/* ══════════════════════════════════════════════════════ BLOG */
function renderBlog() {
  if (!$('#blogGrid')) return;
  $('#blogGrid').innerHTML = DATA.posts.map(p => `
    <article class="card post spot edge" data-cursor="Read" tabindex="0">
      <div class="ptop">
        <span class="cat">${esc(p.cat)}</span>
        <span class="rt">${ico('clock', 2)}${p.rt} ${esc(T('blog.min'))}</span>
      </div>
      <h3>${esc(p.t)}</h3>
      <p>${esc(p.d)}</p>
      ${p.code ? `<div class="code-peek">
        <span class="tk-com">// production incident, Q2 2026</span><br>
        <span class="tk-key">const</span> <span class="tk-var">users</span> = <span class="tk-key">await</span> <span class="tk-fn">loadMany</span>(<span class="tk-var">ids</span>);
        <span class="tk-com">// 1 query, not N</span>
      </div>` : ''}
      <div class="pfoot">
        ${p.tags.map(t => `<span class="tag" style="font-size:.66rem;padding:3px 8px">${esc(t)}</span>`).join('')}
        <span class="dt">${esc(p.dt)}</span>
      </div>
    </article>`).join('');

  $('#blogGrid').addEventListener('click', e => {
    if (e.target.closest('.post')) toast(T('toast.blog'));
  });
}

/* ════════════════════════════════════════════════════ SERVICES */
function renderServices() {
  if (!$('#svcGrid')) return;
  $('#svcGrid').innerHTML = DATA.services.map(s => `
    <article class="card svc spot edge ${s.feature ? 'svc--feature' : ''}">
      ${s.feature ? `<span class="svc-flag">${esc(T('svc.flag'))}</span>` : ''}
      <span class="svc-ico">${ico(s.i, 1.9)}</span>
      <h3>${esc(s.t)}</h3>
      <p>${esc(s.d)}</p>
      <ul>${s.f.map(f => `<li>${ico('check', 2.6)}<span>${esc(f)}</span></li>`).join('')}</ul>
      <div class="price"><b>${esc(s.p)}</b><span>${esc(s.u)}</span></div>
      <a href="#contact" class="btn ${s.feature ? 'btn--glow' : 'btn--ghost'} btn--sm" style="margin-top:16px">
        ${esc(T('svc.enquire'))} ${ico('arrow', 2.2)}</a>
    </article>`).join('');

  $('#faqGrid').innerHTML = DATA.faq.map(f => `
    <div><h4 class="h4" style="margin-bottom:8px">${esc(f.q)}</h4>
    <p class="small" style="line-height:1.65">${esc(f.a)}</p></div>`).join('');
}

/* ═══════════════════════════════════════════════════ TESTIMONIALS */
function renderTestimonials() {
  const track = $('#tstTrack'), dots = $('#tstDots');
  const T = DATA.testimonials;
  track.innerHTML = T.map(t => `
    <div class="tst-slide">
      <div class="card tst-card spot edge">
        <div class="stars">${Array(5).fill(`<svg viewBox="0 0 24 24" fill="currentColor">${window.__PF ? '' : ''}<path d="M12 2l2.9 6.3 6.6.8-4.9 4.6 1.3 6.7L12 17l-5.9 3.4 1.3-6.7L2.5 9.1l6.6-.8z"/></svg>`).join('')}</div>
        <p class="tst-quote">${esc(t.q)}</p>
        <div class="tst-who">
          <img src="${img(t.av, 256)}" alt="${esc(t.n)}" width="50" height="50" decoding="async"
               style="${lqip(t.av) ? `background:url('${lqip(t.av)}') center/cover no-repeat` : ''}">
          <div><div class="nm">${esc(t.n)}</div><div class="rl">${esc(t.r)}</div></div>
          <div class="co">${esc(t.c)}</div>
        </div>
      </div>
    </div>`).join('');

  dots.innerHTML = T.map((_, i) =>
    `<button role="tab" class="${i === 0 ? 'on' : ''}" aria-label="Testimonial ${i + 1}"></button>`).join('');

  let idx = 0, timer;
  const rtl = () => document.documentElement.dir === 'rtl';
  function go(i) {
    idx = (i + T.length) % T.length;
    track.style.transform = `translateX(${rtl() ? '' : '-'}${idx * 100}%)`;
    $$('button', dots).forEach((d, k) => d.classList.toggle('on', k === idx));
    restart();
  }
  function restart() { clearInterval(timer); if (!RM) timer = setInterval(() => go(idx + 1), 7000); }
  $('#tstNext').onclick = () => go(idx + 1);
  $('#tstPrev').onclick = () => go(idx - 1);
  dots.addEventListener('click', e => {
    const b = e.target.closest('button'); if (b) go($$('button', dots).indexOf(b));
  });
  restart();
  window.__tstGo = go;

  /* swipe */
  let sx = null;
  track.addEventListener('touchstart', e => { sx = e.touches[0].clientX; }, { passive: true });
  track.addEventListener('touchend', e => {
    if (sx === null) return;
    const dx = e.changedTouches[0].clientX - sx;
    if (Math.abs(dx) > 48) go(idx + (dx < 0 ? 1 : -1));
    sx = null;
  }, { passive: true });
}

/* ════════════════════════════════════════════════════ CONTACT */
function renderContact() {
  if (!$('#contactForm')) return;
  /* Renderers run again after every locale swap. Binding the listeners a
     second time would make each submit fire twice — and with a form that
     resets itself, the second pass would re-validate empty fields and paint
     errors over a form that just succeeded. Bind once. */
  if ($('#contactForm').dataset.bound) return;
  $('#contactForm').dataset.bound = '1';
  const slots = ['Mon 10:00', 'Mon 15:00', 'Tue 11:00', 'Wed 09:30', 'Wed 16:00', 'Thu 14:00'];
  $('#slots').innerHTML = slots.map((s, i) => {
    const [d, t] = s.split(' ');
    return `<button class="slot" data-s="${esc(s)}"><b>${d}</b><small>${t} GMT+3</small></button>`;
  }).join('');
  $('#slots').addEventListener('click', e => {
    const b = e.target.closest('.slot'); if (!b) return;
    $$('.slot').forEach(s => s.classList.toggle('on', s === b));
    toast(`${T('toast.slot')}: ${esc(b.dataset.s)}${T('toast.slot2')}`);
  });

  const form = $('#contactForm');
  const setBad = (el, bad) => el.closest('.field').classList.toggle('bad', bad);

  form.addEventListener('submit', e => {
    e.preventDefault();
    if ($('#fWebsite').value) return;                       // honeypot tripped
    const name = $('#fName'), email = $('#fEmail'), msg = $('#fMsg');
    let ok = true;
    if (name.value.trim().length < 2) { setBad(name, true); ok = false; } else setBad(name, false);
    if (!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(email.value.trim())) { setBad(email, true); ok = false; } else setBad(email, false);
    if (msg.value.trim().length < 12) { setBad(msg, true); ok = false; } else setBad(msg, false);
    if (!ok) { form.querySelector('.field.bad .input, .field.bad .textarea')?.focus(); return; }

    /* This is a static site: there is no server to accept the form. Open the
       visitor's mail app with the message prefilled, so the enquiry really
       reaches the inbox instead of vanishing into a fake success state. */
    const to = (DATA.identity && DATA.identity.email) || 'hello@salarhavizari.com';
    const company = $('#fCompany'), budget = $('#fBudget'), type = $('#fType');
    const subject = `${T('form.subject')} — ${name.value.trim()}`;
    const body = [
      `${T('form.name')}: ${name.value.trim()}`,
      `${T('form.email')}: ${email.value.trim()}`,
      company && company.value.trim() ? `${T('form.company')}: ${company.value.trim()}` : '',
      budget && budget.value ? `${T('form.budget')}: ${budget.value}` : '',
      type && type.value ? `${T('form.type')}: ${type.value}` : '',
      '',
      msg.value.trim(),
    ].filter(Boolean).join('\n');
    const href = `mailto:${to}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;

    const btn = $('#submitBtn');
    const orig = btn.innerHTML;
    btn.disabled = true;
    btn.innerHTML = `${ico('check', 2.5)} ${esc(T('sent'))}`;
    toast(T('toast.mail'));
    window.location.href = href;
    form.reset();
    setTimeout(() => { btn.disabled = false; btn.innerHTML = orig; }, 2600);
  });

  $('#newsForm').addEventListener('submit', e => {
    e.preventDefault();
    const input = e.target.querySelector('input[type="email"]');
    const addr = input ? input.value.trim() : '';
    const to = (DATA.identity && DATA.identity.email) || 'hello@salarhavizari.com';
    const href = `mailto:${to}?subject=${encodeURIComponent(T('news.subject'))}&body=${encodeURIComponent(T('news.body') + '\n' + addr)}`;
    toast(T('toast.sub'));
    window.location.href = href;
    e.target.reset();
  });
}

/* ══════════════════════════════════════════════════════ TOAST */
let toastT;
function toast(msg) {
  const el = $('#toast');
  el.innerHTML = `${ico('check', 2.5)}<span>${msg}</span>`;
  el.classList.add('on');
  clearTimeout(toastT);
  toastT = setTimeout(() => el.classList.remove('on'), 4200);
}
window.__toast = toast;

/* ═══════════════════════════════════════════════ THEME + LANG */
(function theme() {
  const root = document.documentElement, btn = $('#themeBtn'), icon = $('#themeIcon');
  const saved = localStorage.getItem('pf-theme');
  const initial = saved || 'dark';   // dark-first brand; user choice persists
  const paint = m => {
    root.dataset.theme = m;
    icon.innerHTML = m === 'dark' ? ICONS_MOON : ICONS_SUN;
    document.querySelector('meta[name="theme-color"]').setAttribute('content', m === 'dark' ? '#06070c' : '#ffffff');
  };
  const ICONS_MOON = '<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>';
  const ICONS_SUN = '<circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>';
  paint(initial);
  btn.addEventListener('click', () => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    paint(next); localStorage.setItem('pf-theme', next);
  });
  window.__toggleTheme = () => btn.click();
})();

/* ═══════════════════════════════════════════════ RESUME (print) */
function downloadResume() {
  toast(T('toast.resume'));
  setTimeout(() => window.print(), 700);
}
$('#resumeBtn')?.addEventListener('click', downloadResume);
$('#footResume')?.addEventListener('click', e => { e.preventDefault(); downloadResume(); });
window.__resume = downloadResume;

/* ════════════════════════════════════════════════ AI ASSISTANT */
(function ai() {
  const fab = $('#aiFab'), panel = $('#aiPanel'), body = $('#aiBody'),
        form = $('#aiForm'), input = $('#aiInput'), sugg = $('#aiSugg');
  if (!fab || !panel || !sugg) return;   // assistant is portfolio-page only

  const suggestions = () => [T('ai.s1'), T('ai.s2'), T('ai.s3'), T('ai.s4')];
  sugg.innerHTML = suggestions().map(s => `<button>${esc(s)}</button>`).join('');

  const KB = [
    { k: ['who', 'about', 'tell me about', 'introduce', 'bio', 'summary'],
      a: `<b>Salar Havizari</b> is a full stack developer and software architect based in Istanbul with <b>8+ years</b> of experience.<br><br>He currently serves as Principal Software Architect at Northwind Systems, where he owns technical direction for a multi-tenant B2B platform used by 340 enterprise customers.<ul><li>74 products delivered</li><li>12M+ users served</li><li>99.99% uptime maintained</li></ul>His focus is systems that stay fast and maintainable as they grow.` },
    { k: ['tech', 'technolog', 'stack', 'tools', 'languages', 'skills', 'use'],
      a: `His core stack:<ul><li><b>Frontend</b> — React, Next.js, TypeScript, Tailwind, Three.js</li><li><b>Backend</b> — Node.js, Python, PostgreSQL, GraphQL, Kafka</li><li><b>Cloud</b> — AWS, Kubernetes, Docker, Terraform, Vercel</li></ul>Deepest expertise is React and Next.js (6–7 years each) plus distributed systems architecture. He also works in Go and Rust for performance-critical services.` },
    { k: ['project', 'best', 'work', 'portfolio', 'built', 'case study', 'showcase'],
      a: `Three that best show his range:<ul><li><b>Nebula Analytics</b> — 4B events/month, cut reporting from 4 hours to 0.4 seconds</li><li><b>Atlas Mesh</b> — open source service mesh, 4.2k stars, 38ms failover</li><li><b>ARIA Assistant</b> — RAG system resolving 71% of support tickets with a 0.3% hallucination rate</li></ul>Every project has a full case study — click any card in the Work section.` },
    { k: ['hire', 'available', 'availab', 'free', 'work with', 'rate', 'cost', 'price', 'budget'],
      a: `Yes — he is <b>available for Q4 2026</b> and taking two new engagements.<br><br>Typical rates:<ul><li>Architecture consulting — €1,600/day</li><li>Advisory — €400/hour</li><li>Project delivery — from €8,000</li></ul>Engagements usually start with a paid two-week discovery. Use the contact form or book a call in the Contact section.` },
    { k: ['experience', 'career', 'job', 'worked', 'company', 'history'],
      a: `Career path:<ul><li><b>2024–now</b> Principal Software Architect, Northwind Systems</li><li><b>2022–2024</b> Senior Full Stack Engineer, Lumen Labs</li><li><b>2020–2022</b> Full Stack Developer, Meridian Digital</li><li><b>2018–2020</b> Independent / freelance</li></ul>Highlights include cutting p95 latency from 840ms to 96ms and reducing cloud spend by $1.2M annually.` },
    { k: ['contact', 'email', 'reach', 'talk', 'call', 'message'],
      a: `Best routes:<ul><li>Email — <b>hello@salarhavizari.com</b></li><li>Book a 30-minute discovery call in the Contact section</li><li>LinkedIn or GitHub @salarhavizari</li></ul>He replies to every serious enquiry within one business day (GMT+3).` },
    { k: ['ai', 'llm', 'machine learning', 'rag', 'openai', 'gpt'],
      a: `AI is a significant part of his practice. He built <b>ARIA</b>, a production RAG assistant handling 18k tickets/month with grounding verification that keeps hallucinations at 0.3%.<br><br>His approach: retrieval quality and honest refusal paths matter far more than prompt engineering. Every system ships with an evaluation harness.` },
    { k: ['performance', 'speed', 'fast', 'optimis', 'optimiz', 'lighthouse', 'core web'],
      a: `Performance is a specialty. On <b>Orbit Commerce</b> he took time-to-interactive from 6.2s to 1.1s and cut the JS bundle by 87% — mobile conversion rose 34%.<br><br>His view: performance is accessibility. A heavy bundle is a door closed to anyone on an older device.` },
    { k: ['design', 'ui', 'ux', 'figma', 'accessib'],
      a: `He works as an engineer who designs. Comfortable in Figma, builds design systems, and treats WCAG AA as the floor rather than the ceiling.<br><br>On <b>Vault Banking</b> the accessibility work — data freshness timestamps added for low-vision users — became the most praised feature across all demographics.` },
    { k: ['this site', 'this website', 'portfolio site', 'how did you build', 'built this'],
      a: `This site is the deliverable itself.<ul><li>Custom 3D hero rendered on canvas — no library</li><li>Fully hand-written design system, zero UI frameworks</li><li>Assets optimised 18MB → 1MB as WebP with blur-up placeholders</li><li>Dark/light, EN/FA with RTL, ⌘K palette, CMS dashboard</li></ul>The production Next.js 15 source with Prisma and NextAuth ships alongside it.` },
  ];

  function answer(q) {
    const s = q.toLowerCase();
    if (window.__locale && window.__locale() === 'fa' && typeof AI_KB_FA !== 'undefined') {
      let bf = null, sf = 0;
      AI_KB_FA.forEach(e => {
        const hits = e.k.reduce((n, k) => n + (s.includes(k) ? k.length : 0), 0);
        if (hits > sf) { sf = hits; bf = e; }
      });
      if (bf) return bf.a;
      return 'می‌توانم دربارهٔ <b>سوابق</b>، <b>فناوری‌ها</b>، <b>پروژه‌ها</b>، <b>تجربه</b>، <b>در دسترس بودن</b> و <b>نرخ‌ها</b>ی سالار پاسخ دهم.<br><br>مثلاً بپرسید:<ul><li>«از چه فناوری‌هایی استفاده می‌کند؟»</li><li>«بهترین پروژه‌هایش را نشان بده»</li><li>«آیا برای همکاری در دسترس است؟»</li></ul>';
    }
    let best = null, score = 0;
    KB.forEach(e => {
      const hits = e.k.reduce((n, k) => n + (s.includes(k) ? k.length : 0), 0);
      if (hits > score) { score = hits; best = e; }
    });
    if (best) return best.a;
    return `I can speak to Salar's <b>background</b>, <b>tech stack</b>, <b>projects</b>, <b>experience</b>, <b>availability</b> and <b>rates</b>.<br><br>Try asking:<ul><li>"What technologies does he use?"</li><li>"Show me his best projects"</li><li>"Is he available for hire?"</li></ul><i style="opacity:.7">In production this routes to the OpenAI API with a retrieval layer over the same content.</i>`;
  }

  function add(who, html) {
    const el = document.createElement('div');
    el.className = 'msg ' + who;
    el.innerHTML = `<span class="av">${who === 'ai' ? ico('sparkle', 2) : 'You'}</span><div class="bub">${html}</div>`;
    body.appendChild(el);
    body.scrollTop = body.scrollHeight;
    return el;
  }

  let greeted = false;
  function open() {
    panel.classList.add('on');
    fab.style.opacity = 0; fab.style.pointerEvents = 'none';
    if (!greeted) {
      greeted = true;
      setTimeout(() => add('ai', T('ai.greet')), 260);
    }
    setTimeout(() => input.focus(), 420);
  }
  function close() {
    panel.classList.remove('on');
    fab.style.opacity = 1; fab.style.pointerEvents = 'auto';
  }
  fab.addEventListener('click', open);
  $('#aiClose').addEventListener('click', close);
  window.__openAI = open;
  window.__aiReset = () => { greeted = false; };

  function ask(q) {
    add('me', esc(q));
    const t = document.createElement('div');
    t.className = 'msg ai';
    t.innerHTML = `<span class="av">${ico('sparkle', 2)}</span><div class="bub"><span class="typing"><i></i><i></i><i></i></span></div>`;
    body.appendChild(t); body.scrollTop = body.scrollHeight;
    const reply = answer(q);
    setTimeout(() => { t.remove(); add('ai', reply); }, 620 + Math.random() * 500);
  }

  form.addEventListener('submit', e => {
    e.preventDefault();
    const v = input.value.trim(); if (!v) return;
    input.value = ''; ask(v);
  });
  sugg.addEventListener('click', e => {
    const b = e.target.closest('button'); if (b) ask(b.textContent);
  });
})();

/* ═════════════════════════════════════════════ COMMAND PALETTE */
(function cmdk() {
  const back = $('#cmdkBack'), box = $('#cmdk'), input = $('#cmdkInput'), list = $('#cmdkList');
  if (!back || !box || !input || !list) return;   // command palette needs the full page
  let open = false, sel = 0, results = [];

  function render(q = '') {
    const s = q.toLowerCase().trim();
    const source = (CMD_INDEX_LIVE && CMD_INDEX_LIVE.length)
      ? CMD_INDEX_LIVE : buildCmdIndex(T);
    results = s
      ? source.filter(c => (c.t + ' ' + c.s + ' ' + c.g).toLowerCase().includes(s))
      : source;
    if (!results.length) {
      list.innerHTML = `<div class="cmdk-empty">${esc(T('cmdk.none'))} “${esc(q)}”</div>`;
      return;
    }
    sel = clamp(sel, 0, results.length - 1);
    let html = '', group = '';
    results.forEach((r, i) => {
      if (r.g !== group) { group = r.g; html += `<div class="cmdk-group">${esc(group)}</div>`; }
      html += `<button class="cmdk-item ${i === sel ? 'sel' : ''}" data-i="${i}" role="option" aria-selected="${i === sel}">
        <span class="ci">${ico(r.i, 2)}</span>
        <span class="tx"><span class="tt">${esc(r.t)}</span><span class="ss">${esc(r.s)}</span></span>
        ${ico('arrow', 2)}
      </button>`;
    });
    list.innerHTML = html;
  }

  function show() {
    open = true; back.classList.add('on'); box.classList.add('on');
    document.documentElement.classList.add('is-locked');
    input.value = ''; sel = 0; render();
    setTimeout(() => input.focus(), 60);
  }
  function hide() {
    open = false; back.classList.remove('on'); box.classList.remove('on');
    document.documentElement.classList.remove('is-locked');
  }

  function run(r) {
    hide();
    const [kind, val] = r.a.split(':');
    setTimeout(() => {
      if (kind === 'nav') { const el = $(val); el && el.scrollIntoView({ behavior: 'smooth' }); }
      else if (kind === 'case') openCase(val);
      else if (kind === 'act') {
        if (val === 'theme') window.__toggleTheme();
        else if (val === 'lang') window.__toggleLang();
        else if (val === 'ai') window.__openAI();
        else if (val === 'resume') window.__resume();
        else if (val === 'admin') { $('#admin').scrollIntoView({ behavior: 'smooth' }); }
        else if (val === 'email') {
          navigator.clipboard?.writeText(DATA.identity.email)
            .then(() => toast('Email copied to clipboard'))
            .catch(() => toast(DATA.identity.email));
        }
      }
    }, 200);
  }

  $('#cmdBtn').addEventListener('click', show);
  back.addEventListener('click', hide);
  input.addEventListener('input', () => { sel = 0; render(input.value); });

  list.addEventListener('click', e => {
    const b = e.target.closest('.cmdk-item'); if (b) run(results[+b.dataset.i]);
  });
  list.addEventListener('mousemove', e => {
    const b = e.target.closest('.cmdk-item');
    if (b && +b.dataset.i !== sel) { sel = +b.dataset.i; render(input.value); }
  });

  addEventListener('keydown', e => {
    const k = e.key.toLowerCase();
    if ((e.metaKey || e.ctrlKey) && k === 'k') { e.preventDefault(); open ? hide() : show(); return; }
    if (k === '/' && !open && !/input|textarea|select/i.test(document.activeElement.tagName)) {
      e.preventDefault(); show(); return;
    }
    if (!open) {
      if (e.key === 'Escape') {
        if (sheet.classList.contains('on')) closeCase();
        else if ($('#aiPanel').classList.contains('on')) $('#aiClose').click();
      }
      return;
    }
    if (e.key === 'Escape') { e.preventDefault(); hide(); }
    else if (e.key === 'ArrowDown') { e.preventDefault(); sel = (sel + 1) % results.length; render(input.value); scrollSel(); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); sel = (sel - 1 + results.length) % results.length; render(input.value); scrollSel(); }
    else if (e.key === 'Enter') { e.preventDefault(); results[sel] && run(results[sel]); }
  });
  function scrollSel() {
    const el = list.querySelector('.cmdk-item.sel');
    el && el.scrollIntoView({ block: 'nearest' });
  }
})();

/* ═════════════════════════════════════════════════ ADMIN PANEL */
function renderAdmin() {
  const gate = $('#adminGate'), shell = $('#adminShell'),
        navEl = $('#adminNav'), main = $('#adminMain');

  const VIEWS = [
    { id: 'dash', t: T('adm.dash'), i: 'chart' },
    { id: 'projects', t: T('adm.projects'), i: 'grid', n: DATA.projects.length },
    { id: 'blog', t: T('adm.blog'), i: 'pen', n: DATA.posts.length },
    { id: 'exp', t: T('adm.exp'), i: 'briefcase', n: DATA.experience.length },
    { id: 'msgs', t: T('adm.msgs'), i: 'msg', n: 3 },
    { id: 'settings', t: T('adm.settings'), i: 'settings' },
  ];

  navEl.innerHTML = VIEWS.map((v, i) =>
    `<button class="${i === 0 ? 'on' : ''}" data-v="${v.id}">${ico(v.i, 2)}<span>${v.t}</span>
      ${v.n ? `<span class="badge">${v.n}</span>` : ''}</button>`).join('');

  const KPI = [
    { k: T('admin.k0'), v: T('admin.v1'), d: '+18.4%' },
    { k: T('admin.k1'), v: T('admin.v2'), d: '+9.1%' },
    { k: T('admin.k2'), v: T('admin.v3'), d: '+12' },
    { k: T('admin.k3'), v: T('admin.v4'), d: '−4.2%' },
    { k: T('admin.k4'), v: T('admin.v5'), d: T('admin.d5') },
  ];

  function chart() {
    const pts = [32, 41, 38, 52, 47, 63, 58, 71, 66, 79, 74, 88, 83, 96];
    const w = 600, h = 150, max = 100;
    const step = w / (pts.length - 1);
    const d = pts.map((p, i) => `${i ? 'L' : 'M'}${i * step},${h - (p / max) * (h - 20) - 10}`).join(' ');
    const area = d + `L${w},${h} L0,${h} Z`;
    return `<svg id="adminChart" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none" aria-label="Traffic trend">
      <defs><linearGradient id="ag" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#4c8dff" stop-opacity=".38"/>
        <stop offset="1" stop-color="#4c8dff" stop-opacity="0"/>
      </linearGradient></defs>
      <path d="${area}" fill="url(#ag)"/>
      <path d="${d}" fill="none" stroke="#4c8dff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
      ${pts.map((p, i) => `<circle cx="${i * step}" cy="${h - (p / max) * (h - 20) - 10}" r="2.5" fill="#4c8dff"/>`).join('')}
    </svg>`;
  }

  const RENDER = {
    dash: () => `
      <h3 class="h3" style="margin-bottom:var(--s4)">${esc(T('admin.overview'))}</h3>
      <div class="kpis">${KPI.map(k =>
        `<div class="kpi"><div class="k">${k.k}</div><div class="v">${k.v}</div>
         <div class="d ${k.d.startsWith('−') && k.k !== 'Bounce rate' ? 'neg' : ''}">${k.d}</div></div>`).join('')}</div>
      <div class="card" style="padding:var(--s5)">
        <div class="panel-head"><h4 class="h4">${esc(T('admin.traffic'))}</h4><span class="tag tag--blue">${esc(T('admin.live'))}</span></div>
        ${chart()}
      </div>`,
    projects: () => `
      <div class="panel-head"><h3 class="h3">${esc(T('adm.projects'))}</h3>
        <button class="btn btn--glow btn--sm">${ico('plus', 2.5)} ${esc(T('admin.new'))}</button></div>
      <table class="tbl"><thead><tr><th>${esc(T('admin.title'))}</th><th>${esc(T('admin.cat'))}</th><th>${esc(T('admin.year'))}</th><th>${esc(T('admin.status'))}</th><th></th></tr></thead>
      <tbody>${DATA.projects.map(p => `<tr>
        <td style="font-weight:550;color:var(--ink)">${esc(p.title)}</td>
        <td>${esc(p.cat)}</td><td>${esc(p.yr)}</td>
        <td><span class="badge-st st-live">${esc(T('admin.pub'))}</span></td>
        <td><button class="icon-btn" aria-label="Edit ${esc(p.title)}" style="width:30px;height:30px">${ico('edit', 2)}</button></td>
      </tr>`).join('')}</tbody></table>`,
    blog: () => `
      <div class="panel-head"><h3 class="h3">${esc(T('adm.blog'))}</h3>
        <button class="btn btn--glow btn--sm">${ico('plus', 2.5)} ${esc(T('admin.write'))}</button></div>
      <table class="tbl"><thead><tr><th>${esc(T('admin.title'))}</th><th>${esc(T('admin.cat'))}</th><th>${esc(T('admin.read'))}</th><th>${esc(T('admin.status'))}</th></tr></thead>
      <tbody>${DATA.posts.map((p, i) => `<tr>
        <td style="font-weight:550;color:var(--ink)">${esc(p.t)}</td><td>${esc(p.cat)}</td>
        <td>${p.rt} ${esc(T('blog.min'))}</td>
        <td><span class="badge-st ${i === 5 ? 'st-draft' : 'st-live'}">${esc(i === 5 ? T('admin.draft') : T('admin.pub'))}</span></td>
      </tr>`).join('')}</tbody></table>`,
    exp: () => `
      <div class="panel-head"><h3 class="h3">${esc(T('adm.exp'))}</h3>
        <button class="btn btn--glow btn--sm">${ico('plus', 2.5)} ${esc(T('admin.add'))}</button></div>
      <table class="tbl"><thead><tr><th>${esc(T('admin.company'))}</th><th>${esc(T('admin.role'))}</th><th>${esc(T('admin.period'))}</th><th>${esc(T('admin.stack'))}</th></tr></thead>
      <tbody>${DATA.experience.map(x => `<tr>
        <td style="font-weight:550;color:var(--ink)">${esc(x.co)}</td><td>${esc(x.role)}</td>
        <td>${esc(x.when)}</td><td>${x.tech.length} ${esc(T('admin.items'))}</td>
      </tr>`).join('')}</tbody></table>`,
    msgs: () => {
      const M = [
        { n: 'Sarah Chen', c: 'Google', s: T('admin.m1'), d: T('admin.ago1'), st: 'st-new', t: T('admin.new') },
        { n: 'David Okonkwo', c: T('admin.startup'), s: T('admin.m2'), d: T('admin.ago2'), st: 'st-new', t: T('admin.new') },
        { n: 'Elena Rossi', c: 'Microsoft', s: T('admin.m3'), d: T('admin.ago3'), st: 'st-live', t: T('admin.replied') },
      ];
      return `<div class="panel-head"><h3 class="h3">${esc(T('adm.msgs'))}</h3><span class="tag tag--blue">${esc(T('admin.unread'))}</span></div>
      <table class="tbl"><thead><tr><th>${esc(T('admin.from'))}</th><th>${esc(T('admin.company'))}</th><th>${esc(T('admin.subject'))}</th><th>${esc(T('admin.when'))}</th><th>${esc(T('admin.status'))}</th></tr></thead>
      <tbody>${M.map(m => `<tr>
        <td style="font-weight:550;color:var(--ink)">${m.n}</td><td>${m.c}</td><td>${m.s}</td>
        <td>${m.d}</td><td><span class="badge-st ${m.st}">${m.t}</span></td></tr>`).join('')}</tbody></table>`;
    },
    settings: () => `
      <h3 class="h3" style="margin-bottom:var(--s4)">${esc(T('adm.settings'))}</h3>
      <div class="card" style="padding:var(--s5)">
        <div class="field"><label>${esc(T('admin.sitetitle'))}</label><input class="input" value="${esc(DATA.identity.name)}"></div>
        <div class="field"><label>${esc(T('admin.banner'))}</label><input class="input" value="${esc(DATA.identity.availability)}"></div>
        <div class="field-row">
          <div class="field"><label>${esc(T('admin.cemail'))}</label><input class="input" value="${esc(DATA.identity.email)}"></div>
          <div class="field"><label>${esc(T('admin.locale'))}</label>
            <select class="select"><option>English (en)</option><option>فارسی (fa)</option></select></div>
        </div>
        <button class="btn btn--glow btn--sm">${esc(T('admin.save'))}</button>
      </div>`,
  };

  function show(id) {
    main.innerHTML = `<div class="admin-view on">${RENDER[id]()}</div>`;
    $$('button', navEl).forEach(b => b.classList.toggle('on', b.dataset.v === id));
  }

  $('#adminLogin').addEventListener('click', () => {
    const b = $('#adminLogin');
    b.disabled = true; b.innerHTML = 'Authenticating…';
    setTimeout(() => {
      gate.classList.add('hidden'); shell.classList.remove('hidden');
      show('dash');
      toast(T('toast.admin'));
      b.disabled = false;
      b.innerHTML = `${ico('arrow', 2)} Sign in as demo admin`;
    }, 900);
  });
  $('#adminOut').addEventListener('click', () => {
    shell.classList.add('hidden'); gate.classList.remove('hidden');
    toast(T('toast.out'));
  });
  navEl.addEventListener('click', e => {
    const b = e.target.closest('button'); if (b) show(b.dataset.v);
  });
}

/* ══════════════════════════════════════════════════ EASTER EGGS */
(function eggs() {
  /* konami */
  const SEQ = ['arrowup','arrowup','arrowdown','arrowdown','arrowleft','arrowright','arrowleft','arrowright','b','a'];
  let pos = 0;
  addEventListener('keydown', e => {
    const k = e.key.toLowerCase();
    pos = (k === SEQ[pos]) ? pos + 1 : (k === SEQ[0] ? 1 : 0);
    if (pos === SEQ.length) {
      pos = 0;
      document.body.classList.add('hire-mode');
      confetti();
      toast(T('toast.egg'));
      setTimeout(() => document.body.classList.remove('hire-mode'), 6000);
    }
  });

  function confetti() {
    const c = document.createElement('canvas');
    c.className = 'egg-burst';
    c.width = innerWidth; c.height = innerHeight;
    document.body.appendChild(c);
    const ctx = c.getContext('2d');
    const cols = ['#4c8dff', '#8b5cf6', '#22d3ee', '#d946ef', '#34d399'];
    const P = Array.from({ length: 140 }, () => ({
      x: innerWidth / 2, y: innerHeight / 2,
      vx: (Math.random() - .5) * 17, vy: (Math.random() - .5) * 17 - 4,
      r: Math.random() * 5 + 2, c: cols[(Math.random() * cols.length) | 0],
      a: 1, rot: Math.random() * 6,
    }));
    let f = 0;
    (function loop() {
      f++;
      ctx.clearRect(0, 0, c.width, c.height);
      P.forEach(p => {
        p.x += p.vx; p.y += p.vy; p.vy += .28; p.vx *= .995; p.a -= .0085; p.rot += .1;
        if (p.a <= 0) return;
        ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.rot);
        ctx.globalAlpha = Math.max(0, p.a); ctx.fillStyle = p.c;
        ctx.fillRect(-p.r, -p.r, p.r * 2, p.r * 2.6);
        ctx.restore();
      });
      if (f < 200) requestAnimationFrame(loop); else c.remove();
    })();
  }

  /* console signature */
  const s1 = 'color:#4c8dff;font-size:15px;font-weight:700';
  const s2 = 'color:#7d879e;font-size:11px';
  console.log('%c◆ SALAR HAVIZARI', s1);
  console.log('%cFull Stack Developer · Software Architect · Creative Technologist', s2);
  console.log('%c\nLooking under the hood? I like you already.\nEverything here is hand-built — no UI framework, no template.\n\n→ hello@salarhavizari.com\n→ Try the Konami code. Or press ⌘K.\n', s2);

  /* triple-click the logo */
  let clicks = 0, ct;
  $('.logo').addEventListener('click', () => {
    clicks++; clearTimeout(ct);
    ct = setTimeout(() => clicks = 0, 600);
    if (clicks === 3) {
      clicks = 0;
      toast(T('toast.logo'));
    }
  });
})();

/* ══════════════════════════════════════════════ RENDER REGISTRY */
window.__render = {
  about: renderAbout, skills: renderSkills, experience: renderExperience,
  projects: renderProjects, github: renderGithub, blog: renderBlog,
  services: renderServices, testimonials: renderTestimonials,
  contact: renderContact, admin: renderAdmin, hybrid: renderHybrid,
  leadership: renderLeadership,
  stats: renderStats, roles: renderRoles, marquee: renderMarquee,
  all() {
    runRenderers([renderStats.bind(null, { animate: false }), renderRoles, renderMarquee,
                  renderAbout, renderSkills, renderHybrid, renderExperience,
                  renderLeadership, renderProjects, renderGithub, renderBlog,
                  renderServices, renderTestimonials, renderContact, renderAdmin]);
    observeReveals();
    $$('[data-reveal],[data-stagger]').forEach(el => el.classList.add('seen'));
  },
};

/* The admin panel is its own page (/admin/), so a document may legitimately
   contain only some of these sections. Run each renderer defensively: a
   missing container is expected, not an error. Without this the whole script
   aborts at the first absent element and every later section stays empty. */
function runRenderers(list) {
  for (const fn of list) {
    try { fn(); }
    catch (e) {
      // Only swallow "the section is not on this page"; anything else is a
      // real bug and must stay visible in the console.
      if (!(e instanceof TypeError)) throw e;
    }
  }
}

runRenderers([renderAbout, renderSkills, renderHybrid, renderExperience,
              renderLeadership, renderProjects, renderGithub, renderBlog,
              renderServices, renderTestimonials, renderContact, renderAdmin]);

/* ═══════════════════════════════════════════════════ FINALISE */
if ($('#year')) $('#year').textContent = new Date().getFullYear();
observeReveals();
CMD_INDEX_LIVE = buildCmdIndex(T);
document.dispatchEvent(new Event('pf:ready'));

/* smooth in-page nav with focus management */
document.addEventListener('click', e => {
  const a = e.target.closest('a[href^="#"]');
  if (!a) return;
  const id = a.getAttribute('href');
  if (id === '#' || id.startsWith('#case-')) return;
  const el = $(id);
  if (!el) return;
  e.preventDefault();
  el.scrollIntoView({ behavior: RM ? 'auto' : 'smooth' });
  history.replaceState(null, '', id);
});

/* deep-link a case study */
if (location.hash.startsWith('#case-')) {
  setTimeout(() => openCase(location.hash.replace('#case-', '')), 2200);
}

/* perf mark */
addEventListener('load', () => {
  try {
    const t = performance.getEntriesByType?.('navigation')?.[0];
    if (t) console.log(`%c⚡ DOM interactive in ${Math.round(t.domInteractive)}ms`, 'color:#34d399;font-size:11px');
  } catch (_) { /* Performance Timeline unavailable — non-critical */ }
});
})();
