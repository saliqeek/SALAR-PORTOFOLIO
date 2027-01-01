/* ============================================================================
   موتور دوزبانه — EN ⇄ FA با راست‌چین کامل
   کل درخت محتوا و تمام رشته‌های رابط کاربری را جابه‌جا می‌کند و
   بخش‌ها را دوباره می‌سازد. حالت انتخاب‌شده در localStorage می‌ماند.
   ========================================================================= */
(() => {
'use strict';
const { $, $$, esc } = window.__PF;

/* applyLocale() rewrites every UI string in the document. Secondary pages
   (/admin/) contain a subset of those elements, and a single missing one used
   to throw — which aborted applyLocale halfway and, because switchLocale()
   calls it before navigating, left the language toggle dead. These setters
   skip absent elements instead. */
/* Rather than guard ~90 call sites, this module resolves selectors through a
   wrapper that returns a detached throwaway element when the real one is
   absent. Writes to it are discarded; reads return empties. This is scoped to
   applyLocale's DOM updates only — everywhere else $ still returns null, so
   `if (!el) return` guards elsewhere keep working as written. */
const VOID_EL = document.createElement('div');
const $w = (sel, root) => $(sel, root) || VOID_EL;

const EN_UI = {
  'nav.about':'About','nav.skills':'Skills','nav.hybrid':'Product core','nav.experience':'Experience','nav.leadership':'Leadership','nav.work':'Work',
  'nav.opensource':'Open Source','nav.writing':'Writing','nav.services':'Services & pricing','nav.contact':'Contact',
  'nav.more':'More','nav.search':'Search','nav.cta':"Let's talk",'nav.theme':'Toggle colour theme','nav.menu':'Open menu',
  'hero.role':'I am a',
  'hero.lede':'From problem discovery and solution design to architecture, programming and launch — I build websites, Android and iOS applications and complete software products. On larger projects I bring in specialists and lead the technical direction.',
  'hero.work':'View My Work','hero.resume':'Download Résumé','hero.contact':'Contact Me',
  'hero.services':'Services & pricing',
  'hero.l1':'From idea','hero.l2':'to website, app','hero.l3':'and digital product.','hero.scroll':'Scroll',
  'hero.chip1':'Websites & web apps','hero.chip2':'Mobile applications','hero.chip3':'Idea to launch',
  'hero.chip1v':'Web','hero.chip2v':'Android · iOS','hero.chip3v':'End-to-end',
  'hero.loc':'Remote · International',
  'sec.about':'About','sec.skills':'Capabilities','sec.hybrid':'Product core','sec.experience':'Experience','sec.leadership':'Technical leadership','sec.work':'Selected work',
  'sec.opensource':'Open source','sec.writing':'Writing','sec.services':'Services & pricing',
  'sec.testimonials':'Testimonials','sec.admin':'Admin','sec.contact':'Contact',
  'about.h':'One person, <span class="serif-accent brand-text">from idea to launch</span>.',
  'about.p':'I start with the problem and carry the project through design, architecture, programming and launch — websites, mobile applications and business software that people actually use.',
  'about.journeyEyebrow':'Career path',
  'about.journey':'The journey so far',
  'about.journeyP':'From age eight to today — each stage added a layer to the work: electronics, software, product, automation and artificial intelligence.',
  'skills.h':'A deliberate technology <span class="serif-accent brand-text">ecosystem</span>.',
  'skills.p':'Not a list of everything I have touched — the tools I rely on and the areas where I work in depth. Additional languages and tools follow below, inside this same section.',
  'skill.yrs':'{n}y',
  'proj.cat.Websites & Web Applications':'Websites & Web Applications','proj.cat.Android Applications':'Android Applications',
  'tool.eyebrow':'Skills', 'tool.h':'Additional languages & tools',
  'tool.note':'Used occasionally or at working level — the main stack is in the cards above.',
  'tool.count':'items',
  'hyb.h':'A complete digital product: <span class="serif-accent brand-text">many layers, one system</span>.',
  'hyb.p':'Websites, mobile apps, desktop software, APIs and admin panels together make one product. I design every layer together so the services, the data and the user experience stay consistent.',
  'pal.hybD':'Web, mobile, backend and AI',
  'pal.leadD':'Architecture, team leadership, delivery, documentation and quality',
  'ld.h':'Decisions that are <span class="serif-accent brand-text">expensive to reverse</span>.',
  'ld.p':'The hard part of a large project is not the code — it is choosing the right specialists and keeping decisions, documentation and quality aligned while web, mobile and backend move at once.',
  'xp.h':'From age eight, <span class="serif-accent brand-text">to complete products</span>.',
  'work.h':'Selected <span class="serif-accent brand-text">work</span>.',
  'work.p':'A list of real, public work: websites, applications and robotics — with real names, images and links. Confidential projects are mentioned without details.',
  'work.conf':'Also: several NFT projects, financial and cryptocurrency trading software, and factory automation systems — not published publicly because of client confidentiality.',
  'work.confCta':'See services & pricing',
  'work.ph':'Reserved project slot — name, image and link are added when confirmed',
  'work.phBadge':'Details coming soon',
  'work.view':'View project',
  'work.search':'Search projects, tech, results…','work.all':'All','work.coverAlt':'project diagram','work.projects':'projects','work.explore':'Explore',
  'work.back':'Back to domains','work.results':'Search results','work.caseCursor':'View project',
  'work.domainsAria':'Project domains',
  'work.none1':'No projects match that search.',
  'work.none2':'Try “website”, “Android” or “dashboard”, or clear the search.',
  'gh.h':'Public <span class="serif-accent brand-text">code</span>.',
  'gh.p':'Selected public repositories on GitHub. This is one part of my work — many commercial projects are private.',
  'gh.graph':'Contribution graph','gh.langs':'Language breakdown','gh.activity':'Latest activity',
  'gh.pinned':'Public repositories','gh.sorted':'Sorted by stars','gh.less':'Less','gh.more':'More',
  'gh.livenote':'Data is read live from GitHub when the page opens.',
  'gh.profile':'View GitHub profile',
  'gh.liveOn':'Online — live GitHub data','gh.liveOff':'Offline mode — cached list',
  'gh.statRepos':'Public repositories','gh.statStars':'Stars','gh.statFollowers':'Followers','gh.statUpdated':'Last update',
  'gh.langsTitle':'Language breakdown (by repository)','gh.stars':'stars','gh.updated':'Updated',
  'gh.publicRepo':'Public repository','gh.profileH':'GitHub profile',
  'blog.h':'<span class="serif-accent brand-text">Notes</span> on building software.',
  'blog.p':'Practical notes on software engineering, mobile apps, AI and business software. Click any card to read the full text.',
  'blog.read':'Read note',
  'blog.min':'min',
  'svc.h':'What I can <span class="serif-accent brand-text">build for you</span>.',
  'svc.p':'From a single website to a complete software product. Each service card shows its indicative cost band, and the final number is agreed after the scope is reviewed, before work starts.',
  'svc.price':'Indicative cost band','svc.priceNote':'The final number is agreed after the scope is reviewed.',
  'svc.ctaP':'To start, pick the service you need or describe the problem in the contact form; the first call sets the exact scope and cost.',
  'svc.enquire':'Discuss this service','svc.flag':'Main focus',
  'svc.idea':'Have an idea or a challenge? Let’s build it.',
  'svc.ideap':'Describe it in your own words — you do not need to know which technology it needs.',
  'svc.talk':'Let’s talk',
  'tst.h':'<span class="serif-accent brand-text">References</span> and recommendations.',
  'tst.prev':'Previous testimonial','tst.next':'Next testimonial',
  'tst.empty':'References from past clients and colleagues will be published here with their permission. You can ask for references in the first conversation.',
  'adm.h':'The engine <span class="serif-accent brand-text">room</span>.',
  'adm.p':'Everything on this site is content-managed. Here is the dashboard behind it — role-based auth, live analytics, full CRUD. Sign in to explore the demo.',
  'adm.locked':'Protected area',
  'adm.lockedp':'Authenticated with NextAuth in production. This demo runs entirely client-side — no credentials are transmitted.',
  'adm.login':'Sign in as demo admin','adm.logout':'Sign out',
  'adm.dash':'Dashboard','adm.projects':'Projects','adm.blog':'Blog','adm.exp':'Experience',
  'adm.msgs':'Messages','adm.settings':'Settings','adm.role':'Role: OWNER',
  'ct.h':"Send the <span class=\"serif-accent brand-text\">problem statement</span>.",
  'ct.p':'Describe the problem or idea, the limits and the timing. I read every message.',
  'ct.avail':'Start a project',
  'ct.availp':'Send your idea or problem statement. A first call is a short conversation about whether this is a good fit.',
  'ct.email':'Email','ct.loc':'Location','ct.locv':'Remote · International',
  'ct.resp':'Response time','ct.respv':'Depends on the project',
  'ct.book':'Arrange a first call','ct.bookp':'Write in the form or by email, and we will agree on a time that suits both sides.',
  'ct.elsewhere':'Elsewhere',
  'ct.name':'Name','ct.emaillbl':'Email','ct.company':'Company','ct.budget':'Budget range',
  'ct.need':'What do you need?','ct.details':'Project details','ct.optional':'Optional',
  'ct.namePh':'Ada Lovelace','ct.emailPh':'ada@company.com',
  'ct.msgPh':'What are you building, what is the timeline, and what does success look like?',
  'ct.send':'Send message',
  'ct.errName':'Please tell me your name.','ct.errEmail':'Please enter a valid email address.',
  'ct.errMsg':'A few sentences would really help.',
  'ct.note':'This form opens your email app with the message ready to send. Your details are not stored on this site.',
  'ct.b0':'Not sure yet','ct.b1':'€5k – €15k','ct.b2':'€15k – €50k','ct.b3':'€50k – €150k','ct.b4':'€150k+',
  'ct.t0':'Website or web application','ct.t1':'Mobile application','ct.t2':'Business / management software',
  'ct.t3':'AI or automation','ct.t4':'Desktop software','ct.t5':'Something else',
  'foot.avail':'Have an idea or a problem?','foot.huge':"Let's start.",'foot.start':'Start a project',
  'foot.about':'Technology entrepreneur and digital product builder. I turn ideas and real problems into websites, mobile applications and complete digital products.',
  'foot.news':'Newsletter','foot.newsp':'Occasional technical notes. Subscribe by email; no spam.','foot.join':'Join',
  'foot.explore':'Explore','foot.res':'Resources','foot.connect':'Connect',
  'foot.resume':'Résumé (PDF)','foot.admin':'Admin panel',
  'foot.rights':'No UI framework, no template.','foot.ops':'All systems operational','foot.press':'Press',
  'ai.fab':'Ask AI','ai.title':'Portfolio Assistant','ai.st':'Answers from this site',
  'ai.ph':'Ask about experience, projects, stack…',
  'ai.greet':"Hello — I'm the assistant for this site.<br><br>My answers come from a short, fixed list on this page, and everything runs in your browser. Ask about technologies, projects, experience or how to get in touch.",
  'ai.s1':'Tell me about this developer','ai.s2':'What technologies does he use?',
  'ai.s3':'Show me his work','ai.s4':'Can I start a project with him?','ai.close':'Close assistant',
  'cmdk.ph':'Search sections, projects, actions…',
  'cmdk.nav':'Navigate','cmdk.act':'Actions','cmdk.cs':'Case Studies','cmdk.wr':'Writing',
  'cmdk.move':'navigate','cmdk.select':'select','cmdk.close':'close','cmdk.none':'No results for',
  'pal.home':'Home','pal.homeD':'Return to the top',
  'pal.aboutD':'Story, journey and philosophy','pal.skillsD':'Technology ecosystem',
  'pal.expD':'Professional timeline',  'pal.workD':'Websites and Android applications',
  'pal.ghD':'Public repositories on GitHub',
  'pal.blogD':'Engineering notes',
  'pal.svcD':'Services, cost bands and frequently asked questions','pal.tstD':'References and recommendations',
  'pal.ctD':'Start a conversation',
  'pal.theme':'Toggle theme','pal.themeD':'Switch between dark and light',
  'pal.lang':'تغییر به فارسی','pal.langD':'Switch language to Persian · RTL',
  'pal.ai':'Ask the AI assistant','pal.aiD':'Questions about my work',
  'pal.cv':'Download résumé','pal.cvD':'PDF · updated July 2026',
  'pal.copy':'Copy email address','pal.copyD':'hello@salarhavizari.com',
  'pal.admin':'Open admin panel','pal.adminD':'CMS dashboard demo',
  'skip':'Skip to main content',
  'toast.copied':'Email copied to clipboard','toast.slot':'Slot held','toast.slot2':". Confirm via the form and I'll send a calendar invite.",
  'toast.sent':'Thanks','toast.sent2':'— your message is ready to send.',
  'toast.sub':'Opening your email app to subscribe…',
  'toast.mail':'Opening your email app with your message — press send there.',
  'toast.admin':'Signed in as demo admin — role: OWNER','toast.out':'Signed out',
  'toast.resume':'Opening print-optimised résumé — choose “Save as PDF”.',
  'toast.blog':'Note opened.',
  'toast.lang':'Language switched to English · LTR layout restored',
  'toast.egg':'🎮 Konami unlocked — hire mode engaged.',
  'toast.logo':'Built from scratch: 0 UI libraries · 1 designer · 1 engineer · ∞ espresso',
  'sent':'Email ready','sending':'Preparing…',
  'form.subject':'Project enquiry','form.name':'Name','form.email':'Email','form.company':'Company','form.budget':'Budget','form.type':'Project type',
  'news.subject':'Newsletter subscription','news.body':'Please add this address to the newsletter:',
  'admin.new':'New','admin.write':'Write post','admin.add':'Add role',
  'admin.overview':'Overview','admin.traffic':'Traffic — last 14 days','admin.live':'Live',
  'admin.unread':'2 unread',
  'admin.title':'Title','admin.cat':'Category','admin.year':'Year','admin.status':'Status',
  'admin.read':'Read','admin.company':'Company','admin.role':'Role','admin.period':'Period',
  'admin.stack':'Stack','admin.from':'From','admin.subject':'Subject','admin.when':'When',
  'admin.pub':'Published','admin.draft':'Draft','admin.replied':'Replied','admin.items':'items',
  'admin.sitetitle':'Site title','admin.banner':'Availability banner','admin.cemail':'Contact email',
  'admin.locale':'Default locale','admin.save':'Save changes',
  'admin.k0':'Visitors (30d)','admin.k1':'Avg. session','admin.k2':'Enquiries',
  'admin.k3':'Bounce rate','admin.k4':'Lighthouse',
  'admin.v1':'48,392','admin.v2':'3m 42s','admin.v3':'27','admin.v4':'21.6%','admin.v5':'100',
  'admin.d5':'perfect',
  'admin.m1':'Senior SWE role — L6 opportunity','admin.m2':'Fractional CTO engagement',
  'admin.m3':'Architecture consulting — Azure migration',
  'admin.ago1':'2h ago','admin.ago2':'1d ago','admin.ago3':'3d ago',
  'admin.startup':'Sequoia-backed startup',
  'cs.challenge':'Challenge','cs.research':'Research','cs.design':'Design','cs.development':'Development',
  'cs.architecture':'Architecture','cs.results':'Results','cs.learned':'What I learned','cs.stack':'Stack',
  'cs.discuss':'Discuss a project like this','cs.next':'Next case study',
  'cs.live':'Live demo','cs.close':'Close case study',
};

/* DATA may already hold the Persian tree by the time this runs (see 22-data-fa.js),
   so the English source must come from the pristine snapshot, never from DATA. */
const DATA_EN = DATA_EN_SRC;

/* Each page is a real, pre-rendered locale (index.html = fa, en/index.html = en).
   The page declares which one it is; storage only records a returning visitor's
   preference so we can offer them their language on the canonical URL. */
const PAGE_LOCALE = window.__LOCALE__ || document.documentElement.lang || 'fa';
let locale = PAGE_LOCALE;
window.__T = k => (locale === 'fa' ? (UI_FA[k] ?? EN_UI[k] ?? k) : (EN_UI[k] ?? k));
window.__locale = () => locale;

/* ─────────────────────── swap the whole content tree, then re-render */
function applyLocale(loc, { announce = true } = {}) {
  locale = loc;
  localStorage.setItem('pf-locale', loc);

  const root = document.documentElement;
  root.lang = loc;
  root.dir = loc === 'fa' ? 'rtl' : 'ltr';

  const src = loc === 'fa' ? DATA_FA : DATA_EN;
  Object.keys(DATA).forEach(k => delete DATA[k]);
  Object.assign(DATA, JSON.parse(JSON.stringify(src)));

  const T = window.__T;

  /* ── static chrome */
  $w('#langBtn').textContent = loc === 'fa' ? 'FA' : 'EN';
  $w('#langBtn').setAttribute('aria-label',
    loc === 'fa' ? 'Switch language to English' : 'Switch language to Persian');
  $w('.skip-link').textContent = T('skip');

  // wordmark follows the locale; the /SH monogram stays latin
  $$('.logo-txt').forEach(el => {
    el.innerHTML = (loc === 'fa' ? 'سالار حاویزری' : 'Salar&nbsp;Havizari') +
      (el.closest('.nav') ? '<i> / SH</i>' : '');
  });
  document.title = loc === 'fa'
    ? 'سالار حاویزری — کارآفرین فناوری و سازندهٔ محصولات دیجیتال'
    : 'Salar Havizari — Technology Entrepreneur & Digital Product Builder';

  /* Shared with 51-app-b.js: primary links plus one "More" dropdown. */
  if (window.__renderSiteNav) window.__renderSiteNav(T);

  $w('#cmdBtn').querySelector('span').textContent = T('nav.search');
  $w('#navCta').textContent = T('nav.cta');
  $w('#themeBtn').setAttribute('aria-label', T('nav.theme'));
  $w('#burger').setAttribute('aria-label', T('nav.menu'));
  $w('#cmdkInput').placeholder = T('cmdk.ph');
  $$('.cmdk-foot span').forEach((s, i) => {
    const label = [T('cmdk.move'), T('cmdk.select'), T('cmdk.close')][i];
    if (label) s.lastChild.textContent = ' ' + label;
  });

  /* ── hero */
  $w('#availBadge').textContent = DATA.identity.availability;
  const hl = $$('#heroTitle [data-split]');
  if (hl[0]) hl[0].textContent = T('hero.l1');
  if (hl[1]) hl[1].textContent = T('hero.l2');
  if (hl[2]) hl[2].textContent = T('hero.l3');
  $w('.role-swap > span').textContent = T('hero.role');
  $w('#heroLede').textContent = T('hero.lede');
  const acts = $$('.hero-actions > *');
  if (acts[0]) acts[0].childNodes[0].textContent = T('hero.work') + ' ';
  if (acts[1]) acts[1].lastChild.textContent = ' ' + T('hero.resume');
  if (acts[2]) acts[2].lastChild.textContent = ' ' + T('hero.contact');
  if (acts[3]) acts[3].childNodes[0].textContent = T('hero.services') + ' ';
  $w('.scroll-cue span').textContent = T('hero.scroll');
  const chips = $$('.float-chip');
  [['hero.chip1v','hero.chip1'],['hero.chip2v','hero.chip2'],['hero.chip3v','hero.chip3']]
    .forEach(([v, l], i) => {
      const c = chips[i]; if (!c) return;
      c.lastElementChild.innerHTML = `${T(v)}<small>${T(l)}</small>`;
    });
  $w('.portrait-meta .nm').textContent = DATA.identity.name;
  $w('.portrait-meta .rl').textContent = T('hero.loc');

  /* ── section headers */
  const H = [
    ['#about', 'sec.about', 'about.h', 'about.p'],
    ['#skills', 'sec.skills', 'skills.h', 'skills.p'],
    ['#hybrid', 'sec.hybrid', 'hyb.h', 'hyb.p'],
    ['#leadership', 'sec.leadership', 'ld.h', 'ld.p'],
    ['#experience', 'sec.experience', 'xp.h', null],
    ['#work', 'sec.work', 'work.h', 'work.p'],
    ['#github', 'sec.opensource', 'gh.h', 'gh.p'],
    ['#blog', 'sec.writing', 'blog.h', 'blog.p'],
    ['#services', 'sec.services', 'svc.h', 'svc.p'],
    ['#voices', 'sec.testimonials', 'tst.h', null],
    ['#admin', 'sec.admin', 'adm.h', 'adm.p'],
    ['#contact', 'sec.contact', 'ct.h', 'ct.p'],
  ];
  H.forEach(([sel, eyebrow, head, lede]) => {
    const sec = $(sel); if (!sec) return;
    const eb = sec.querySelector('.eyebrow b'); if (eb) eb.textContent = T(eyebrow);
    const h = sec.querySelector('.section-head h2'); if (h) h.innerHTML = T(head);
    const p = sec.querySelector('.section-head .lede'); if (p && lede) p.textContent = T(lede);
  });

  const secNums = {
    '#about': 'sec.about', '#skills': 'sec.skills', '#hybrid': 'sec.hybrid', '#experience': 'sec.experience', '#leadership': 'sec.leadership',
    '#work': 'sec.work', '#github': 'sec.opensource', '#blog': 'sec.writing',
    '#services': 'sec.services', '#voices': 'sec.testimonials', '#admin': 'sec.admin',
    '#contact': 'sec.contact',
  };
  let secNo = 0;
  Object.entries(secNums).forEach(([sel, key]) => {
    const n = $(sel)?.querySelector('.sec-num');
    if (!n) return;
    // Number the sections that exist, in document order. Counting the full
    // map included #admin (absent from the main page) and shifted every
    // later section up by one. fa keeps its Persian digits and the short
    // labels baked into the Persian page, instead of the longer UI keys.
    secNo += 1;
    const no = String(secNo).padStart(2, '0');
    const faNo = no.replace(/\d/g, d => '۰۱۲۳۴۵۶۷۸۹'[d]);
    const FA_LABELS = {
      '#about': 'درباره', '#skills': 'مهارت‌ها', '#hybrid': 'هستهٔ محصول',
      '#experience': 'تجربه', '#leadership': 'رهبری', '#work': 'نمونه‌کارها',
      '#github': 'متن‌باز', '#blog': 'نوشته‌ها', '#services': 'خدمات',
      '#voices': 'نظرات', '#admin': 'مدیریت', '#contact': 'تماس',
    };
    const EN_LABELS = {
      '#about': 'ABOUT', '#skills': 'SKILLS', '#hybrid': 'PRODUCT CORE',
      '#experience': 'EXPERIENCE', '#leadership': 'LEADERSHIP', '#work': 'WORK',
      '#github': 'OPEN SOURCE', '#blog': 'WRITING', '#services': 'SERVICES',
      '#voices': 'VOICES', '#admin': 'CMS', '#contact': 'CONTACT',
    };
    n.textContent = loc === 'fa'
      ? `${faNo} / ${FA_LABELS[sel] || T(key)}`
      : `${no} / ${EN_LABELS[sel] || T(key).toUpperCase()}`;
  });

  $w('.journey h3').textContent = T('about.journey');
  $w('.journey-head .eyebrow b').textContent = T('about.journeyEyebrow');
  $w('.journey-head .small').textContent = T('about.journeyP');
  $w('#projSearch').placeholder = T('work.search');
  $w('#projSearch').setAttribute('aria-label', T('work.search'));

  /* ── github panel chrome */
  const ghProfileH = $w('#ghProfileH'); if (ghProfileH) ghProfileH.lastChild.textContent = ' ' + T('gh.profileH');
  const ghReposH = $w('#ghReposH'); if (ghReposH) ghReposH.textContent = T('gh.pinned');

  /* ── admin chrome */
  $w('#adminGate h3').textContent = T('adm.locked');
  $w('#adminGate p').textContent = T('adm.lockedp');
  $w('#adminLogin').lastChild.textContent = ' ' + T('adm.login');
  $w('#adminOut').textContent = T('adm.logout');
  $w('.admin-side .who .rl').textContent = T('adm.role');
  $w('.admin-side .who .nm').textContent = DATA.identity.name;

  /* ── contact chrome */
  $w('.avail .t').innerHTML = `<span class="pulse-dot"></span> ${T('ct.avail')}`;
  $w('.avail p').textContent = T('ct.availp');
  const cc = $$('#contact .contact-card');
  [['ct.email', DATA.identity.email], ['ct.loc', T('ct.locv')], ['ct.resp', T('ct.respv')]]
    .forEach(([k, v], i) => {
      if (!cc[i]) return;
      cc[i].querySelector('.k').textContent = T(k);
      cc[i].querySelector('.v').textContent = v;
    });
  const h4s = $$('#contact .h4');
  if (h4s[0]) h4s[0].textContent = T('ct.book');
  if (h4s[1]) h4s[1].textContent = T('ct.elsewhere');
  const bookP = $w('#contact .small'); if (bookP) bookP.textContent = T('ct.bookp');

  const lbl = (id, key, req) => {
    const l = document.querySelector(`label[for="${id}"]`);
    if (l) l.innerHTML = T(key) + (req ? ' <span class="req">*</span>' : '');
  };
  lbl('fName', 'ct.name', true); lbl('fEmail', 'ct.emaillbl', true);
  lbl('fCompany', 'ct.company'); lbl('fBudget', 'ct.budget');
  lbl('fType', 'ct.need'); lbl('fMsg', 'ct.details', true);
  $w('#fName').placeholder = T('ct.namePh');
  $w('#fEmail').placeholder = T('ct.emailPh');
  $w('#fCompany').placeholder = T('ct.optional');
  $w('#fMsg').placeholder = T('ct.msgPh');
  $w('#fBudget').innerHTML = ['ct.b0','ct.b1','ct.b2','ct.b3','ct.b4']
    .map(k => `<option>${T(k)}</option>`).join('');
  $w('#fType').innerHTML = ['ct.t0','ct.t1','ct.t2','ct.t3','ct.t4','ct.t5']
    .map(k => `<option>${T(k)}</option>`).join('');
  const errs = $$('#contactForm .err');
  [T('ct.errName'), T('ct.errEmail'), T('ct.errMsg')].forEach((t, i) => { if (errs[i]) errs[i].textContent = t; });
  $w('#submitBtn').childNodes[0].textContent = T('ct.send') + ' ';
  $w('.form-note span').textContent = T('ct.note');

  /* ── footer */
  $w('.foot-cta .eyebrow b').textContent = T('foot.avail');
  $w('.foot-cta .huge').textContent = T('foot.huge');
  const fbtns = $$('.foot-cta .btn');
  if (fbtns[0]) fbtns[0].textContent = T('foot.start');
  $w('.foot-col p.small').textContent = T('foot.about');
  const fh = $$('.foot-col h5');
  [T('foot.news'), T('foot.explore'), T('foot.res'), T('foot.connect')]
    .forEach((t, i) => { if (fh[i]) fh[i].textContent = t; });
  const newsP = $w('.foot-col p.small + h5') ? null : null;
  const newsIntro = $$('.foot-col .small')[1]; if (newsIntro) newsIntro.textContent = T('foot.newsp');
  $w('#newsForm button').textContent = T('foot.join');
  const fcols = $$('.foot-col');
  if (fcols[1]) [...fcols[1].querySelectorAll('a')].forEach((a, i) => {
    a.textContent = [T('nav.about'), T('nav.skills'), T('nav.experience'), T('nav.work'), T('nav.opensource')][i];
  });
  if (fcols[2]) [...fcols[2].querySelectorAll('a')].forEach((a, i) => {
    a.textContent = [T('nav.writing'), T('nav.services'), T('sec.testimonials'), T('foot.resume'), T('foot.admin')][i];
  });
  $w('.foot-bottom span').innerHTML =
    `© <span id="year">${new Date().getFullYear()}</span> ${DATA.identity.name}. ${T('foot.rights')}`;
  const lh = $w('.foot-bottom .lh');
  lh.innerHTML = `<span class="pulse-dot"></span> ${T('foot.ops')}` +
    `<span style="margin-inline-start:14px;opacity:.6">${T('foot.press')} <kbd>⌘K</kbd></span>`;

  /* ── AI panel chrome */
  $w('#aiFab').lastElementChild.textContent = T('ai.fab');
  $w('#aiFab').setAttribute('aria-label', T('ai.fab'));
  $w('.ai-head .nm').textContent = T('ai.title');
  $w('.ai-head .st').innerHTML = `<span class="pulse-dot" style="width:5px;height:5px"></span> ${T('ai.st')}`;
  $w('#aiInput').placeholder = T('ai.ph');
  $w('#aiClose').setAttribute('aria-label', T('ai.close'));
  $w('#aiSugg').innerHTML = ['ai.s1','ai.s2','ai.s3','ai.s4']
    .map(k => `<button>${T(k)}</button>`).join('');
  $w('#aiBody').innerHTML = '';
  window.__aiReset && window.__aiReset();

  $w('#tstPrev').setAttribute('aria-label', T('tst.prev'));
  $w('#tstNext').setAttribute('aria-label', T('tst.next'));

  /* palette must search the language that is on screen */
  CMD_INDEX_LIVE = buildCmdIndex(T);

  /* ── rebuild every data-driven section */
  window.__render.all();

  if (announce) window.__toast(loc === 'fa' ? UI_FA['toast.lang'] : EN_UI['toast.lang']);
}

window.__applyLocale = applyLocale;
window.__setLocale = loc => applyLocale(loc);

/* ── language switch ────────────────────────────────────────────────────────
   Navigates to the sibling page so the URL, <html lang>, canonical and all
   metadata stay truthful. We swap the DOM first so the change feels instant,
   then follow up with the real navigation (preserving any #hash).            */
function switchLocale() {
  const next = locale === 'fa' ? 'en' : 'fa';
  try { localStorage.setItem('pf-locale', next); } catch (_) {}

  applyLocale(next);                       // instant, optimistic

  const target = (window.__ALT_URL__ || (next === 'en' ? 'en/' : '../')) + location.hash;
  // seam: tests override __navigate to assert intent without a real page load
  const go = window.__navigate || ((u) => location.assign(u));
  setTimeout(() => go(target), 260);
}

$('#langBtn').addEventListener('click', switchLocale);
window.__toggleLang = switchLocale;

/* A returning visitor who prefers the other language: offer, never hijack.
   Silent auto-redirects break the back button and confuse crawlers. */
(() => {
  let pref = null;
  try { pref = localStorage.getItem('pf-locale'); } catch (_) {}
  if (!pref || pref === PAGE_LOCALE) return;
  document.addEventListener('pf:ready', () => {
    const label = pref === 'fa'
      ? 'به فارسی بروید؟'
      : 'View this page in English?';
    setTimeout(() => window.__toast(
      `${label} <button id="langHint" style="text-decoration:underline;font-weight:600;margin-inline-start:8px">` +
      `${pref === 'fa' ? 'بله' : 'Yes'}</button>`), 1400);
    document.addEventListener('click', e => {
      if (e.target && e.target.id === 'langHint') switchLocale();
    });
  }, { once: true });
})();

/* Nothing to re-render on load: the served HTML is already the right language. */

})();
