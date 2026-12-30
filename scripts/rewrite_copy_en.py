# -*- coding: utf-8 -*-
"""
Second half of the copy rewrite: the fa→en translation map in build_site.py.

build_site.py generates /en by substituting Persian source strings for English
ones. When the Persian source changes, the left-hand side of every affected
pair has to change with it or the build reports a missed substitution and the
English page silently keeps Persian text. This script updates both sides.

Also fixes the JSON-LD and meta description, which still described a "creative
technologist building digital experiences that matter" — inconsistent with the
embedded-systems identity the rest of the site now states.

Run:  python3 scripts/rewrite_copy_en.py
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, 'scripts', 'build_site.py')

PAIRS = [
    # ── footer about blurb (EN_BLOCKS, multi-line, indentation is significant)
    ('''    ("""          توسعه‌دهندهٔ فول‌استک، معمار نرم‌افزار و فناور خلاق.
          سازندهٔ تجربه‌های دیجیتالی که اهمیت دارند.""",
     """          Full stack developer, software architect and creative technologist.
          Building digital experiences that matter."""),''',
     '''    ("""          مهندس سیستم‌های نهفته و توسعه‌دهندهٔ فول‌استک.
          از طراحی برد و فرم‌ویر تا خط لولهٔ داده و رابط کاربری.""",
     """          Embedded systems engineer and full-stack developer.
          From board design and firmware through to the data pipeline and the interface."""),'''),

    # ── meta description
    ('''    ('content="سالار حویزری، توسعه‌دهندهٔ فول‌استک، معمار نرم‌افزار و فناور خلاق؛ سازندهٔ تجربه‌های دیجیتالی که اهمیت دارند. بیش از ۸ سال ساخت محصول برای استارتاپ‌ها و سازمان‌ها — React، Next.js، TypeScript، Node.js، سیستم‌های توزیع‌شده و هوش مصنوعی."',
     'content="Salar Havizari is a full stack developer, software architect and creative technologist building digital experiences that matter. 8+ years shipping products for startups and enterprises — React, Next.js, TypeScript, Node.js, distributed systems and AI."'),''',
     '''    ('content="سالار حویزری — مهندس سیستم‌های نهفته و توسعه‌دهندهٔ فول‌استک، مستقر در استانبول. طراحی برد و فرم‌ویر (STM32، ESP32، RISC-V)، اتوماسیون صنعتی (PLC، Modbus، OPC UA)، و لایهٔ نرم‌افزاری روی آن‌ها (Next.js، TypeScript، PostgreSQL، هوش مصنوعی لبه)."',
     'content="Salar Havizari — embedded systems engineer and full-stack developer based in Istanbul. Board and firmware design (STM32, ESP32, RISC-V), industrial automation (PLC, Modbus, OPC UA), and the software layer on top (Next.js, TypeScript, PostgreSQL, edge AI)."'),'''),

    # ── og:description
    ('''    ('<meta property="og:description" content="ساختن تجربه‌های دیجیتالی که اهمیت دارند. توسعهٔ فول‌استک، معماری نرم‌افزار و فناوری خلاق برای تیم‌هایی که به کیفیت اهمیت می‌دهند.">',
     '<meta property="og:description" content="Building digital experiences that matter. Full stack development, software architecture and creative technology for teams that care about craft.">'),''',
     '''    ('<meta property="og:description" content="مهندس سیستم‌های نهفته و توسعه‌دهندهٔ فول‌استک. از طراحی مدار و فرم‌ویر تا خط لولهٔ داده و داشبورد عملیاتی.">',
     '<meta property="og:description" content="Embedded systems engineer and full-stack developer. From circuit and firmware design through to the data pipeline and the operations dashboard.">'),'''),

    # ── twitter:description
    ('''    ('<meta name="twitter:description" content="ساختن تجربه‌های دیجیتالی که اهمیت دارند. بیش از ۸ سال ساخت محصول برای استارتاپ‌ها و سازمان‌ها.">',
     '<meta name="twitter:description" content="Building digital experiences that matter. 8+ years shipping products for startups and enterprises.">'),''',
     '''    ('<meta name="twitter:description" content="از طراحی برد و فرم‌ویر تا داشبورد عملیاتی. هشت سال، هر دو سرِ زنجیره.">',
     '<meta name="twitter:description" content="From board and firmware design to the operations dashboard. Eight years, both ends of the chain.">'),'''),

    # ── JSON-LD jobTitle
    ('''    ('"jobTitle": ["توسعه‌دهندهٔ فول‌استک", "معمار نرم‌افزار", "فناور خلاق"],',
     '"jobTitle": ["Full Stack Developer", "Software Architect", "Creative Technologist"],'),''',
     '''    ('"jobTitle": ["مهندس سیستم‌های نهفته", "مهندس اتوماسیون صنعتی", "توسعه‌دهندهٔ فول‌استک"],',
     '"jobTitle": ["Embedded Systems Engineer", "Industrial Automation Engineer", "Full Stack Developer"],'),'''),

    # ── JSON-LD person description
    ('''    ('"description": "توسعه‌دهندهٔ فول‌استک و معمار نرم‌افزار با بیش از ۸ سال تجربهٔ ساخت محصولات مقیاس‌پذیر برای استارتاپ‌ها و سازمان‌ها.",',
     '"description": "Full stack developer and software architect with 8+ years building scalable products for startups and enterprises.",'),''',
     '''    ('"description": "مهندس سیستم‌های نهفته و اتوماسیون صنعتی، و توسعه‌دهندهٔ فول‌استک. هشت سال کار روی سخت‌افزار، فرم‌ویر و نرم‌افزاری که روی آن‌ها اجرا می‌شود.",',
     '"description": "Embedded systems and industrial automation engineer, and full-stack developer. Eight years across hardware, firmware and the software that runs on top of it.",'),'''),

    # ── JSON-LD knowsAbout — the old list omitted every hardware skill
    ('''    ('"knowsAbout": ["React","Next.js","TypeScript","Node.js","PostgreSQL","Kubernetes","AWS","سیستم‌های توزیع‌شده","معماری نرم‌افزار","هوش مصنوعی","کارایی وب","دسترس‌پذیری"],',
     '"knowsAbout": ["React","Next.js","TypeScript","Node.js","PostgreSQL","Kubernetes","AWS","Distributed Systems","Software Architecture","Artificial Intelligence","Web Performance","Accessibility"],'),''',
     '''    ('"knowsAbout": ["سیستم‌های نهفته","STM32","ESP32","RISC-V","FreeRTOS","اتوماسیون صنعتی","PLC","Modbus","OPC UA","طراحی PCB","Next.js","TypeScript","PostgreSQL","هوش مصنوعی لبه","TinyML","دسترس‌پذیری"],',
     '"knowsAbout": ["Embedded Systems","STM32","ESP32","RISC-V","FreeRTOS","Industrial Automation","PLC","Modbus","OPC UA","PCB Design","Next.js","TypeScript","PostgreSQL","Edge AI","TinyML","Accessibility"],'),'''),

    # ── JSON-LD portfolio description
    ('''    ('"description": "نمونه‌کارهای سالار حویزری — توسعه‌دهندهٔ فول‌استک و معمار نرم‌افزار.",',
     '"description": "Portfolio of Salar Havizari — full stack developer and software architect.",'),''',
     '''    ('"description": "نمونه‌کارهای سالار حویزری — سیستم‌های نهفته، اتوماسیون صنعتی و توسعهٔ فول‌استک.",',
     '"description": "Portfolio of Salar Havizari — embedded systems, industrial automation and full-stack development.",'),'''),

    # ── section headings that the copy rewrite changed on the Persian side
    ('''    ("""مهندسی که <span class="serif-accent brand-text">درز</span> ندارد.""",
     """Engineering without a <span class="serif-accent brand-text">seam</span>."""),''',
     '''    ("""یک پشته، <span class="serif-accent brand-text">بدون نقطهٔ تحویل</span>.""",
     """One stack, <span class="serif-accent brand-text">no handoff</span>."""),'''),

    ('''    ("""جایی که سخت‌افزار به <span class="serif-accent brand-text">وب</span> می‌رسد.""",
     """Where hardware meets <span class="serif-accent brand-text">the web</span>."""),''',
     '''    ("""مسیر داده: <span class="serif-accent brand-text">سنسور تا مرورگر</span>.""",
     """The data path: <span class="serif-accent brand-text">sensor to browser</span>."""),'''),

    ('''    ("""هشت سال، چهار فصل، <span class="serif-accent brand-text">یک وسواس</span>.""",
     """Eight years, four chapters, <span class="serif-accent brand-text">one obsession</span>."""),''',
     '''    ("""هشت سال، <span class="serif-accent brand-text">چهار نقش</span>.""",
     """Eight years, <span class="serif-accent brand-text">four roles</span>."""),'''),

    ('''    ("""محصولاتی با <span class="serif-accent brand-text">سند و مدرک</span>.""",
     """Products with <span class="serif-accent brand-text">receipts</span>."""),''',
     '''    ("""پروژه‌ها، با <span class="serif-accent brand-text">عدد و مدرک</span>.""",
     """Projects, with <span class="serif-accent brand-text">numbers attached</span>."""),'''),

    ('''    ("""ساخته‌شده در <span class="serif-accent brand-text">ملأ عام</span>.""",
     """Built in <span class="serif-accent brand-text">public</span>."""),''',
     '''    ("""کد <span class="serif-accent brand-text">عمومی</span>.""",
     """Public <span class="serif-accent brand-text">code</span>."""),'''),

    ('''    ("""یادداشت‌هایی از <span class="serif-accent brand-text">محیط عملیاتی</span>.""",
     """Notes from <span class="serif-accent brand-text">production</span>."""),''',
     '''    ("""گزارش‌های <span class="serif-accent brand-text">پس از حادثه</span>.""",
     """<span class="serif-accent brand-text">Post-mortems</span>."""),'''),

    ('''    ("""        نوشته‌هایی دربارهٔ تصمیم‌هایی که از آنچه به‌نظر می‌رسیدند سخت‌تر بودند — و آن‌هایی که اشتباه کردم.""",
     """        Essays about the decisions that were harder than they looked — and the ones I got wrong."""),''',
     '''    ("""        تحلیل خرابی‌ها، مصالحه‌های معماری و مواردی که اشتباه تخمین زدم. با کد و عدد.""",
     """        Failure analysis, architecture trade-offs, and the estimates I got wrong. With code and numbers."""),'''),

    ('''    ("""چگونه می‌توانیم <span class="serif-accent brand-text">با هم کار کنیم</span>.""",
     """How we can <span class="serif-accent brand-text">work together</span>."""),''',
     '''    ("""مدل‌های <span class="serif-accent brand-text">همکاری</span>.""",
     """Engagement <span class="serif-accent brand-text">models</span>."""),'''),

    ('''    ("""        دامنهٔ شفاف، قیمت شفاف. هر همکاری با گفتگویی آغاز می‌شود دربارهٔ اینکه
        آیا واقعاً من فرد مناسبی برای آن هستم یا نه.""",
     """        Transparent scope, transparent pricing. Every engagement starts with a conversation
        about whether I am actually the right person for it."""),''',
     '''    ("""        دامنه و قیمت از پیش مشخص. اگر پروژه در تخصص من نباشد،
        همان جلسهٔ اول می‌گویم.""",
     """        Scope and price stated up front. If the work is outside my domain,
        you hear it in the first call."""),'''),

    ('''    ("""کار کردن با من <span class="serif-accent brand-text">چگونه است</span>.""",
     """What it is like to <span class="serif-accent brand-text">work with me</span>."""),''',
     '''    ("""ارجاع از <span class="serif-accent brand-text">همکاران قبلی</span>.""",
     """References from <span class="serif-accent brand-text">past engagements</span>."""),'''),
]


s = open(PATH, encoding='utf-8').read()
hit = already = miss = 0
for old, new in PAIRS:
    if old in s:
        s = s.replace(old, new, 1)
        hit += 1
    elif new in s:
        already += 1
    else:
        miss += 1
        head = old.strip().split('\n')[0][:78]
        print(f'  MISS: {head}…', file=sys.stderr)

open(PATH, 'w', encoding='utf-8').write(s)
print(f'build_site.py: {hit} replaced, {already} already current, {miss} missed')
if miss:
    raise SystemExit('translation map is out of sync — fix before building')
