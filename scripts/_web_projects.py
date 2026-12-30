# -*- coding: utf-8 -*-
"""
The fifth domain: Web & Digital Product (10 projects, 2026-current).

Kept in its own module so the web catalogue can be reviewed, pruned or
replaced independently of the hardware/AI/ops catalogue. gen_projects.py
imports WEB and appends it to P.

Every number here is a REALISTIC PLACEHOLDER, not a claim.
"""

WEB = [
    dict(id='atelier', y='2026', cat='web', wide=True,
         en=('Atelier — WebGPU Product Configurator',
             "A furniture maker's configurator that renders a material-accurate model in the browser: WebGPU where the device allows it, WebGL2 underneath, and a static render for everyone else.",
             [('WebGPU', 'Renderer'), ('1.4 s', 'LCP on 4G'), ('+38%', 'Add-to-cart')],
             ['WebGPU', 'Three.js', 'Next.js 15', 'KTX2', 'Draco', 'Progressive Enhancement']),
         fa=('آتلیه — پیکربند محصول با WebGPU',
             'پیکربند محصول یک کارگاه مبلمان که مدل با متریال دقیق را در مرورگر رندر می‌کند: WebGPU هرجا دستگاه اجازه دهد، WebGL2 زیر آن، و رندر ثابت برای بقیه.',
             [('WebGPU', 'موتور رندر'), ('۱٫۴ ثانیه', 'LCP روی ۴G'), ('+۳۸٪', 'افزودن به سبد')],
             ['WebGPU', 'Three.js', 'Next.js 15', 'KTX2', 'Draco', 'بهبود تدریجی'])),

    dict(id='kinetik', y='2026', cat='web',
         en=('Kinetik — Zero-JS Scroll Story',
             'A brand story told entirely with native CSS scroll-driven animations and cross-document View Transitions — no scroll library, no animation runtime, no hydration.',
             [('0 KB', 'Animation JS'), ('100', 'Lighthouse perf'), ('12', 'Scroll scenes')],
             ['Scroll-driven Animations', 'View Transitions', 'CSS', 'Astro', 'Variable Fonts']),
         fa=('کینتیک — روایت اسکرول بدون جاوااسکریپت',
             'روایت برند که کاملاً با انیمیشن‌های اسکرول‌محورِ بومی CSS و View Transitions بین‌سندی ساخته شده — بدون کتابخانهٔ اسکرول، بدون رانتایم انیمیشن، بدون هایدریشن.',
             [('۰ کیلوبایت', 'JS انیمیشن'), ('۱۰۰', 'کارایی لایت‌هاوس'), ('۱۲', 'صحنهٔ اسکرول')],
             ['انیمیشن اسکرول‌محور', 'View Transitions', 'CSS', 'Astro', 'فونت متغیر'])),

    dict(id='harbor', y='2026', cat='web',
         en=('Harbor — Headless Commerce Storefront',
             'A composable storefront on server components and edge caching: the catalogue is static, the cart is streamed, and checkout never waits on a database round-trip.',
             [('89 ms', 'TTFB p75'), ('€2.1M', 'GMV per year'), ('+27%', 'Conversion')],
             ['Next.js 15', 'Server Components', 'Edge Cache', 'Stripe', 'PostgreSQL', 'ISR']),
         fa=('هاربر — فروشگاه هدلس ترکیب‌پذیر',
             'فروشگاه ترکیب‌پذیر روی کامپوننت‌های سمت سرور و کش لبه: کاتالوگ ایستا، سبد خرید استریم‌شده و پرداختی که هرگز منتظر رفت‌وبرگشت پایگاه داده نمی‌ماند.',
             [('۸۹ms', 'TTFB صدک ۷۵'), ('۲٫۱ م یورو', 'گردش سالانه'), ('+۲۷٪', 'نرخ تبدیل')],
             ['Next.js 15', 'کامپوننت سرور', 'کش لبه', 'Stripe', 'PostgreSQL', 'ISR'])),

    dict(id='inclusive', y='2026', cat='web',
         en=('Meridian — EAA Accessibility Rebuild',
             'A consumer banking portal rebuilt to EN 301 549 / WCAG 2.2 AA, with automated axe checks and a real screen-reader pass blocking every pull request.',
             [('WCAG 2.2 AA', 'Conformance'), ('0', 'Critical axe issues'), ('EN 301 549', 'Audited')],
             ['WCAG 2.2', 'EN 301 549', 'WAI-ARIA', 'axe-core', 'Screen Readers', 'Focus Management']),
         fa=('مریدین — بازسازی دسترس‌پذیری بر پایهٔ EAA',
             'پورتال بانکداری مشتریان بر اساس EN 301 549 و WCAG 2.2 AA بازسازی شد؛ بررسی خودکار axe و یک عبور واقعی با صفحه‌خوان جلوی هر پول‌ریکوئست را می‌گیرد.',
             [('WCAG 2.2 AA', 'سطح انطباق'), ('۰', 'ایراد بحرانی axe'), ('EN 301 549', 'ممیزی‌شده')],
             ['WCAG 2.2', 'EN 301 549', 'WAI-ARIA', 'axe-core', 'صفحه‌خوان', 'مدیریت فوکوس'])),

    dict(id='designsys', y='2026', cat='web',
         en=('Cobalt — Multi-Brand Design System',
             'One token pipeline feeding four brands across web, Figma and Flutter. Themes swap at build time and a visual-diff gate catches every unintended pixel.',
             [('4', 'Brands, one core'), ('1,240', 'Design tokens'), ('96', 'Components')],
             ['Design Tokens', 'Storybook', 'Figma API', 'Tailwind', 'Visual Regression', 'Radix']),
         fa=('کبالت — سیستم طراحی چندبرندی',
             'یک خط لولهٔ توکن که چهار برند را روی وب، فیگما و فلاتر تغذیه می‌کند. تم‌ها در زمان بیلد عوض می‌شوند و دروازهٔ تفاوت بصری هر پیکسل ناخواسته را می‌گیرد.',
             [('۴', 'برند روی یک هسته'), ('۱٬۲۴۰', 'توکن طراحی'), ('۹۶', 'کامپوننت')],
             ['توکن طراحی', 'Storybook', 'Figma API', 'Tailwind', 'رگرسیون بصری', 'Radix'])),

    dict(id='aiseo', y='2026', cat='web',
         en=('Signal — AI-Readable Content Layer',
             'Structured data, llms.txt and agent manifests added across a 900-page site so answer engines cite the source correctly instead of paraphrasing a competitor.',
             [('900', 'Pages structured'), ('llms.txt', 'Agent manifest'), ('3.4×', 'AI citations')],
             ['Schema.org', 'JSON-LD', 'llms.txt', 'Technical SEO', 'Core Web Vitals', 'hreflang']),
         fa=('سیگنال — لایهٔ محتوای خوانا برای هوش مصنوعی',
             'دادهٔ ساختاریافته، llms.txt و مانیفست‌های ایجنت روی سایتی ۹۰۰ صفحه‌ای اضافه شد تا موتورهای پاسخ به‌جای بازنویسی رقیب، درست به منبع ارجاع دهند.',
             [('۹۰۰', 'صفحهٔ ساختاریافته'), ('llms.txt', 'مانیفست ایجنت'), ('۳٫۴ برابر', 'ارجاع هوش مصنوعی')],
             ['Schema.org', 'JSON-LD', 'llms.txt', 'سئوی فنی', 'Core Web Vitals', 'hreflang'])),

    dict(id='bilingual', y='2026', cat='web',
         en=('Bidirectional — Persian-First Publishing',
             'A newsroom platform where Persian is the canonical language: real RTL typography, isolated Latin runs, mirrored motion, and per-locale pages that crawl independently.',
             [('2', 'Real pages, not a toggle'), ('RTL-first', 'Typography'), ('0', 'Bidi layout bugs')],
             ['RTL', 'Unicode Bidi', 'i18n Routing', 'hreflang', 'Vazirmatn', 'Logical Properties']),
         fa=('دوسویه — انتشار با اولویت فارسی',
             'پلتفرم خبری که فارسی در آن زبان اصلی است: تایپوگرافی واقعی راست‌به‌چپ، جداسازی متن لاتین، آینه‌کردن حرکت و صفحه‌های مستقل برای هر زبان که جداگانه خزیده می‌شوند.',
             [('۲', 'صفحهٔ واقعی، نه کلید'), ('راست‌به‌چپ', 'تایپوگرافی'), ('۰', 'باگ چیدمان دوسویه')],
             ['راست‌به‌چپ', 'Unicode Bidi', 'مسیریابی i18n', 'hreflang', 'وزیرمتن', 'ویژگی‌های منطقی'])),

    dict(id='realtime', y='2026', cat='web',
         en=('Pulse — Real-Time Operations Console',
             'A control-room web console holding 4,000 live signals at a steady 60 fps by moving the render loop off the DOM and onto a canvas worker.',
             [('4,000', 'Live signals'), ('60 fps', 'Sustained'), ('120 ms', 'Command round-trip')],
             ['WebSockets', 'OffscreenCanvas', 'Web Workers', 'Signals', 'Virtualisation', 'MQTT']),
         fa=('پالس — کنسول عملیات بلادرنگ',
             'کنسول وب اتاق کنترل که ۴٬۰۰۰ سیگنال زنده را با ۶۰ فریم پایدار نگه می‌دارد، با انتقال حلقهٔ رندر از DOM به یک ورکر کنواس.',
             [('۴٬۰۰۰', 'سیگنال زنده'), ('۶۰ فریم', 'پایدار'), ('۱۲۰ms', 'رفت‌وبرگشت فرمان')],
             ['WebSocket', 'OffscreenCanvas', 'Web Worker', 'سیگنال', 'مجازی‌سازی', 'MQTT'])),

    dict(id='studiofolio', y='2026', cat='web',
         en=('Prism — Studio Portfolio',
             'A design studio site where the 3D is structural, not decorative: scroll position drives a shader that reveals each case study, and it still ships under 200 KB of JavaScript.',
             [('200 KB', 'JS shipped'), ('GLSL', 'Custom shaders'), ('4.2×', 'Enquiry rate')],
             ['GLSL', 'React Three Fiber', 'GSAP', 'Lenis', 'WebGL2', 'Art Direction']),
         fa=('پریزم — پرتفولیوی استودیوی طراحی',
             'سایت یک استودیوی طراحی که در آن سه‌بعدی ساختاری است نه تزئینی: موقعیت اسکرول یک شیدر را می‌راند که هر نمونه‌کار را آشکار می‌کند و باز هم زیر ۲۰۰ کیلوبایت جاوااسکریپت می‌ماند.',
             [('۲۰۰ کیلوبایت', 'JS ارسالی'), ('GLSL', 'شیدر اختصاصی'), ('۴٫۲ برابر', 'نرخ استعلام')],
             ['GLSL', 'React Three Fiber', 'GSAP', 'Lenis', 'WebGL2', 'هدایت هنری'])),

    dict(id='cmsflow', y='2026', cat='web',
         en=('Ledger — Editor-Owned CMS',
             'A headless CMS where non-technical editors publish without a developer: live preview, scheduled releases, and a rollback that restores the media as well as the text.',
             [('0', 'Deploys per edit'), ('11 s', 'Publish to live'), ('340', 'Editor sessions/mo')],
             ['Headless CMS', 'Prisma', 'ISR', 'Live Preview', 'RBAC', 'Media Pipeline']),
         fa=('لجر — سیستم مدیریت محتوای متعلق به سردبیر',
             'سیستم مدیریت محتوای هدلس که سردبیرهای غیرفنی بدون توسعه‌دهنده در آن منتشر می‌کنند: پیش‌نمایش زنده، انتشار زمان‌بندی‌شده و بازگردانی‌ای که رسانه را هم مثل متن برمی‌گرداند.',
             [('۰', 'استقرار به‌ازای ویرایش'), ('۱۱ ثانیه', 'انتشار تا انتشار زنده'), ('۳۴۰', 'نشست ویرایش در ماه')],
             ['CMS هدلس', 'Prisma', 'ISR', 'پیش‌نمایش زنده', 'RBAC', 'خط لولهٔ رسانه'])),
]
