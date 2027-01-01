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
BASE_URL = "https://hvprofile.loc.cc"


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
app_colors = read("55-tool-colors.js")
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
    "کارآفرین فناوری · سازندهٔ محصولات دیجیتال": "Technology Entrepreneur · Digital Product Builder",
    "در حال آماده‌سازی": "Initialising",
    "سالار حاویزری — خانه": "Salar Havizari — home",
    "خانه": "Home",
    "باز کردن پالت دستورها": "Open command palette",
    "جستجو": "Search",
    "تغییر پوستهٔ رنگی": "Toggle colour theme",
    "پوسته": "Theme",
    "گفتگو کنیم": "Let's talk",
    "باز کردن منو": "Open menu",
    "ناوبری اصلی": "Primary",
    "کارآفرین فناوری و سازندهٔ محصولات دیجیتال": "Technology Entrepreneur & Digital Product Builder",
    "از ایده تا": "From idea",
    "وب‌سایت، اپلیکیشن": "to website, app",
    "و محصول دیجیتال.": "and digital product.",
    "من یک": "I am a",
    "کاوش": "Explore",
    "مشاهدهٔ نمونه‌کارها": "View My Work",
    "خدمات و قیمت‌ها": "Services & pricing",
    "دانلود": "Download",
    "دانلود رزومه": "Download Résumé",
    "سلام بگویید": "Say hello",
    "تماس با من": "Contact Me",
    "پرترهٔ سالار حاویزری، کارآفرین فناوری و سازندهٔ محصولات دیجیتال":
        "Portrait of Salar Havizari, technology entrepreneur and digital product builder",
    "پرترهٔ سالار حاویزری": "Portrait of Salar Havizari",
    "سالار حاویزری": "Salar Havizari",
    "دورکاری · بین‌المللی": "Remote · International",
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
    "درباره در یک نگاه": "About at a glance",
    "مسیر حرفه‌ای": "Career path",
    "مسیری که تا اینجا آمده‌ام": "The journey so far",
    "۰۲ / مهارت‌ها": "02 / SKILLS",
    "توانمندی‌ها": "Capabilities",
    "دسته‌بندی مهارت‌ها": "Skill categories",
    "حوزه‌های تخصصی": "Skill domains",
    "۰۳ / هستهٔ محصول": "03 / PRODUCT CORE",
    "۰۳ / هستهٔ ترکیبی": "03 / HYBRID CORE",
    "۰۴ / تجربه": "04 / EXPERIENCE",
    "هستهٔ محصول": "Product core",
    "هستهٔ ترکیبی": "Hybrid Core",
    "رهبری فنی": "Technical leadership",
    "رهبری": "Leadership",
    "تجربه": "Experience",
    "۰۵ / رهبری": "05 / LEADERSHIP",
    "۰۶ / نمونه‌کارها": "06 / WORK",
    "نمونه‌کارهای منتخب": "Selected work",
    "حوزه‌های پروژه": "Project domains",
    "جستجو در پروژه‌ها و فناوری‌ها…": "Search projects and technologies…",
    "جستجوی پروژه‌ها": "Search projects",
    "۰۷ / متن‌باز": "07 / OPEN SOURCE",
    "پروفایل گیت‌هاب": "GitHub profile",
    "خط زمانی مسیر حرفه‌ای": "Career timeline",
    "مخازن عمومی": "Public repositories",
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
    "۱۱ / تماس": "11 / CONTACT",
    "تماس": "Contact",
    "در حال حاضر در دسترس": "Open to work",
    "کپی": "Copy",
    "ایمیل": "Email",
    "موقعیت": "Location",
    "دورکاری در سراسر جهان": "Remote worldwide",
    "زمان پاسخ‌گویی": "Response time",
    "زمان پاسخ": "Response time",
    "بسته به پروژه · GMT+3": "Varies by project · GMT+3",
    "بسته به پروژه": "Depends on the project",
    "رزرو تماس اولیه": "Book a discovery call",
    "هماهنگی تماس اولیه": "Arrange a first call",
    "در دسترس": "Available",
    "شروع کنیم.": "Let's start.",
    "data-cursor=\"شروع\"": "data-cursor=\"Start\"",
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
    "شروع یک پروژه": "Start a project",
    "ایده یا مسئله‌ای دارید؟": "Have an idea or a problem?",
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
    "پاسخ از محتوای همین سایت": "Answers from this site",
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
    "زبان‌ها و ابزارهای تکمیلی": "Additional languages & tools",
}

# multi-line prose blocks (kept separate so indentation is preserved verbatim)
EN_BLOCKS = [
    ("""          از تحلیل نیاز و طراحی راهکار تا معماری، برنامه‌نویسی و اجرا؛
          وب‌سایت، اپلیکیشن اندروید و iOS و محصولات نرم‌افزاری کامل می‌سازم.
          برای پروژه‌های بزرگ‌تر، متخصصان و تیم را انتخاب می‌کنم
          و راهبری فنی را بر عهده می‌گیرم.""",
     """          From problem discovery and solution design to architecture, programming and launch —
          I build websites, Android and iOS applications and complete software products.
          On larger projects I bring in specialists and lead the technical direction."""),
    ("""یک نفر، <span class="serif-accent brand-text">از ایده تا اجرا</span>.""",
     """One person, <span class="serif-accent brand-text">from idea to launch</span>."""),
    ("""        پروژه را از شناخت مسئله شروع می‌کنم و تا طراحی، معماری، برنامه‌نویسی و اجرا پیش می‌برم —
        وب‌سایت، اپلیکیشن موبایل و نرم‌افزارهای کسب‌وکاری که واقعاً استفاده می‌شوند.
        نگاه من به محصول کامل است: برد، سنسور، کد و کاربر را با هم می‌بینم.""",
     """        I start with the problem and carry the project through design, architecture,
        programming and launch — websites, mobile applications and business software that people actually use.
        I see the whole product: board, sensor, code and user together."""),
    ("""از هشت‌سالگی تا امروز؛ هر مرحله یک لایه به کار اضافه کرده — الکترونیک، نرم‌افزار، محصول، اتوماسیون و هوش مصنوعی.""",
     """From age eight to today — each stage added a layer to the work: electronics, software, product, automation and artificial intelligence."""),
    ("""یک <span class="serif-accent brand-text">زیست‌بوم</span> فناوری سنجیده.""",
     """A deliberate technology <span class="serif-accent brand-text">ecosystem</span>."""),
    ("""        فهرستی از هر چیزی که به آن دست زده‌ام نیست — ابزارهایی است که به آن‌ها تکیه می‌کنم
        و حوزه‌هایی که در آن‌ها عمیق کار می‌کنم. زبان‌ها و ابزارهای تکمیلی در ادامهٔ همین بخش آمده‌اند.""",
     """        Not a list of everything I have touched — the tools I rely on and the areas where I work
        in depth. Additional languages and tools follow below, inside this same section."""),
    ("""تصمیم‌هایی که <span class="serif-accent brand-text">برگشتشان گران</span> است.""",
     """Decisions that are <span class="serif-accent brand-text">expensive to reverse</span>."""),
    ("""        بخش سختِ پروژه‌های بزرگ، کدش نیست — انتخاب درست متخصصان و هماهنگ نگه‌داشتن
        تصمیم‌ها، مستندات و کیفیت است، وقتی وب و موبایل و بک‌اند هم‌زمان جلو می‌روند.""",
     """        The hard part of a large project is not the code — it is choosing the right specialists
        and keeping decisions, documentation and quality aligned while web, mobile and backend move at once."""),
    ("""محصول دیجیتال کامل: <span class="serif-accent brand-text">چند لایه، یک سیستم</span>.""",
     """A complete digital product: <span class="serif-accent brand-text">many layers, one system</span>."""),
    ("""        وب‌سایت، اپ موبایل، دسکتاپ، API و پنل مدیریت با هم یک محصول می‌سازند.
        من همهٔ این لایه‌ها را با هم طراحی می‌کنم تا سرویس‌ها، داده و تجربهٔ کاربر یکپارچه بمانند.""",
     """        Websites, mobile apps, desktop software, APIs and admin panels together make one product.
        I design every layer together so the services, the data and the user experience stay consistent."""),
    ("""از هشت‌سالگی، <span class="serif-accent brand-text">تا محصولات کامل</span>.""",
     """From age eight, <span class="serif-accent brand-text">to complete products</span>."""),
    ("""نمونه‌کارهای <span class="serif-accent brand-text">منتخب</span>.""",
     """Selected <span class="serif-accent brand-text">work</span>."""),
    ("""        فهرستی از کارهای واقعی و قابل نمایش: وب‌سایت‌ها، اپلیکیشن‌ها و رباتیک — با نام، تصویر و لینک واقعی.
        پروژه‌های محرمانه بدون جزئیات ذکر شده‌اند.""",
     """        A list of real, public work: websites, applications and robotics — with real names, images and links.
        Confidential projects are mentioned without details."""),
    ("""کد <span class="serif-accent brand-text">عمومی</span>.""",
     """Public <span class="serif-accent brand-text">code</span>."""),
    ("""        مخزن‌های عمومی انتخاب‌شده در گیت‌هاب. این فقط یک بخش از کار من است —
        بسیاری از پروژه‌های تجاری خصوصی‌اند.""",
     """        Selected public repositories on GitHub. This is one part of my work —
        many commercial projects are private."""),
    ("""یادداشت‌هایی دربارهٔ <span class="serif-accent brand-text">ساخت نرم‌افزار</span>.""",
     """<span class="serif-accent brand-text">Notes</span> on building software."""),
    ("""        یادداشت‌های کاربردی دربارهٔ مهندسی نرم‌افزار، اپلیکیشن موبایل، هوش مصنوعی و نرم‌افزار کسب‌وکار.
        روی هر کارت بزنید و متن کامل را بخوانید.""",
     """        Practical notes on software engineering, mobile apps, AI and business software.
        Click any card to read the full text."""),
    ("""چه چیزی برای شما <span class="serif-accent brand-text">می‌سازم</span>.""",
     """What I can <span class="serif-accent brand-text">build for you</span>."""),
    ("""        از یک وب‌سایت ساده تا یک محصول نرم‌افزاری کامل. بازهٔ راهنمای هزینهٔ هر خدمت روی کارت آن آمده
        و عدد نهایی پس از بررسی دامنه، پیش از شروع کار، تعیین می‌شود.""",
     """        From a single website to a complete software product. Each service card shows its indicative cost band,
        and the final number is agreed after the scope is reviewed, before work starts."""),
    ("""<span class="serif-accent brand-text">معرف‌ها</span> و توصیه‌نامه‌ها.""",
     """<span class="serif-accent brand-text">References</span> and recommendations."""),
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
    ("""        مسئله یا ایده، محدودیت‌ها و زمان‌بندی را بنویسید. همهٔ پیام‌ها را می‌خوانم.""",
     """        Describe the problem or idea, the limits and the timing. I read every message."""),
    ("""          <p>ایده یا شرح مسئله را بفرستید. تماس اولیه گفت‌وگویی کوتاه است دربارهٔ اینکه این کار مناسب هست یا نه.</p>""",
     """          <p>Send your idea or problem statement. A first call is a short conversation about whether this is a good fit.</p>"""),
    ("""<p class="small" style="margin-bottom:12px">در فرم بنویسید یا ایمیل بزنید تا زمانی مناسب هر دو طرف تعیین شود.</p>""",
     """<p class="small" style="margin-bottom:12px">Write in the form or by email, and we will agree on a time that suits both sides.</p>"""),
    ("""<span>این فرم برنامهٔ ایمیل شما را با پیام آماده باز می‌کند. اطلاعات شما در این سایت ذخیره نمی‌شود.</span>""",
     """<span>This form opens your email app with the message ready to send. Your details are not stored on this site.</span>"""),
    ("""<div class="huge" style="margin-bottom:var(--s5)">گفتگو کنیم.</div>""",
     """<div class="huge" style="margin-bottom:var(--s5)">Let's talk.</div>"""),
    ("""          کارآفرین فناوری و سازندهٔ محصولات دیجیتال.
          ایده‌ها و مسائل واقعی را به وب‌سایت، اپلیکیشن موبایل و محصولات دیجیتال کامل تبدیل می‌کنم.""",
     """          Technology entrepreneur and digital product builder.
          I turn ideas and real problems into websites, mobile applications and complete digital products."""),
    ("""<p class="small" style="margin-top:-8px">یادداشت‌های فنی، چند بار در سال. اشتراک از طریق ایمیل؛ بدون هرزنامه.</p>""",
     """<p class="small" style="margin-top:-8px">Occasional technical notes. Subscribe by email; no spam.</p>"""),
    ("""<a href="#about">درباره</a><a href="#skills">مهارت‌ها</a><a href="#experience">تجربه</a>""",
     """<a href="#about">About</a><a href="#skills">Skills</a><a href="#experience">Experience</a>"""),
    ("""<a href="#work">نمونه‌کارها</a><a href="#github">متن‌باز</a>""",
     """<a href="#work">Work</a><a href="#github">Open source</a>"""),
    ("""<a href="#blog">نوشته‌ها</a><a href="#services">خدمات</a><a href="#voices">نظرات</a>""",
     """<a href="#blog">Writing</a><a href="#services">Services & pricing</a><a href="#voices">Testimonials</a>"""),
    ("""<a href="#" id="footResume">رزومه (PDF)</a><a href="#admin">پنل مدیریت</a>""",
     """<a href="#" id="footResume">Résumé (PDF)</a><a href="#admin">Admin panel</a>"""),
    ("""سالار حاویزری. طراحی و ساخته‌شده از صفر.""",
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
    ("<title>سالار حاویزری — کارآفرین فناوری و سازندهٔ محصولات دیجیتال</title>",
     "<title>Salar Havizari — Technology Entrepreneur &amp; Digital Product Builder</title>"),
    ('content="سالار حاویزری — کارآفرین فناوری و سازندهٔ محصولات دیجیتال. وب‌سایت، اپلیکیشن اندروید و iOS، نرم‌افزار ویندوز، سیستم‌های کسب‌وکار و هوش مصنوعی — از ایده تا اجرا."',
     'content="Salar Havizari — technology entrepreneur and digital product builder. Websites, Android and iOS applications, Windows software, business systems and AI — from idea to launch."'),
    ('<meta name="author" content="سالار حاویزری">', '<meta name="author" content="Salar Havizari">'),
    ('content="سالار حاویزری, کارآفرین فناوری, توسعه‌دهنده نرم‌افزار, طراحی وب‌سایت, توسعه وب, اپلیکیشن اندروید, اپلیکیشن iOS, نرم‌افزار سفارشی, سیستم مدیریت کسب‌وکار, CRM, هوش مصنوعی, اتوماسیون, Salar Havizari, software engineer, web developer, mobile app developer"',
     'content="Salar Havizari, technology entrepreneur, software engineer, web developer, mobile app developer, Android, iOS, custom software, business management systems, CRM, AI, automation"'),
    ('<link rel="canonical" href="https://hvprofile.loc.cc/">',
     '<link rel="canonical" href="https://hvprofile.loc.cc/en">'),
    ('<meta property="og:site_name" content="سالار حاویزری">',
     '<meta property="og:site_name" content="Salar Havizari">'),
    ('<meta property="og:title" content="سالار حاویزری — کارآفرین فناوری و سازندهٔ محصولات دیجیتال">',
     '<meta property="og:title" content="Salar Havizari — Technology Entrepreneur &amp; Digital Product Builder">'),
    ('<meta property="og:description" content="ایده‌ها و مسائل واقعی را به وب‌سایت، اپلیکیشن موبایل و محصولات نرم‌افزاری کامل تبدیل می‌کنم — از تحلیل نیاز و طراحی راهکار تا معماری، برنامه‌نویسی و اجرا.">',
     '<meta property="og:description" content="I turn ideas and real problems into websites, mobile applications and complete digital products — from analysis and solution design to architecture, programming and launch.">'),
    ('<meta property="og:url" content="https://hvprofile.loc.cc/">',
     '<meta property="og:url" content="https://hvprofile.loc.cc/en">'),
    ('<meta property="og:image" content="https://hvprofile.loc.cc/og-image-fa.jpg">',
     '<meta property="og:image" content="https://hvprofile.loc.cc/og-image.jpg">'),
    ('<meta property="og:image:alt" content="سالار حاویزری — کارآفرین فناوری و سازندهٔ محصولات دیجیتال">',
     '<meta property="og:image:alt" content="Salar Havizari — Technology Entrepreneur and Digital Product Builder">'),
    ('<meta property="og:locale" content="fa_IR">', '<meta property="og:locale" content="en_US">'),
    ('<meta property="og:locale:alternate" content="en_US">',
     '<meta property="og:locale:alternate" content="fa_IR">'),
    ('<meta property="profile:first_name" content="سالار">',
     '<meta property="profile:first_name" content="Salar">'),
    ('<meta property="profile:last_name" content="حاویزری">',
     '<meta property="profile:last_name" content="Havizari">'),
    ('<meta name="twitter:title" content="سالار حاویزری — کارآفرین فناوری و سازندهٔ محصولات دیجیتال">',
     '<meta name="twitter:title" content="Salar Havizari — Technology Entrepreneur &amp; Digital Product Builder">'),
    ('<meta name="twitter:description" content="وب‌سایت، اپلیکیشن موبایل و محصولات دیجیتال کامل — از ایده تا اجرا.">',
     '<meta name="twitter:description" content="Websites, mobile applications and complete digital products — from idea to launch.">'),
    ('<meta name="twitter:image" content="https://hvprofile.loc.cc/og-image-fa.jpg">',
     '<meta name="twitter:image" content="https://hvprofile.loc.cc/og-image.jpg">'),
    ('<link rel="apple-touch-icon" href="/og-image-fa.jpg">',
     '<link rel="apple-touch-icon" href="/og-image.jpg">'),
]

EN_JSONLD = [
    ('"name": "سالار حاویزری",\n      "alternateName": "Salar Havizari",',
     '"name": "Salar Havizari",\n      "alternateName": "سالار حاویزری",'),
    ('"givenName": "سالار",', '"givenName": "Salar",'),
    ('"familyName": "حاویزری",', '"familyName": "Havizari",'),
    ('"url": "https://hvprofile.loc.cc/",\n      "image": "https://hvprofile.loc.cc/og-image-fa.jpg",',
     '"url": "https://hvprofile.loc.cc/en",\n      "image": "https://hvprofile.loc.cc/og-image.jpg",'),
    ('"jobTitle": "کارآفرین فناوری و سازندهٔ محصولات دیجیتال",',
     '"jobTitle": "Technology Entrepreneur & Digital Product Builder",'),
    ('"description": "ایده‌ها و مسائل واقعی را به وب‌سایت، اپلیکیشن موبایل و محصولات نرم‌افزاری کامل تبدیل می‌کنم؛ از تحلیل نیاز و طراحی راهکار تا معماری، برنامه‌نویسی و اجرا.",',
     '"description": "I turn ideas and real problems into websites, mobile applications and complete software products — from analysis and solution design to architecture, programming and launch.",'),
    ('"knowsLanguage": ["fa","en"]', '"knowsLanguage": ["en","fa"]'),
    ('"url": "https://hvprofile.loc.cc/",\n      "name": "سالار حاویزری",',
     '"url": "https://hvprofile.loc.cc/en",\n      "name": "Salar Havizari",'),
    ('"inLanguage": ["fa","en"]', '"inLanguage": ["en","fa"]'),
    ('"name": "خانه", "item": "https://hvprofile.loc.cc/" }',
     '"name": "Home", "item": "https://hvprofile.loc.cc/en" }'),
    ('"name": "نمونه‌کارها", "item": "https://hvprofile.loc.cc/#work" }',
     '"name": "Work", "item": "https://hvprofile.loc.cc/en#work" }'),
    ('"name": "نوشته‌ها", "item": "https://hvprofile.loc.cc/#blog" }',
     '"name": "Writing", "item": "https://hvprofile.loc.cc/en#blog" }'),
    ('"name": "تماس", "item": "https://hvprofile.loc.cc/#contact" }',
     '"name": "Contact", "item": "https://hvprofile.loc.cc/en#contact" }'),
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
    # the older portrait, shown at the top of the About side column
    alt_profile_src = prefix + manifest["portrait-alt"]["srcset"][-1]["src"]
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
    body = body.replace("MEDIA_PROFILE_ALT", alt_profile_src)
    head = head.replace("MEDIA_PROFILE", profile_src)
    body = body.replace("MEDIA_PROFILE", profile_src)
    body = body.replace("MEDIA_AVATAR", avatar_src)

    boot = (
        f"const EN_UI_EARLY = {EN_UI_SRC};"
        f"window.__LOCALE__='{locale}';"
        f"window.__BASE__='{prefix}';"
        f"window.__ALT_URL__='{'en/' if is_fa else '../'}';"
        + "window.__MEDIA__=" + json.dumps(m, separators=(",", ":")) + ";"
    )

    body = body.replace("__DATA__", boot + "\n" + data_js + "\n" + data_fa)
    body = body.replace("__APP__", app_a + "\n" + app_colors + "\n" + app_b + "\n" + app_i18n)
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
    ("<title>اتاق موتورخانه — پنل مدیریت | سالار حاویزری</title>",
     "<title>The Engine Room — Admin Panel | Salar Havizari</title>"),
    ('content="نسخهٔ نمایشی پنل مدیریت محتوای این سایت: احراز هویت مبتنی بر نقش، تحلیل ترافیک و مدیریت پروژه‌ها، مقالات و پیام‌ها."',
     'content="Demo of the content management panel behind this site: role-based auth, traffic analytics, and management of projects, posts and messages."'),
    ('<link rel="canonical" href="https://hvprofile.loc.cc/admin/">',
     '<link rel="canonical" href="https://hvprofile.loc.cc/en/admin/">'),
    ('content="اتاق موتورخانه — پنل مدیریت"', 'content="The Engine Room — Admin Panel"'),
    ('content="نسخهٔ نمایشی داشبورد مدیریت محتوا."', 'content="Demo of the content management dashboard."'),
    ('<meta property="og:url" content="https://hvprofile.loc.cc/admin/">',
     '<meta property="og:url" content="https://hvprofile.loc.cc/en/admin/">'),
    ('<meta property="og:locale" content="fa_IR">', '<meta property="og:locale" content="en_US">'),
    ('<meta property="og:site_name" content="سالار حاویزری">',
     '<meta property="og:site_name" content="Salar Havizari">'),
    ('<i class="nav-avatar-dot" title="در دسترس"></i>',
     '<i class="nav-avatar-dot" title="Available"></i>'),
    ('<a class="skip-link" href="#main">پرش به محتوا</a>', '<a class="skip-link" href="#main">Skip to content</a>'),
    ('data-cursor="بازگشت" aria-label="سالار حاویزری — بازگشت به سایت"',
     'data-cursor="Back" aria-label="Salar Havizari — back to site"'),
    ('<span class="logo-txt">سالار حاویزری<i> / SH</i></span>',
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
    ('<div><div class="nm">سالار حاویزری</div><div class="rl">نقش: مالک</div></div>',
     '<div><div class="nm">Salar Havizari</div><div class="rl">Role: Owner</div></div>'),
    ('<nav class="admin-nav" id="adminNav" aria-label="بخش‌های مدیریت"></nav>',
     '<nav class="admin-nav" id="adminNav" aria-label="Admin sections"></nav>'),
    ('style="width:100%;margin-top:var(--s5)">خروج</button>',
     'style="width:100%;margin-top:var(--s5)">Sign out</button>'),
    ('<a href="../" class="link-underline">بازگشت به نمونه‌کارها</a>',
     '<a href="../" class="link-underline">Back to the portfolio</a>'),
    ('سالار حاویزری. تمام حقوق محفوظ است. بدون فریم‌ورک رابط کاربری، بدون قالب آماده.',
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
        f"window.__BASE__='{prefix}';"
        f"window.__ALT_URL__='{'../en/admin/' if is_fa else '../../admin/'}';"
        f"window.__PAGE__='admin';"
        + "window.__MEDIA__=" + json.dumps(m, separators=(",", ":")) + ";"
    )
    body = body.replace("__DATA__", boot + "\n" + data_js + "\n" + data_fa)
    body = body.replace("__APP__", app_a + "\n" + app_colors + "\n" + app_b + "\n" + app_i18n)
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
