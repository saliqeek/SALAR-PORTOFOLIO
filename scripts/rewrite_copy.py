# -*- coding: utf-8 -*-
"""
Rewrite the marketing-voiced copy into engineering-documentation voice.

Scope (deliberately narrow): only the strings that made a claim about value
instead of stating a fact. The skills, projects, leadership and hybrid sections
were already written in technical voice and are left untouched — rewriting
those would risk losing accuracy for no gain.

The rule applied to every string here:
  - no adjectives that cannot be measured ("meaningful", "creative", "amazing")
  - no invitation language ("let's build something worth building")
  - state the mechanism or the number, then stop
  - keep every claim falsifiable

Run:  python3 scripts/rewrite_copy.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ─────────────────────────────────────────────── Persian UI strings (22-data-fa.js)
FA = [
    # section headings — a heading should name the section, not sell it
    ("'about.h': 'مهندسی که <span class=\"serif-accent brand-text\">درز</span> ندارد.',",
     "'about.h': 'یک پشته، <span class=\"serif-accent brand-text\">بدون نقطهٔ تحویل</span>.',"),

    ("'hyb.h': 'جایی که سخت‌افزار به <span class=\"serif-accent brand-text\">وب</span> می‌رسد.',",
     "'hyb.h': 'مسیر داده: <span class=\"serif-accent brand-text\">سنسور تا مرورگر</span>.',"),

    ("'ld.h': 'فراتر از <span class=\"serif-accent brand-text\">نوشتن کد</span>.',",
     "'ld.h': 'تصمیم‌هایی که <span class=\"serif-accent brand-text\">برگشتشان گران</span> است.',"),

    ("'xp.h': 'هشت سال، چهار فصل، <span class=\"serif-accent brand-text\">یک وسواس</span>.',",
     "'xp.h': 'هشت سال، <span class=\"serif-accent brand-text\">چهار نقش</span>.',"),

    ("'work.h': 'محصولاتی با <span class=\"serif-accent brand-text\">سند و مدرک</span>.',",
     "'work.h': 'پروژه‌ها، با <span class=\"serif-accent brand-text\">عدد و مدرک</span>.',"),

    ("'gh.h': 'ساخته‌شده در <span class=\"serif-accent brand-text\">ملأ عام</span>.',",
     "'gh.h': 'کد <span class=\"serif-accent brand-text\">عمومی</span>.',"),

    ("'blog.h': 'یادداشت‌هایی از <span class=\"serif-accent brand-text\">محیط عملیاتی</span>.',",
     "'blog.h': 'گزارش‌های <span class=\"serif-accent brand-text\">پس از حادثه</span>.',"),
    ("'blog.p': 'نوشته‌هایی دربارهٔ تصمیم‌هایی که از آنچه به‌نظر می‌رسیدند سخت‌تر بودند — و آن‌هایی که اشتباه کردم.',",
     "'blog.p': 'تحلیل خرابی‌ها، مصالحه‌های معماری و مواردی که اشتباه تخمین زدم. با کد و عدد.',"),

    ("'svc.h': 'چگونه می‌توانیم <span class=\"serif-accent brand-text\">با هم کار کنیم</span>.',",
     "'svc.h': 'مدل‌های <span class=\"serif-accent brand-text\">همکاری</span>.',"),
    ("'svc.p': 'دامنهٔ شفاف، قیمت شفاف. هر همکاری با گفتگویی آغاز می‌شود دربارهٔ اینکه آیا واقعاً من فرد مناسبی برای آن هستم یا نه.',",
     "'svc.p': 'دامنه و قیمت از پیش مشخص. اگر پروژه در تخصص من نباشد، همان جلسهٔ اول می‌گویم.',"),

    ("'tst.h': 'کار کردن با من <span class=\"serif-accent brand-text\">چگونه است</span>.',",
     "'tst.h': 'ارجاع از <span class=\"serif-accent brand-text\">همکاران قبلی</span>.',"),

    ("'ct.h': 'بیایید چیزی بسازیم که <span class=\"serif-accent brand-text\">ارزش ساختن</span> دارد.',",
     "'ct.h': 'شرح مسئله را <span class=\"serif-accent brand-text\">بفرستید</span>.',"),
    ("'ct.p': 'بگویید روی چه کار می‌کنید. به هر درخواست جدی ظرف یک روز کاری پاسخ می‌دهم.',",
     "'ct.p': 'مسئلهٔ فنی، محدودیت‌ها و زمان‌بندی را بنویسید. پاسخ ظرف یک روز کاری.',"),
    ("'ct.availp': 'پذیرش دو همکاری جدید برای سه‌ماههٔ چهارم ۲۰۲۶. تماس‌های اولیه رایگان است و هیچ فرایند فروشی در کار نیست — فقط گفتگویی دربارهٔ اینکه آیا این همکاری مناسب است یا نه.',",
     "'ct.availp': 'دو ظرفیت آزاد برای سه‌ماههٔ چهارم ۲۰۲۶. جلسهٔ اول ۳۰ دقیقه، رایگان، فنی: بررسی می‌کنیم مسئله حل‌شدنی هست و آیا من نفر درستش هستم.',"),

    # footer
    ("'foot.huge': 'گفتگو کنیم.',",
     "'foot.huge': 'شروع کنیم.',"),
    ("'foot.about': 'توسعه‌دهندهٔ فول‌استک، معمار نرم‌افزار و فناور خلاق. سازندهٔ تجربه‌های دیجیتالی که اهمیت دارند.',",
     "'foot.about': 'مهندس سیستم‌های نهفته و توسعه‌دهندهٔ فول‌استک. از طراحی برد و فرم‌ویر تا خط لولهٔ داده و رابط کاربری.',"),
    ("'foot.newsp': 'نوشته‌هایی گاه‌به‌گاه دربارهٔ مهندسی. بدون هرزنامه.',",
     "'foot.newsp': 'یادداشت فنی، چند بار در سال. بدون هرزنامه، لغو اشتراک با یک کلیک.',"),
    ("'foot.rights': 'تمام حقوق محفوظ است. طراحی و ساخته‌شده از صفر.',",
     "'foot.rights': 'تمام حقوق محفوظ است. بدون فریم‌ورک رابط کاربری، بدون قالب آماده.',"),
]

# ─────────────────────────────────────────────────── English UI (52-app-i18n.js)
EN = [
    ("'about.h':'Engineering without a <span class=\"serif-accent brand-text\">seam</span>.',",
     "'about.h':'One stack, <span class=\"serif-accent brand-text\">no handoff</span>.',"),

    ("'hyb.h':'Where hardware meets <span class=\"serif-accent brand-text\">the web</span>.',",
     "'hyb.h':'The data path: <span class=\"serif-accent brand-text\">sensor to browser</span>.',"),

    ("'ld.h':'Beyond <span class=\"serif-accent brand-text\">writing code</span>.',",
     "'ld.h':'Decisions that are <span class=\"serif-accent brand-text\">expensive to reverse</span>.',"),

    ("'xp.h':'Eight years, four chapters, <span class=\"serif-accent brand-text\">one obsession</span>.',",
     "'xp.h':'Eight years, <span class=\"serif-accent brand-text\">four roles</span>.',"),

    ("'work.h':'Products with <span class=\"serif-accent brand-text\">receipts</span>.',",
     "'work.h':'Projects, with <span class=\"serif-accent brand-text\">numbers attached</span>.',"),

    ("'gh.h':'Built in <span class=\"serif-accent brand-text\">public</span>.',",
     "'gh.h':'Public <span class=\"serif-accent brand-text\">code</span>.',"),

    ("'blog.h':'Notes from <span class=\"serif-accent brand-text\">production</span>.',",
     "'blog.h':'<span class=\"serif-accent brand-text\">Post-mortems</span>.',"),
    ("'blog.p':'Essays about the decisions that were harder than they looked — and the ones I got wrong.',",
     "'blog.p':'Failure analysis, architecture trade-offs, and the estimates I got wrong. With code and numbers.',"),

    ("'svc.h':'How we can <span class=\"serif-accent brand-text\">work together</span>.',",
     "'svc.h':'Engagement <span class=\"serif-accent brand-text\">models</span>.',"),
    ("'svc.p':'Transparent scope, transparent pricing. Every engagement starts with a conversation about whether I am actually the right person for it.',",
     "'svc.p':'Scope and price stated up front. If the work is outside my domain, you hear it in the first call.',"),

    ("'tst.h':'What it is like to <span class=\"serif-accent brand-text\">work with me</span>.',",
     "'tst.h':'References from <span class=\"serif-accent brand-text\">past engagements</span>.',"),

    ('\'ct.h\':"Let\'s build something <span class=\\"serif-accent brand-text\\">worth building</span>.",',
     '\'ct.h\':"Send the <span class=\\"serif-accent brand-text\\">problem statement</span>.",'),
    ("'ct.p':'Tell me what you are working on. I reply to every serious enquiry within one business day.',",
     "'ct.p':'Describe the technical problem, the constraints and the timeline. Reply within one business day.',"),
    ("'ct.availp':'Taking on two new engagements for Q4 2026. Discovery calls are free and there is no sales process — just a conversation about whether this is a good fit.',",
     "'ct.availp':'Two slots open for Q4 2026. First call is 30 minutes, free, technical: we establish whether the problem is tractable and whether I am the right person for it.',"),

    ('\'foot.huge\':"Let\'s talk.",', '\'foot.huge\':"Let\'s start.",'),
    ("'foot.about':'Full stack developer, software architect and creative technologist. Building digital experiences that matter.',",
     "'foot.about':'Embedded systems engineer and full-stack developer. From board design and firmware through to the data pipeline and the interface.',"),
    ("'foot.newsp':'Occasional essays on engineering. No spam, ever.',",
     "'foot.newsp':'Technical notes, a few times a year. No spam, one-click unsubscribe.',"),
    ("'foot.rights':'Designed and built from scratch.',",
     "'foot.rights':'No UI framework, no template.',"),
]

# ───────────────────────────────────── the static Persian markup (40-body.html)
BODY = [
    ("""مهندسی که <span class="serif-accent brand-text">درز</span> ندارد.""",
     """یک پشته، <span class="serif-accent brand-text">بدون نقطهٔ تحویل</span>."""),
    ("""جایی که سخت‌افزار به <span class="serif-accent brand-text">وب</span> می‌رسد.""",
     """مسیر داده: <span class="serif-accent brand-text">سنسور تا مرورگر</span>."""),
    ("""فراتر از <span class="serif-accent brand-text">نوشتن کد</span>.""",
     """تصمیم‌هایی که <span class="serif-accent brand-text">برگشتشان گران</span> است."""),
    ("""هشت سال، چهار فصل، <span class="serif-accent brand-text">یک وسواس</span>.""",
     """هشت سال، <span class="serif-accent brand-text">چهار نقش</span>."""),
    ("""محصولاتی با <span class="serif-accent brand-text">سند و مدرک</span>.""",
     """پروژه‌ها، با <span class="serif-accent brand-text">عدد و مدرک</span>."""),
    ("""ساخته‌شده در <span class="serif-accent brand-text">ملأ عام</span>.""",
     """کد <span class="serif-accent brand-text">عمومی</span>."""),
    ("""یادداشت‌هایی از <span class="serif-accent brand-text">محیط عملیاتی</span>.""",
     """گزارش‌های <span class="serif-accent brand-text">پس از حادثه</span>."""),
    ("""چگونه می‌توانیم <span class="serif-accent brand-text">با هم کار کنیم</span>.""",
     """مدل‌های <span class="serif-accent brand-text">همکاری</span>."""),
    ("""کار کردن با من <span class="serif-accent brand-text">چگونه است</span>.""",
     """ارجاع از <span class="serif-accent brand-text">همکاران قبلی</span>."""),
    ("""بیایید چیزی بسازیم که <span class="serif-accent brand-text">ارزش ساختن</span> دارد.""",
     """شرح مسئله را <span class="serif-accent brand-text">بفرستید</span>."""),
    ("""        نوشته‌هایی دربارهٔ تصمیم‌هایی که از آنچه به‌نظر می‌رسیدند سخت‌تر بودند — و آن‌هایی که اشتباه کردم.""",
     """        تحلیل خرابی‌ها، مصالحه‌های معماری و مواردی که اشتباه تخمین زدم. با کد و عدد."""),
    ("""        دامنهٔ شفاف، قیمت شفاف. هر همکاری با گفتگویی آغاز می‌شود دربارهٔ اینکه
        آیا واقعاً من فرد مناسبی برای آن هستم یا نه.""",
     """        دامنه و قیمت از پیش مشخص. اگر پروژه در تخصص من نباشد،
        همان جلسهٔ اول می‌گویم."""),
    ("""        بگویید روی چه کار می‌کنید. به هر درخواست جدی ظرف یک روز کاری پاسخ می‌دهم.""",
     """        مسئلهٔ فنی، محدودیت‌ها و زمان‌بندی را بنویسید. پاسخ ظرف یک روز کاری."""),
    ("""گفتگو کنیم.""", """شروع کنیم."""),
]

# ─────────────────────────────────── SEO metadata (30-head.html) — Persian source
HEAD = [
    ("سالار حویزری، توسعه‌دهندهٔ فول‌استک، معمار نرم‌افزار و فناور خلاق؛ سازندهٔ تجربه‌های دیجیتالی که اهمیت دارند. بیش از ۸ سال ساخت محصول برای استارتاپ‌ها و سازمان‌ها — React، Next.js، TypeScript، Node.js، سیستم‌های توزیع‌شده و هوش مصنوعی.",
     "سالار حویزری — مهندس سیستم‌های نهفته و توسعه‌دهندهٔ فول‌استک، مستقر در استانبول. طراحی برد و فرم‌ویر (STM32، ESP32، RISC-V)، اتوماسیون صنعتی (PLC، Modbus، OPC UA)، و لایهٔ نرم‌افزاری روی آن‌ها (Next.js، TypeScript، PostgreSQL، هوش مصنوعی لبه)."),
    ("ساختن تجربه‌های دیجیتالی که اهمیت دارند. توسعهٔ فول‌استک، معماری نرم‌افزار و فناوری خلاق برای تیم‌هایی که به کیفیت اهمیت می‌دهند.",
     "مهندس سیستم‌های نهفته و توسعه‌دهندهٔ فول‌استک. از طراحی مدار و فرم‌ویر تا خط لولهٔ داده و داشبورد عملیاتی."),
    ("ساختن تجربه‌های دیجیتالی که اهمیت دارند. بیش از ۸ سال ساخت محصول برای استارتاپ‌ها و سازمان‌ها.",
     "از طراحی برد و فرم‌ویر تا داشبورد عملیاتی. هشت سال، هر دو سرِ زنجیره."),
    ("توسعه‌دهندهٔ فول‌استک و معمار نرم‌افزار با بیش از ۸ سال تجربهٔ ساخت محصولات مقیاس‌پذیر برای استارتاپ‌ها و سازمان‌ها.",
     "مهندس سیستم‌های نهفته و اتوماسیون صنعتی، و توسعه‌دهندهٔ فول‌استک. هشت سال کار روی سخت‌افزار، فرم‌ویر و نرم‌افزاری که روی آن‌ها اجرا می‌شود."),
    ("نمونه‌کارهای سالار حویزری — توسعه‌دهندهٔ فول‌استک و معمار نرم‌افزار.",
     "نمونه‌کارهای سالار حویزری — سیستم‌های نهفته، اتوماسیون صنعتی و توسعهٔ فول‌استک."),
    # JSON-LD: the structured data still advertised a "creative technologist"
    # and listed no hardware skill at all — search engines and LLM crawlers
    # read this, so it has to match the identity the page states.
    ('"jobTitle": ["توسعه‌دهندهٔ فول‌استک", "معمار نرم‌افزار", "فناور خلاق"],',
     '"jobTitle": ["مهندس سیستم‌های نهفته", "مهندس اتوماسیون صنعتی", "توسعه‌دهندهٔ فول‌استک"],'),
    ('"knowsAbout": ["React","Next.js","TypeScript","Node.js","PostgreSQL","Kubernetes","AWS","سیستم‌های توزیع‌شده","معماری نرم‌افزار","هوش مصنوعی","کارایی وب","دسترس‌پذیری"],',
     '"knowsAbout": ["سیستم‌های نهفته","STM32","ESP32","RISC-V","FreeRTOS","اتوماسیون صنعتی","PLC","Modbus","OPC UA","طراحی PCB","Next.js","TypeScript","PostgreSQL","هوش مصنوعی لبه","TinyML","دسترس‌پذیری"],'),
]


def apply(path, pairs, label):
    """Idempotent: a pair whose replacement is already present counts as done,
    so re-running after a partial failure is safe. Only a pair where NEITHER
    the old nor the new text is found is a real miss — that means the source
    drifted and the copy is now inconsistent across files."""
    full = os.path.join(ROOT, path)
    s = open(full, encoding='utf-8').read()
    hit = already = miss = 0
    for old, new in pairs:
        if old in s:
            s = s.replace(old, new, 1)
            hit += 1
        elif new in s:
            already += 1
        else:
            miss += 1
            print(f'  MISS in {label}: {old[:64]}…', file=sys.stderr)
    open(full, 'w', encoding='utf-8').write(s)
    print(f'{label}: {hit} replaced, {already} already current, {miss} missed')
    return miss


missed = 0
missed += apply('site/parts/22-data-fa.js', FA, 'fa strings')
missed += apply('site/parts/52-app-i18n.js', EN, 'en strings')
missed += apply('site/parts/40-body.html', BODY, 'body markup')
missed += apply('site/parts/30-head.html', HEAD, 'head metadata')

if missed:
    raise SystemExit(f'\n{missed} replacement(s) did not match — copy is now '
                     f'inconsistent between files. Fix before building.')
print('\nall replacements applied cleanly')
