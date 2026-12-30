"""
Build two real, independently-crawlable pages from site/parts/*:

    index.html      → Persian  (lang=fa dir=rtl)   canonical
    en/index.html   → English  (lang=en dir=ltr)

Each page is fully self-contained and correct on first paint — no JavaScript
is needed for the right language, so crawlers and social scrapers see real
localised HTML at a real URL. The in-page FA/EN switch still works client-side
for instant toggling, and also rewrites the URL to the sibling page.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "site", "parts")
BASE_URL = "https://salarhavizari.com"


def read(name):
    with open(os.path.join(P, name), encoding="utf-8") as f:
        return f.read()


css = read("10-styles.css")
data_js = read("20-data.js")
data_fa = read("22-data-fa.js")
head_tpl = read("30-head.html")
body_tpl = read("40-body.html")
app_a = read("50-app-a.js")
app_b = read("51-app-b.js")
app_i18n = read("52-app-i18n.js")
admin_body_tpl = read("60-admin-body.html")
admin_head_tpl = read("61-admin-head.html")

with open(os.path.join(ROOT, "media", "manifest.json"), encoding="utf-8") as f:
    manifest = json.load(f)

media_js = "window.__MEDIA__=" + json.dumps(manifest, separators=(",", ":")) + ";"

# ── the English strings live in the i18n module; pull them out for the EN page
def extract_obj(src, name):
    i = src.index(f"const {name} = {{")
    start = src.index("{", i)
    depth, j = 0, start
    while j < len(src):
        if src[j] == "{":
            depth += 1
        elif src[j] == "}":
            depth -= 1
            if depth == 0:
                j += 1
                break
        j += 1
    return src[start:j]


EN_UI_SRC = extract_obj(app_i18n, "EN_UI")


# ──────────────────────────────────────────────────────────── EN page copy
# The body template is authored in Persian; these swap it back to English.
# Keys map 1:1 onto EN_UI so nothing can drift.
EN_HTML = {
    "رفتن به محتوای اصلی": "Skip to main content",
    "در حال بارگذاری": "Loading site",
    "توسعه‌دهندهٔ فول‌استک · معمار نرم‌افزار": "Full Stack Developer · Software Architect",
    "در حال آماده‌سازی": "Initialising",
    "سالار حویزری — خانه": "Salar Havizari — home",
    "خانه": "Home",
    "باز کردن پالت دستورها": "Open command palette",
    "جستجو": "Search",
    "تغییر پوستهٔ رنگی": "Toggle colour theme",
    "پوسته": "Theme",
    "گفتگو کنیم": "Let's talk",
    "باز کردن منو": "Open menu",
    "ناوبری اصلی": "Primary",
    "پذیرش پروژه‌های منتخب — سه‌ماههٔ چهارم ۲۰۲۶": "Available for select projects — Q4 2026",
    "از سیلیکون": "From silicon",
    "تا صفحهٔ": "to",
    "نمایش.": "screen.",
    "من یک": "I am a",
    "کاوش": "Explore",
    "مشاهدهٔ نمونه‌کارها": "View My Work",
    "دانلود": "Download",
    "دانلود رزومه": "Download Résumé",
    "سلام بگویید": "Say hello",
    "تماس با من": "Contact Me",
    "پرترهٔ سالار حویزری، توسعه‌دهندهٔ فول‌استک و معمار نرم‌افزار":
        "Portrait of Salar Havizari, full stack developer and software architect",
    "سالار حویزری": "Salar Havizari",
    "استانبول، ترکیه · GMT+3": "Istanbul, Türkiye · GMT+3",
    "۱۰۰ / ۱۰۰": "100 / 100",
    "لایت‌هاوس": "Lighthouse",
    "۶٫۱ هزار ستاره": "6.1k stars",
    "متن‌باز": "Open source",
    "۹۹٫۹۹٪ پایداری": "99.99% uptime",
    "محیط عملیاتی": "Production",
    "اسکرول": "Scroll",
    "۰۱ / درباره": "01 / ABOUT",
    "درباره": "About",
    "بخش‌های درباره": "About sections",
    "مسیری که تا اینجا آمده‌ام": "The journey so far",
    "۰۲ / مهارت‌ها": "02 / SKILLS",
    "توانمندی‌ها": "Capabilities",
    "دسته‌بندی مهارت‌ها": "Skill categories",
    "حوزه‌های تخصصی": "Skill domains",
    "۰۳ / هستهٔ ترکیبی": "03 / HYBRID CORE",
    "۰۴ / تجربه": "04 / EXPERIENCE",
    "هستهٔ ترکیبی": "Hybrid Core",
    "رهبری فنی": "Technical leadership",
    "رهبری": "Leadership",
    "تجربه": "Experience",
    "۰۵ / رهبری": "05 / LEADERSHIP",
    "۰۶ / نمونه‌کارها": "06 / WORK",
    "نمونه‌کارهای منتخب": "Selected work",
    "حوزه‌های پروژه": "Project domains",
    "جستجو در پروژه‌ها، فناوری‌ها، نتایج…": "Search projects, tech, results…",
    "جستجوی پروژه‌ها": "Search projects",
    "۰۷ / متن‌باز": "07 / OPEN SOURCE",
    "نمودار مشارکت": "Contribution graph",
    "خط زمانی مسیر حرفه‌ای": "Career timeline",
    "نقشهٔ حرارتی مشارکت‌های گیت‌هاب در یک سال گذشته":
        "GitHub contribution heatmap for the last year",
    "کمتر": "Less",
    "بیشتر": "More",
    "تفکیک زبان‌ها": "Language breakdown",
    "آخرین فعالیت": "Latest activity",
    "مخازن برگزیده": "Pinned repositories",
    "مرتب‌شده بر اساس ستاره": "Sorted by stars",
    "۰۸ / نوشته‌ها": "08 / WRITING",
    "نوشته‌ها": "Writing",
    "۰۹ / خدمات": "09 / SERVICES",
    "خدمات": "Services",
    "۱۰ / نظرات": "10 / VOICES",
    "نظرات": "Testimonials",
    "نظر قبلی": "Previous testimonial",
    "نظر بعدی": "Next testimonial",
    "انتخاب نظر": "Choose testimonial",
    "۱۱ / مدیریت": "11 / CMS",
    "مدیریت": "Admin",
    "ناحیهٔ محافظت‌شده": "Protected area",
    "ورود": "Sign in",
    "ورود به‌عنوان مدیر نمایشی": "Sign in as demo admin",
    "نقش: مالک": "Role: OWNER",
    "بخش‌های مدیریت": "Admin sections",
    "خروج": "Sign out",
    "۱۲ / تماس": "12 / CONTACT",
    "تماس": "Contact",
    "در حال حاضر در دسترس": "Currently available",
    "کپی": "Copy",
    "ایمیل": "Email",
    "موقعیت": "Location",
    "استانبول، ترکیه · دورکاری در سراسر جهان": "Istanbul, Türkiye · Remote worldwide",
    "زمان پاسخ‌گویی": "Response time",
    "ظرف ۲۴ ساعت · GMT+3": "Within 24 hours · GMT+3",
    "رزرو تماس اولیه": "Book a discovery call",
    "جاهای دیگر": "Elsewhere",
    "نام": "Name",
    "نام و نام خانوادگی": "Ada Lovelace",
    "لطفاً نامتان را بنویسید.": "Please tell me your name.",
    "لطفاً یک ایمیل معتبر وارد کنید.": "Please enter a valid email address.",
    "شرکت": "Company",
    "اختیاری": "Optional",
    "محدودهٔ بودجه": "Budget range",
    "هنوز مطمئن نیستم": "Not sure yet",
    "۵ تا ۱۵ هزار یورو": "€5k – €15k",
    "۱۵ تا ۵۰ هزار یورو": "€15k – €50k",
    "۵۰ تا ۱۵۰ هزار یورو": "€50k – €150k",
    "بیش از ۱۵۰ هزار یورو": "€150k+",
    "به چه چیزی نیاز دارید؟": "What do you need?",
    "توسعهٔ محصول": "Product development",
    "معماری نرم‌افزار": "Software architecture",
    "مهندسی هوش مصنوعی": "AI / LLM engineering",
    "ممیزی کارایی": "Performance audit",
    "مشاوره": "Consulting / advisory",
    "چیز دیگری": "Something else",
    "جزئیات پروژه": "Project details",
    "چه می‌سازید، زمان‌بندی چیست، و موفقیت چه شکلی است؟":
        "What are you building, what is the timeline, and what does success look like?",
    "چند جمله واقعاً کمک می‌کند.": "A few sentences would really help.",
    "این را خالی بگذارید": "Leave this empty",
    "ارسال": "Send",
    "ارسال پیام": "Send message",
    "در دسترس از سه‌ماههٔ چهارم ۲۰۲۶": "Available Q4 2026",
    "شروع": "Start",
    "شروع یک پروژه": "Start a project",
    "خبرنامه": "Newsletter",
    "ایمیل برای خبرنامه": "Email address for newsletter",
    "عضویت": "Join",
    "کاوش": "Explore",
    "مهارت‌ها": "Skills",
    "نمونه‌کارها": "Work",
    "منابع": "Resources",
    "رزومه (PDF)": "Résumé (PDF)",
    "پنل مدیریت": "Admin panel",
    "ارتباط": "Connect",
    "همهٔ سیستم‌ها عملیاتی": "All systems operational",
    "پرسش از هوش مصنوعی": "Ask AI",
    "باز کردن دستیار هوش مصنوعی": "Open AI assistant",
    "دستیار نمونه‌کارها": "Portfolio Assistant",
    "آموزش‌دیده بر کارهای سالار": "Trained on Salar's work",
    "بستن دستیار": "Close assistant",
    "دربارهٔ تجربه، پروژه‌ها، فناوری‌ها بپرسید…": "Ask about experience, projects, stack…",
    "پرسش از دستیار": "Ask the assistant",
    "پالت دستورها": "Command palette",
    "جستجوی بخش‌ها، پروژه‌ها، دستورها…": "Search sections, projects, actions…",
    "نتایج": "Results",
    "حرکت": "navigate",
    "انتخاب": "select",
    "بستن": "close",
    "سیستم نمونه‌کارها": "Portfolio OS",
    "مطالعهٔ موردی": "Case study",
}

# multi-line prose blocks (kept separate so indentation is preserved verbatim)
EN_BLOCKS = [
    ("""          مدار را طراحی می‌کنم، فرم‌ویرش را می‌نویسم، به خط تولید می‌نشانمش
          و داشبوردی می‌سازم که مدیر کارخانه صبح اول وقت از آن تصمیم بگیرد.
          یک نفر، تمام زنجیره — چون شکست‌ها در دلِ ماژول‌ها رخ نمی‌دهند،
          در درزِ میان آن‌ها رخ می‌دهند.""",
     """          I design the board, write the firmware, commission it on the line,
          and build the dashboard a plant manager makes the morning call from.
          One person, the whole chain — because systems rarely fail inside the
          modules. They fail in the seams between them."""),
    ("""یک پشته، <span class="serif-accent brand-text">بدون نقطهٔ تحویل</span>.""",
     """One stack, <span class="serif-accent brand-text">no handoff</span>."""),
    ("""        بیشتر پروژه‌ها جایی می‌شکنند که سخت‌افزار به نرم‌افزار تحویل داده می‌شود.
        من هر دو طرف را می‌سازم تا آن نقطهٔ تحویل اصلاً وجود نداشته باشد.""",
     """        Most projects break where hardware is handed over to software. I build both
        sides, so that handover point never has to exist."""),
    ("""یک <span class="serif-accent brand-text">زیست‌بوم</span> فناوری سنجیده.""",
     """A deliberate technology <span class="serif-accent brand-text">ecosystem</span>."""),
    ("""        فهرستی از هر چیزی که به آن دست زده‌ام نیست — ابزارهایی است که سراغشان می‌روم،
        دلیلش، و اینکه چند سال است هرکدام را تیز می‌کنم.""",
     """        Not a list of everything I have touched — the tools I reach for, why I reach for them,
        and how long I have been sharpening each one."""),
    ("""تصمیم‌هایی که <span class="serif-accent brand-text">برگشتشان گران</span> است.""",
     """Decisions that are <span class="serif-accent brand-text">expensive to reverse</span>."""),
    ("""        بخش سختِ پروژه‌های چندرشته‌ای، کدش نیست — هماهنگ نگه‌داشتن تصمیم‌ها،
        مستندات و کیفیت است، وقتی فرم‌ویر و وب و مدل هم‌زمان جلو می‌روند.""",
     """        The hard part of multi-disciplinary projects is not the code — it is keeping
        decisions, documentation and quality aligned while firmware, web and models all move at once."""),
    ("""مسیر داده: <span class="serif-accent brand-text">سنسور تا مرورگر</span>.""",
     """The data path: <span class="serif-accent brand-text">sensor to browser</span>."""),
    ("""        بیشتر تیم‌ها یک سرِ این زنجیره را می‌شناسند. من هر دو سر را می‌سازم —
        و بیشترِ مشکلات دقیقاً همان‌جا اتفاق می‌افتد که این دو به هم می‌رسند.""",
     """        Most teams know one end of this chain. I build both — and most problems
        happen exactly where the two meet."""),
    ("""هشت سال، <span class="serif-accent brand-text">چهار نقش</span>.""",
     """Eight years, <span class="serif-accent brand-text">four roles</span>."""),
    ("""پروژه‌ها، با <span class="serif-accent brand-text">عدد و مدرک</span>.""",
     """Projects, with <span class="serif-accent brand-text">numbers attached</span>."""),
    ("""        پنجاه پروژه در پنج حوزه — از کنترلر کوره تا فروشگاه هدلس.
        برای دیدن مسئله، تصمیم‌ها و نتیجه، روی هر کارت بزنید.""",
     """        Fifty projects across five domains — from kiln controllers to headless storefronts.
        Open any card for the problem, the decisions and the outcome."""),
    ("""کد <span class="serif-accent brand-text">عمومی</span>.""",
     """Public <span class="serif-accent brand-text">code</span>."""),
    ("""        به‌صورت زنده از API گیت‌هاب — مشارکت‌ها، مخازن و آنچه این هفته منتشر کرده‌ام.""",
     """        Live from the GitHub API — contributions, repositories and what I shipped this week."""),
    ("""گزارش‌های <span class="serif-accent brand-text">پس از حادثه</span>.""",
     """<span class="serif-accent brand-text">Post-mortems</span>."""),
    ("""        تحلیل خرابی‌ها، مصالحه‌های معماری و مواردی که اشتباه تخمین زدم. با کد و عدد.""",
     """        Failure analysis, architecture trade-offs, and the estimates I got wrong. With code and numbers."""),
    ("""مدل‌های <span class="serif-accent brand-text">همکاری</span>.""",
     """Engagement <span class="serif-accent brand-text">models</span>."""),
    ("""        دامنه و قیمت از پیش مشخص. اگر پروژه در تخصص من نباشد،
        همان جلسهٔ اول می‌گویم.""",
     """        Scope and price stated up front. If the work is outside my domain,
        you hear it in the first call."""),
    ("""ارجاع از <span class="serif-accent brand-text">همکاران قبلی</span>.""",
     """References from <span class="serif-accent brand-text">past engagements</span>."""),
    ("""اتاق <span class="serif-accent brand-text">موتورخانه</span>.""",
     """The engine <span class="serif-accent brand-text">room</span>."""),
    ("""        تمام محتوای این سایت از طریق سیستم مدیریت محتوا اداره می‌شود. این هم داشبورد پشت آن —
        احراز هویت مبتنی بر نقش، تحلیل زنده و مدیریت کامل محتوا. برای مشاهدهٔ نسخهٔ نمایشی وارد شوید.""",
     """        Everything on this site is content-managed. Here is the dashboard behind it —
        role-based auth, live analytics, full CRUD. Sign in to explore the demo."""),
    ("""          در محیط عملیاتی با NextAuth احراز هویت می‌شود. این نسخهٔ نمایشی کاملاً سمت کلاینت
          اجرا می‌شود — هیچ اطلاعات ورودی ارسال نمی‌گردد.""",
     """          Authenticated with NextAuth in production. This demo runs entirely client-side —
          no credentials are transmitted."""),
    ("""شرح مسئله را <span class="serif-accent brand-text">بفرستید</span>.""",
     """Send the <span class="serif-accent brand-text">problem statement</span>."""),
    ("""        مسئلهٔ فنی، محدودیت‌ها و زمان‌بندی را بنویسید. پاسخ ظرف یک روز کاری.""",
     """        Describe the technical problem, the constraints and the timeline. Reply within one business day."""),
    ("""          <p>پذیرش دو همکاری جدید برای سه‌ماههٔ چهارم ۲۰۲۶. تماس‌های اولیه رایگان است و هیچ
             فرایند فروشی در کار نیست — فقط گفتگویی دربارهٔ اینکه آیا این همکاری مناسب است یا نه.</p>""",
     """          <p>Taking on two new engagements for Q4 2026. Discovery calls are free and there is no
             sales process — just a conversation about whether this is a good fit.</p>"""),
    ("""<p class="small" style="margin-bottom:12px">۳۰ دقیقه، بدون تعهد. زمانی را که مناسبتان است انتخاب کنید.</p>""",
     """<p class="small" style="margin-bottom:12px">30 minutes, no obligation. Pick a slot that suits you.</p>"""),
    ("""<span>پیام شما در برنامهٔ ایمیل باز می‌شود و مستقیم به صندوق ورودی من می‌رسد. اطلاعات شما هرگز به اشتراک گذاشته یا فروخته نمی‌شود.</span>""",
     """<span>Your message opens in your email app and goes straight to my inbox. Your details are never shared or sold.</span>"""),
    ("""<div class="huge" style="margin-bottom:var(--s5)">گفتگو کنیم.</div>""",
     """<div class="huge" style="margin-bottom:var(--s5)">Let's talk.</div>"""),
    ("""          مهندس سیستم‌های نهفته و توسعه‌دهندهٔ فول‌استک.
          از طراحی برد و فرم‌ویر تا خط لولهٔ داده و رابط کاربری.""",
     """          Embedded systems engineer and full-stack developer.
          From board design and firmware through to the data pipeline and the interface."""),
    ("""<p class="small" style="margin-top:-8px">نوشته‌هایی گاه‌به‌گاه دربارهٔ مهندسی. بدون هرزنامه.</p>""",
     """<p class="small" style="margin-top:-8px">Occasional essays on engineering. No spam, ever.</p>"""),
    ("""<a href="#about">درباره</a><a href="#skills">مهارت‌ها</a><a href="#experience">تجربه</a>""",
     """<a href="#about">About</a><a href="#skills">Skills</a><a href="#experience">Experience</a>"""),
    ("""<a href="#work">نمونه‌کارها</a><a href="#github">متن‌باز</a>""",
     """<a href="#work">Work</a><a href="#github">Open source</a>"""),
    ("""<a href="#blog">نوشته‌ها</a><a href="#services">خدمات</a><a href="#voices">نظرات</a>""",
     """<a href="#blog">Writing</a><a href="#services">Services</a><a href="#voices">Testimonials</a>"""),
    ("""<a href="#" id="footResume">رزومه (PDF)</a><a href="#admin">پنل مدیریت</a>""",
     """<a href="#" id="footResume">Résumé (PDF)</a><a href="#admin">Admin panel</a>"""),
    ("""سالار حویزری. طراحی و ساخته‌شده از صفر.""",
     """Salar Havizari. Designed and built from scratch."""),
    ("""در هر جای سایت <kbd>⌘K</kbd> را بزنید""", """Press <kbd>⌘K</kbd> anywhere"""),
]


def to_english(body: str) -> str:
    out = body
    for fa, en in EN_BLOCKS:
        out = out.replace(fa, en)
    # longest-first so short strings never clobber longer ones
    for fa, en in sorted(EN_HTML.items(), key=lambda kv: -len(kv[0])):
        out = out.replace(fa, en)
    return out


# ────────────────────────────────────────────────────────────── EN <head>
EN_HEAD_SUBS = [
    ('<html lang="fa" dir="rtl" data-theme="dark">', '<html lang="en" dir="ltr" data-theme="dark">'),
    ("<title>سالار حویزری — توسعه‌دهندهٔ فول‌استک و معمار نرم‌افزار</title>",
     "<title>Salar Havizari — Full Stack Developer &amp; Software Architect</title>"),
    ('content="سالار حویزری — مهندس سیستم‌های نهفته و توسعه‌دهندهٔ فول‌استک، مستقر در استانبول. طراحی برد و فرم‌ویر (STM32، ESP32، RISC-V)، اتوماسیون صنعتی (PLC، Modbus، OPC UA)، و لایهٔ نرم‌افزاری روی آن‌ها (Next.js، TypeScript، PostgreSQL، هوش مصنوعی لبه)."',
     'content="Salar Havizari — embedded systems engineer and full-stack developer based in Istanbul. Board and firmware design (STM32, ESP32, RISC-V), industrial automation (PLC, Modbus, OPC UA), and the software layer on top (Next.js, TypeScript, PostgreSQL, edge AI)."'),
    ('<meta name="author" content="سالار حویزری">', '<meta name="author" content="Salar Havizari">'),
    ('content="سالار حویزری, توسعه‌دهنده فول‌استک, معمار نرم‌افزار, برنامه‌نویس React, Next.js, TypeScript, Node.js, سیستم‌های توزیع‌شده, مهندس هوش مصنوعی, برنامه‌نویس استانبول, مشاور معماری نرم‌افزار, طراحی وب, Salar Havizari, full stack developer"',
     'content="Salar Havizari, full stack developer, software architect, creative technologist, React developer, Next.js, TypeScript, Node.js, distributed systems, AI engineer, Istanbul developer, freelance software architect"'),
    ('<link rel="canonical" href="https://salarhavizari.com/">',
     '<link rel="canonical" href="https://salarhavizari.com/en">'),
    ('<meta property="og:site_name" content="سالار حویزری">',
     '<meta property="og:site_name" content="Salar Havizari">'),
    ('<meta property="og:title" content="سالار حویزری — توسعه‌دهندهٔ فول‌استک و معمار نرم‌افزار">',
     '<meta property="og:title" content="Salar Havizari — Full Stack Developer &amp; Software Architect">'),
    ('<meta property="og:description" content="مهندس سیستم‌های نهفته و توسعه‌دهندهٔ فول‌استک. از طراحی مدار و فرم‌ویر تا خط لولهٔ داده و داشبورد عملیاتی.">',
     '<meta property="og:description" content="Embedded systems engineer and full-stack developer. From circuit and firmware design through to the data pipeline and the operations dashboard.">'),
    ('<meta property="og:url" content="https://salarhavizari.com/">',
     '<meta property="og:url" content="https://salarhavizari.com/en">'),
    ('<meta property="og:image" content="https://salarhavizari.com/og-image-fa.jpg">',
     '<meta property="og:image" content="https://salarhavizari.com/og-image.jpg">'),
    ('<meta property="og:image:alt" content="سالار حویزری — توسعه‌دهندهٔ فول‌استک و معمار نرم‌افزار">',
     '<meta property="og:image:alt" content="Salar Havizari — Full Stack Developer and Software Architect">'),
    ('<meta property="og:locale" content="fa_IR">', '<meta property="og:locale" content="en_US">'),
    ('<meta property="og:locale:alternate" content="en_US">',
     '<meta property="og:locale:alternate" content="fa_IR">'),
    ('<meta property="profile:first_name" content="سالار">',
     '<meta property="profile:first_name" content="Salar">'),
    ('<meta property="profile:last_name" content="حویزری">',
     '<meta property="profile:last_name" content="Havizari">'),
    ('<meta name="twitter:title" content="سالار حویزری — توسعه‌دهندهٔ فول‌استک و معمار نرم‌افزار">',
     '<meta name="twitter:title" content="Salar Havizari — Full Stack Developer &amp; Software Architect">'),
    ('<meta name="twitter:description" content="از طراحی برد و فرم‌ویر تا داشبورد عملیاتی. هشت سال، هر دو سرِ زنجیره.">',
     '<meta name="twitter:description" content="From board and firmware design to the operations dashboard. Eight years, both ends of the chain.">'),
    ('<meta name="twitter:image" content="https://salarhavizari.com/og-image-fa.jpg">',
     '<meta name="twitter:image" content="https://salarhavizari.com/og-image.jpg">'),
    ('<link rel="apple-touch-icon" href="/og-image-fa.jpg">',
     '<link rel="apple-touch-icon" href="/og-image.jpg">'),
]

EN_JSONLD = [
    ('"name": "سالار حویزری",\n      "alternateName": "Salar Havizari",',
     '"name": "Salar Havizari",\n      "alternateName": "سالار حویزری",'),
    ('"givenName": "سالار",', '"givenName": "Salar",'),
    ('"familyName": "حویزری",', '"familyName": "Havizari",'),
    ('"url": "https://salarhavizari.com/",\n      "image": "https://salarhavizari.com/og-image-fa.jpg",',
     '"url": "https://salarhavizari.com/en",\n      "image": "https://salarhavizari.com/og-image.jpg",'),
    ('"jobTitle": ["مهندس سیستم‌های نهفته", "مهندس اتوماسیون صنعتی", "توسعه‌دهندهٔ فول‌استک"],',
     '"jobTitle": ["Embedded Systems Engineer", "Industrial Automation Engineer", "Full Stack Developer"],'),
    ('"description": "مهندس سیستم‌های نهفته و اتوماسیون صنعتی، و توسعه‌دهندهٔ فول‌استک. هشت سال کار روی سخت‌افزار، فرم‌ویر و نرم‌افزاری که روی آن‌ها اجرا می‌شود.",',
     '"description": "Embedded systems and industrial automation engineer, and full-stack developer. Eight years across hardware, firmware and the software that runs on top of it.",'),
    ('"addressLocality": "استانبول"', '"addressLocality": "Istanbul"'),
    ('"knowsAbout": ["سیستم‌های نهفته","STM32","ESP32","RISC-V","FreeRTOS","اتوماسیون صنعتی","PLC","Modbus","OPC UA","طراحی PCB","Next.js","TypeScript","PostgreSQL","هوش مصنوعی لبه","TinyML","دسترس‌پذیری"],',
     '"knowsAbout": ["Embedded Systems","STM32","ESP32","RISC-V","FreeRTOS","Industrial Automation","PLC","Modbus","OPC UA","PCB Design","Next.js","TypeScript","PostgreSQL","Edge AI","TinyML","Accessibility"],'),
    ('"knowsLanguage": ["fa","en","tr"],', '"knowsLanguage": ["en","fa","tr"],'),
    ('"name": "مهندسی کامپیوتر"', '"name": "Computer Engineering"'),
    ('"url": "https://salarhavizari.com/",\n      "name": "سالار حویزری",',
     '"url": "https://salarhavizari.com/en",\n      "name": "Salar Havizari",'),
    ('"description": "نمونه‌کارهای سالار حویزری — سیستم‌های نهفته، اتوماسیون صنعتی و توسعهٔ فول‌استک.",',
     '"description": "Portfolio of Salar Havizari — embedded systems, industrial automation and full-stack development.",'),
    ('"inLanguage": ["fa","en"],', '"inLanguage": ["en","fa"],'),
    ('"name": "سالار حویزری — مهندسی و معماری نرم‌افزار",',
     '"name": "Salar Havizari — Software Engineering & Architecture",'),
    ('"serviceType": ["توسعهٔ وب","معماری نرم‌افزار","راهکارهای هوش مصنوعی","مشاورهٔ فنی","طراحی رابط و تجربهٔ کاربری"],',
     '"serviceType": ["Web Development","Software Architecture","AI Solutions","Technical Consulting","UI/UX Design"],'),
    ('"name": "خانه", "item": "https://salarhavizari.com/" }',
     '"name": "Home", "item": "https://salarhavizari.com/en" }'),
    ('"name": "نمونه‌کارها", "item": "https://salarhavizari.com/#work" }',
     '"name": "Work", "item": "https://salarhavizari.com/en#work" }'),
    ('"name": "نوشته‌ها", "item": "https://salarhavizari.com/#blog" }',
     '"name": "Writing", "item": "https://salarhavizari.com/en#blog" }'),
    ('"name": "تماس", "item": "https://salarhavizari.com/#contact" }',
     '"name": "Contact", "item": "https://salarhavizari.com/en#contact" }'),
]


def build(locale: str) -> str:
    is_fa = locale == "fa"
    head = head_tpl
    body = body_tpl

    if not is_fa:
        for a, b in EN_HEAD_SUBS + EN_JSONLD:
            if a not in head:
                raise SystemExit(f"[build] EN head substitution missed:\n  {a[:90]}")
            head = head.replace(a, b)
        body = to_english(body)
        # EN page: toggle shows the language you'd switch TO
        body = body.replace(
            '<button class="icon-btn lang-btn" id="langBtn" aria-label="Switch language to English">FA</button>',
            '<button class="icon-btn lang-btn" id="langBtn" aria-label="تغییر زبان به فارسی">EN</button>')

    # asset paths: the EN page lives one directory down
    prefix = "" if is_fa else "../"
    profile_src = prefix + manifest["profile"]["srcset"][-1]["src"]
    # The header avatar is a small circular crop. Prefer a dedicated
    # 'avatar-me' asset when one exists; otherwise fall back to the smallest
    # portrait variant so the nav never ships a 768px image for a 34px slot.
    if "avatar-me" in manifest:
        avatar_src = prefix + manifest["avatar-me"]["srcset"][0]["src"]
    else:
        avatar_src = prefix + manifest["profile"]["srcset"][0]["src"]

    m = json.loads(json.dumps(manifest))
    if not is_fa:
        for entry in m.values():
            if "src" in entry:
                entry["src"] = prefix + entry["src"]
            for v in entry.get("srcset", []):
                v["src"] = prefix + v["src"]

    head = head.replace("__CSS__", css)
    head = head.replace("MEDIA_PROFILE", profile_src)
    body = body.replace("MEDIA_PROFILE", profile_src)
    body = body.replace("MEDIA_AVATAR", avatar_src)

    boot = (
        f"const EN_UI_EARLY = {EN_UI_SRC};"
        f"window.__LOCALE__='{locale}';"
        f"window.__ALT_URL__='{'en/' if is_fa else '../'}';"
        + "window.__MEDIA__=" + json.dumps(m, separators=(",", ":")) + ";"
    )

    body = body.replace("__DATA__", boot + "\n" + data_js + "\n" + data_fa)
    body = body.replace("__APP__", app_a + "\n" + app_b + "\n" + app_i18n)
    return head + body


def verify(html: str, locale: str, path: str):
    problems = []
    if "__CSS__" in html or "__DATA__" in html or "__APP__" in html:
        problems.append("unreplaced build token")
    if "MEDIA_PROFILE" in html or "MEDIA_AVATAR" in html:
        problems.append("unreplaced media token")
    if html.count("<body") != 1:
        problems.append("body tag count")

    # A dropped comma in a data file (easy to do when rewriting copy) produces
    # a page that serves HTTP 200 and renders the shell, but every JS-rendered
    # section is empty. Catch it here rather than three steps later in the
    # browser tests: node parses the inlined bundle without executing it.
    import re as _re
    import subprocess as _sp
    import tempfile as _tf
    # Match the opening tag too: the type lives there, not in the body, so
    # filtering on the content alone kept JSON-LD in and produced a false alarm.
    blocks = _re.findall(r"<script([^>]*)>(.*?)</script>", html, _re.S)
    js = "\n;\n".join(body for attrs, body in blocks
                      if "json" not in attrs.lower()
                      and "speculationrules" not in attrs.lower()
                      and "src=" not in attrs.lower())
    with _tf.NamedTemporaryFile("w", suffix=".js", delete=False,
                                encoding="utf-8") as fh:
        fh.write(js)
        tmp = fh.name
    try:
        r = _sp.run(["node", "--check", tmp], capture_output=True, text=True)
        if r.returncode != 0:
            first = next((ln for ln in r.stderr.splitlines()
                          if "Error" in ln or "^" in ln), r.stderr[:120])
            problems.append(f"javascript syntax error ({first.strip()[:90]})")
    except FileNotFoundError:
        pass                      # node unavailable — skip rather than fail
    finally:
        os.unlink(tmp)

    want_lang = f'lang="{locale}"'
    if want_lang not in html.split("<head>")[0]:
        problems.append(f"missing {want_lang}")

    # every referenced local asset must exist on disk
    base = os.path.dirname(path)
    for url in set(re.findall(r'(?:src|href)="((?:\.\./)?media/[^"]+)"', html)):
        if not os.path.exists(os.path.normpath(os.path.join(base, url))):
            problems.append(f"missing asset {url}")

    # the visible document must not mix languages
    doc = html.split("<script>")[0]
    has_fa = bool(re.search(r"[\u0600-\u06FF]", doc))
    if locale == "fa" and not has_fa:
        problems.append("fa page has no Persian")
    if locale == "en":
        for leak in ["ساختن تجربه‌های", "نمونه‌کارها</a>", "گفتگو کنیم", "در حال آماده‌سازی"]:
            if leak in doc:
                problems.append(f"Persian leak in EN page: {leak}")
    return problems


# Persian → English for the standalone admin page chrome. The panel's own
# strings are handled at runtime by 52-app-i18n.js; these are the parts baked
# into the document.
EN_ADMIN_SUBS = [
    ('<html lang="fa" dir="rtl"', '<html lang="en" dir="ltr"'),
    ("<title>اتاق موتورخانه — پنل مدیریت | سالار حویزری</title>",
     "<title>The Engine Room — Admin Panel | Salar Havizari</title>"),
    ('content="نسخهٔ نمایشی پنل مدیریت محتوای این سایت: احراز هویت مبتنی بر نقش، تحلیل ترافیک و مدیریت پروژه‌ها، مقالات و پیام‌ها."',
     'content="Demo of the content management panel behind this site: role-based auth, traffic analytics, and management of projects, posts and messages."'),
    ('<link rel="canonical" href="https://salarhavizari.com/admin/">',
     '<link rel="canonical" href="https://salarhavizari.com/en/admin/">'),
    ('content="اتاق موتورخانه — پنل مدیریت"', 'content="The Engine Room — Admin Panel"'),
    ('content="نسخهٔ نمایشی داشبورد مدیریت محتوا."', 'content="Demo of the content management dashboard."'),
    ('<meta property="og:url" content="https://salarhavizari.com/admin/">',
     '<meta property="og:url" content="https://salarhavizari.com/en/admin/">'),
    ('<meta property="og:locale" content="fa_IR">', '<meta property="og:locale" content="en_US">'),
    ('<meta property="og:site_name" content="سالار حویزری">',
     '<meta property="og:site_name" content="Salar Havizari">'),
    ('<i class="nav-avatar-dot" title="در دسترس"></i>',
     '<i class="nav-avatar-dot" title="Available"></i>'),
    ('<a class="skip-link" href="#main">پرش به محتوا</a>', '<a class="skip-link" href="#main">Skip to content</a>'),
    ('data-cursor="بازگشت" aria-label="سالار حویزری — بازگشت به سایت"',
     'data-cursor="Back" aria-label="Salar Havizari — back to site"'),
    ('<span class="logo-txt">سالار حویزری<i> / SH</i></span>',
     '<span class="logo-txt">Salar Havizari<i> / SH</i></span>'),
    ('<span>بازگشت به سایت</span>', '<span>Back to site</span>'),
    ('data-cursor="پوسته" aria-label="تغییر پوستهٔ رنگی"', 'data-cursor="Theme" aria-label="Toggle colour theme"'),
    ('data-cursor="گفتگو کنیم"\n         style="margin-inline-start:4px">گفتگو کنیم</a>',
     'data-cursor="Let\u2019s talk"\n         style="margin-inline-start:4px">Let\u2019s talk</a>'),
    ('<nav class="crumbs" aria-label="مسیر صفحه">', '<nav class="crumbs" aria-label="Breadcrumb">'),
    ('<a href="../">خانه</a>', '<a href="../">Home</a>'),
    ('<span aria-current="page">اتاق موتورخانه</span>', '<span aria-current="page">The Engine Room</span>'),
    ('اتاق <span class="serif-accent brand-text">موتورخانه</span>.',
     'The <span class="serif-accent brand-text">Engine Room</span>.'),
    ("""        تمام محتوای این سایت از طریق سیستم مدیریت محتوا اداره می‌شود. این هم داشبورد پشت آن —
        احراز هویت مبتنی بر نقش، تحلیل زنده و مدیریت کامل محتوا. برای مشاهدهٔ نسخهٔ نمایشی وارد شوید.""",
     """        Every piece of content on this site is managed through a CMS. This is the dashboard behind it —
        role-based authentication, live analytics and full content management. Sign in to view the demo."""),
    ('<h3 class="h3">ناحیهٔ محافظت‌شده</h3>', '<h3 class="h3">Protected area</h3>'),
    ("""          در محیط عملیاتی با NextAuth احراز هویت می‌شود. این نسخهٔ نمایشی کاملاً سمت کلاینت
          اجرا می‌شود — هیچ اطلاعات ورودی ارسال نمی‌گردد.""",
     """          In production this authenticates through NextAuth. This demo runs entirely client-side —
          no credentials are transmitted."""),
    ('data-cursor="ورود">', 'data-cursor="Sign in">'),
    ('          ورود به‌عنوان مدیر نمایشی', '          Sign in as demo admin'),
    ('<div><div class="nm">سالار حویزری</div><div class="rl">نقش: مالک</div></div>',
     '<div><div class="nm">Salar Havizari</div><div class="rl">Role: Owner</div></div>'),
    ('<nav class="admin-nav" id="adminNav" aria-label="بخش‌های مدیریت"></nav>',
     '<nav class="admin-nav" id="adminNav" aria-label="Admin sections"></nav>'),
    ('style="width:100%;margin-top:var(--s5)">خروج</button>',
     'style="width:100%;margin-top:var(--s5)">Sign out</button>'),
    ('<a href="../" class="link-underline">بازگشت به نمونه‌کارها</a>',
     '<a href="../" class="link-underline">Back to the portfolio</a>'),
    ('سالار حویزری. تمام حقوق محفوظ است. بدون فریم‌ورک رابط کاربری، بدون قالب آماده.',
     'Salar Havizari. All rights reserved. No UI framework, no template.'),
    ('<i class="pulse-dot" aria-hidden="true"></i> همهٔ سیستم‌ها عملیاتی',
     '<i class="pulse-dot" aria-hidden="true"></i> All systems operational'),
    ('<div class="toast" id="toast" role="status" aria-live="polite"></div>',
     '<div class="toast" id="toast" role="status" aria-live="polite"></div>'),
]


def build_admin(locale: str) -> str:
    """The admin demo as a standalone page.

    It reuses the same stylesheet, data and application bundle as the main
    site, so the panel behaves identically — only the surrounding document
    differs. Kept out of the sitemap and marked noindex: a control panel is
    not content, and an indexed /admin URL invites probing.
    """
    is_fa = locale == "fa"
    head = admin_head_tpl
    body = admin_body_tpl

    if not is_fa:
        for a, b in EN_ADMIN_SUBS:
            if a not in head and a not in body:
                raise SystemExit(f"[build] EN admin substitution missed:\n  {a[:90]}")
            head = head.replace(a, b)
            body = body.replace(a, b)
        body = body.replace(
            '<button class="icon-btn lang-btn" id="langBtn" aria-label="Switch language to English">FA</button>',
            '<button class="icon-btn lang-btn" id="langBtn" aria-label="تغییر زبان به فارسی">EN</button>')

    # /admin/ and /en/admin/ both sit one directory below their locale root
    prefix = "../" if is_fa else "../../"
    if "avatar-me" in manifest:
        avatar_src = prefix + manifest["avatar-me"]["srcset"][0]["src"]
    else:
        avatar_src = prefix + manifest["profile"]["srcset"][0]["src"]

    m = json.loads(json.dumps(manifest))
    for entry in m.values():
        if "src" in entry:
            entry["src"] = prefix + entry["src"]
        for v in entry.get("srcset", []):
            v["src"] = prefix + v["src"]

    head = head.replace("__CSS__", css)
    body = body.replace("MEDIA_AVATAR", avatar_src)

    boot = (
        f"const EN_UI_EARLY = {EN_UI_SRC};"
        f"window.__LOCALE__='{locale}';"
        f"window.__ALT_URL__='{'../en/admin/' if is_fa else '../../admin/'}';"
        f"window.__PAGE__='admin';"
        + "window.__MEDIA__=" + json.dumps(m, separators=(",", ":")) + ";"
    )
    body = body.replace("__DATA__", boot + "\n" + data_js + "\n" + data_fa)
    body = body.replace("__APP__", app_a + "\n" + app_b + "\n" + app_i18n)
    return head + body


def verify_admin(doc: str, locale: str):
    problems = []
    if "__CSS__" in doc or "__DATA__" in doc or "__APP__" in doc:
        problems.append("unreplaced build token")
    if "MEDIA_AVATAR" in doc:
        problems.append("unreplaced media token")
    if 'name="robots" content="noindex' not in doc:
        problems.append("admin page must be noindex")
    if f'lang="{locale}"' not in doc.split("<head>")[0]:
        problems.append("wrong lang attribute")
    if locale == "en":
        head = doc.split("<script>")[0]
        # The language toggle's aria-label is Persian on purpose: it names the
        # language the reader would switch to. Everything else must be English.
        head = head.replace('aria-label="تغییر زبان به فارسی"', "")
        if re.search(r"[\u0600-\u06FF]", head):
            problems.append("Persian leak in EN admin chrome")
    if 'id="adminGate"' not in doc or 'id="adminShell"' not in doc:
        problems.append("admin panel markup missing")
    return problems


pages = [("fa", os.path.join(ROOT, "index.html")),
         ("en", os.path.join(ROOT, "en", "index.html"))]

admin_pages = [("fa", os.path.join(ROOT, "admin", "index.html")),
               ("en", os.path.join(ROOT, "en", "admin", "index.html"))]

for locale, path in pages:
    html = build(locale)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    issues = verify(html, locale, path)
    rel = os.path.relpath(path, ROOT)
    status = "OK" if not issues else str(issues)
    # bytes on disk, not characters — Persian is multi-byte UTF-8
    kb = os.path.getsize(path) / 1024
    print(f"{rel:<16} {kb:7.1f} KB   {locale}   {status}")

for locale, path in admin_pages:
    html = build_admin(locale)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    issues = verify_admin(html, locale)
    rel = os.path.relpath(path, ROOT)
    kb = os.path.getsize(path) / 1024
    print(f"{rel:<16} {kb:7.1f} KB   {locale}   {'OK' if not issues else str(issues)}")

# ── sitemap covering both pages
sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemap.org/schemas/sitemap/0.9"'.replace("sitemap.org", "sitemaps.org"),
           '        xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for loc, url in (("fa", f"{BASE_URL}/"), ("en", f"{BASE_URL}/en")):
    sitemap += [
        "  <url>", f"    <loc>{url}</loc>",
        f'    <xhtml:link rel="alternate" hreflang="fa" href="{BASE_URL}/"/>',
        f'    <xhtml:link rel="alternate" hreflang="en" href="{BASE_URL}/en"/>',
        f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE_URL}/"/>',
        "    <changefreq>monthly</changefreq>",
        f"    <priority>{'1.0' if loc == 'fa' else '0.9'}</priority>",
        "  </url>",
    ]
sitemap.append("</urlset>")
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write("\n".join(sitemap) + "\n")
print("sitemap.xml      generated (2 urls, reciprocal hreflang)")
