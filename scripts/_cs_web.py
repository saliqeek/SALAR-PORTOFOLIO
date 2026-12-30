# -*- coding: utf-8 -*-
"""Case-study notes: Web & Digital Product (10)."""

NOTES = {
 'atelier': dict(
   role=('Frontend and graphics engineer', 'مهندس فرانت‌اند و گرافیک'),
   arch="""asset pipeline           runtime                  fallback
──────────────           ───────                  ────────
CAD source ──┐
             │  ┌────────────────────┐
             └─►│ Draco mesh +       │
                │ KTX2 basis textures│  4.1 MB total
                └─────────┬──────────┘
                          ▼
              ┌───────────────────────┐
              │ capability check      │
              └───┬────────┬──────────┘
                  │        │
         WebGPU ◄─┘        └─► WebGL2 ──► static render
         compute BRDF          baked        pre-rendered
         real-time             lighting     12 angles
                  │        │        │
                  └────────┴────────┘
                           ▼
                  same configurator UI
                  same price, same cart""",
   challenge=('A furniture maker sold configurable pieces where the material finish is most of the value, but the site used flat swatches. Return rates on custom orders ran at 18%, and the most common stated reason was that the delivered finish did not look like the photograph. Any 3D solution had to work on the mid-range Android phones that made up 60% of traffic.',
              'یک سازندهٔ مبلمان قطعات قابل پیکربندی می‌فروخت که پرداخت متریال بیشتر ارزششان را می‌ساخت، اما سایت از نمونه‌های تخت استفاده می‌کرد. نرخ مرجوعی سفارش‌های سفارشی ۱۸ درصد بود و شایع‌ترین دلیل اعلام‌شده این بود که پرداخت تحویل‌شده شبیه عکس نبود. هر راه‌حل سه‌بعدی باید روی گوشی‌های اندروید میان‌رده که ۶۰ درصد ترافیک را می‌ساختند کار می‌کرد.'),
   research=('A WebGL2 implementation with baked lighting was built first and looked acceptable but could not represent anisotropic fabric sheen, which was precisely the property customers were complaining about. WebGPU compute shaders made a physically-based cloth model feasible in the browser. Since WebGPU is not universal, it became the top tier of a ladder rather than a requirement.',
             'ابتدا یک پیاده‌سازی WebGL2 با نورپردازی پخته‌شده ساخته شد و قابل قبول به‌نظر می‌رسید اما نمی‌توانست درخشش ناهمسانگرد پارچه را نشان دهد، که دقیقاً همان ویژگی‌ای بود که مشتریان از آن شکایت داشتند. شیدرهای محاسباتی WebGPU مدل پارچهٔ مبتنی بر فیزیک را در مرورگر شدنی کردند. چون WebGPU همگانی نیست، به‌جای یک الزام، به بالاترین پلهٔ یک نردبان تبدیل شد.'),
   design=('Three render paths share one scene graph and one UI, so the configurator behaves identically regardless of which path runs — the same options, the same price, the same cart. Capability detection happens once and the choice is remembered. The static path is not a degraded experience but twelve pre-rendered angles, which still answers the customer\'s actual question about what the finish looks like.',
           'سه مسیر رندر یک گراف صحنه و یک رابط کاربری مشترک دارند، پس پیکربند صرف‌نظر از اینکه کدام مسیر اجرا شود یکسان رفتار می‌کند — همان گزینه‌ها، همان قیمت، همان سبد خرید. تشخیص قابلیت یک بار انجام و انتخاب به‌خاطر سپرده می‌شود. مسیر ثابت یک تجربهٔ تنزل‌یافته نیست بلکه دوازده زاویهٔ از پیش رندرشده است، که همچنان به پرسش واقعی مشتری دربارهٔ ظاهر پرداخت پاسخ می‌دهد.'),
   development=('LCP was 4.8 s on 4G because the mesh loaded before first paint. Deferring all 3D until after the hero image renders, and showing a pre-rendered still in the meantime, brought LCP to 1.4 s while the interactive model arrives about a second later. Nobody noticed the delay; everybody noticed the original page being slow.',
                'شاخص LCP روی ۴G برابر ۴٫۸ ثانیه بود چون مش پیش از اولین ترسیم بارگذاری می‌شد. به تعویق انداختن کل سه‌بعدی تا پس از رندر تصویر اصلی و نمایش یک تصویر ثابتِ از پیش رندرشده در این فاصله، LCP را به ۱٫۴ ثانیه رساند در حالی که مدل تعاملی حدود یک ثانیه بعد می‌رسد. کسی تأخیر را متوجه نشد؛ همه کندی صفحهٔ اصلی را متوجه می‌شدند.'),
   learned=('Ship the picture first and the interactivity second — perceived performance is about when something appears, not when everything is ready. The other lesson is that WebGPU earns its cost only when there is a specific visual property you cannot otherwise represent. Here there was one, and it was the thing driving returns; on most sites there is not.',
            'اول تصویر را برسانید و بعد تعامل را — کارایی ادراک‌شده دربارهٔ زمان ظاهر شدن چیزی است نه زمان آماده‌شدن همه‌چیز. درس دیگر اینکه WebGPU فقط وقتی هزینه‌اش را درمی‌آورد که یک ویژگی بصری مشخص وجود داشته باشد که به‌شکل دیگری نتوانید نشانش دهید. اینجا یکی بود و همان چیزی بود که مرجوعی می‌ساخت؛ در بیشتر سایت‌ها نیست.')),

 'kinetik': dict(
   role=('Frontend engineer', 'مهندس فرانت‌اند'),
   arch="""markup                   CSS timeline             navigation
──────                   ────────────             ──────────
semantic HTML ─┐
               │  ┌────────────────────┐
               └─►│ animation-timeline:│
                  │   view()           │  runs off the
                  │ animation-range:   │  main thread
                  │   entry 20%        │
                  │   cover 60%        │
                  └─────────┬──────────┘
                            ▼
                  ┌────────────────────┐
                  │ @view-transition   │  cross-document
                  │ navigation: auto   │  morph, no JS
                  └─────────┬──────────┘
                            ▼
                  ┌────────────────────┐
                  │ 0 KB animation JS  │
                  │ works without JS   │
                  └────────────────────┘""",
   challenge=('A brand site with heavy scroll animation shipped 240 KB of JavaScript for motion alone, scored 48 on mobile Lighthouse, and was unusable on low-end devices where the scroll handler could not keep up. It also failed completely with JavaScript disabled, which affected a small but real share of the audience.',
              'یک سایت برند با انیمیشن اسکرول سنگین، ۲۴۰ کیلوبایت جاوااسکریپت فقط برای حرکت ارسال می‌کرد، در لایت‌هاوس موبایل امتیاز ۴۸ می‌گرفت و روی دستگاه‌های ضعیف که کنترل‌کنندهٔ اسکرول از پسشان برنمی‌آمد غیرقابل استفاده بود. با جاوااسکریپت غیرفعال هم کاملاً شکست می‌خورد، که سهم کوچک اما واقعی از مخاطبان را متأثر می‌کرد.'),
   research=('GSAP ScrollTrigger was the incumbent and is excellent, but every scroll-linked animation it drives runs on the main thread. Native scroll-driven animations run on the compositor, which is why they hold frame rate on hardware where the JavaScript version stutters. Browser support reached the threshold where the progressive-enhancement story became honest rather than aspirational.',
             'GSAP ScrollTrigger راه‌حل موجود و عالی است، اما هر انیمیشن گره‌خورده به اسکرولی که می‌راند روی نخ اصلی اجرا می‌شود. انیمیشن‌های اسکرول‌محور بومی روی کامپوزیتور اجرا می‌شوند، و به همین دلیل روی سخت‌افزاری که نسخهٔ جاوااسکریپتی در آن لکنت می‌گیرد نرخ فریم را حفظ می‌کنند. پشتیبانی مرورگرها به آستانه‌ای رسید که داستان بهبود تدریجی به‌جای آرزو، صادقانه شد.'),
   design=('Every animation is an enhancement over a layout that is already correct and readable without it, so no-JS and reduced-motion users get a complete site rather than a broken one. Cross-document view transitions replace the single-page-app architecture entirely: navigation is real, the URL is real, and the morph between pages is four lines of CSS.',
           'هر انیمیشن یک بهبود روی چیدمانی است که بدون آن هم درست و خواناست، پس کاربران بدون جاوااسکریپت و با حرکت‌کاهش‌یافته یک سایت کامل می‌گیرند نه یک سایت شکسته. انتقال‌های نمای بین‌سندی کاملاً جایگزین معماری تک‌صفحه‌ای می‌شوند: ناوبری واقعی است، آدرس واقعی است و دگردیسی بین صفحه‌ها چهار خط CSS است.'),
   development=('Safari and Chrome disagreed on how animation-range resolved against a sticky container, producing a scene that triggered at a visibly different scroll position in each. Restructuring so the timeline attaches to a non-sticky wrapper removed the ambiguity. Newly interoperable features are interoperable in the common case and not at the edges.',
                'سافاری و کروم دربارهٔ نحوهٔ تفسیر animation-range نسبت به یک ظرف چسبان اختلاف داشتند و صحنه‌ای تولید می‌کردند که در هرکدام در موقعیت اسکرول محسوساً متفاوتی فعال می‌شد. بازساختاردهی به‌گونه‌ای که خط زمانی به یک پوشش غیرچسبان متصل شود ابهام را حذف کرد. قابلیت‌های تازه هم‌کارشده در حالت رایج هم‌کارند و در لبه‌ها نه.'),
   learned=('Deleting the animation library rather than optimising it was the whole win: 240 KB to zero, and the result performs better on the devices that were struggling. Building the static layout first and treating motion as strictly additive is also what made the reduced-motion and no-JS paths trivial instead of a separate project.',
            'حذف کتابخانهٔ انیمیشن به‌جای بهینه‌سازی آن، کل برد بود: از ۲۴۰ کیلوبایت به صفر، و نتیجه روی دستگاه‌هایی که مشکل داشتند بهتر کار می‌کند. ساختن چیدمان ایستا در ابتدا و برخورد با حرکت به‌عنوان چیزی کاملاً افزودنی، همان چیزی است که مسیرهای حرکت‌کاهش‌یافته و بدون‌جاوااسکریپت را به‌جای یک پروژهٔ جدا، بدیهی کرد.')),

 'harbor': dict(
   role=('Full-stack engineer', 'مهندس فول‌استک'),
   arch="""request                  edge                     origin
───────                  ────                     ──────
        ┌──────────────────────────┐
GET / ─►│ static shell (ISR)       │  cached, 0 origin
        └────────────┬─────────────┘
                     │
        ┌────────────▼─────────────┐
        │ catalogue (ISR, 60 s)    │  cached
        └────────────┬─────────────┘
                     │
        ┌────────────▼─────────────┐   ┌──────────────┐
        │ cart (streamed RSC)      │──►│ session store│
        └────────────┬─────────────┘   └──────────────┘
                     │
        ┌────────────▼─────────────┐   ┌──────────────┐
        │ checkout intent          │──►│ Stripe       │
        │ (never blocks on DB)     │   └──────────────┘
        └──────────────────────────┘""",
   challenge=('A retailer on a monolithic commerce platform had a 2.4 s TTFB because every page hit the database for personalisation nobody used. Traffic spikes during campaigns required scaling the whole platform to serve mostly-static catalogue pages. Conversion measurably tracked latency and the business had the numbers to prove it.',
              'یک خرده‌فروش روی پلتفرم تجارت یکپارچه TTFB برابر ۲٫۴ ثانیه داشت چون هر صفحه برای شخصی‌سازی‌ای که کسی استفاده نمی‌کرد به پایگاه داده می‌خورد. اوج ترافیک در کمپین‌ها نیازمند مقیاس‌دهی کل پلتفرم برای سرو صفحه‌های کاتالوگ عمدتاً ایستا بود. نرخ تبدیل به‌طور قابل اندازه‌گیری با تأخیر رابطه داشت و کسب‌وکار اعدادش را داشت.'),
   research=('A full replatform was scoped and rejected on risk: the business could not stop for a year. A strangler approach put the new storefront in front of the existing backend, taking over routes one at a time. That meant living with two systems for eight months, which is genuinely unpleasant, but it kept revenue flowing and let each route be measured independently.',
             'یک تعویض کامل پلتفرم تعیین دامنه و به‌خاطر ریسک رد شد: کسب‌وکار نمی‌توانست یک سال متوقف شود. رویکرد خفه‌کننده فروشگاه جدید را جلوی بک‌اند موجود گذاشت و مسیرها را یکی‌یکی تحویل گرفت. یعنی هشت ماه زندگی با دو سامانه، که واقعاً ناخوشایند است، اما درآمد را جاری نگه داشت و اجازه داد هر مسیر مستقل اندازه‌گیری شود.'),
   design=('Content is separated by how often it changes rather than by page: the shell and catalogue are statically generated and served from the edge, while the cart streams as a server component and checkout talks directly to Stripe. Personalisation was measured before being rebuilt — 4% of sessions used it, so it moved to a client-side layer instead of blocking every server render.',
           'محتوا بر اساس فراوانی تغییرش تفکیک شده نه بر اساس صفحه: پوسته و کاتالوگ به‌صورت ایستا تولید و از لبه سرو می‌شوند، در حالی که سبد خرید به‌عنوان کامپوننت سرور استریم می‌شود و پرداخت مستقیم با Stripe حرف می‌زند. شخصی‌سازی پیش از بازسازی اندازه‌گیری شد — ۴ درصد نشست‌ها استفاده‌اش می‌کردند، پس به یک لایهٔ سمت کلاینت منتقل شد به‌جای اینکه هر رندر سرور را مسدود کند.'),
   development=('Cache invalidation on price changes was the hard part: a stale price is a legal problem, not a UX one. Tag-based invalidation triggered by the ERP webhook propagates in about 400 ms, and checkout re-validates price server-side regardless, so a stale cached page can never actually complete a sale at the wrong price.',
                'ابطال کش هنگام تغییر قیمت بخش سخت بود: قیمت کهنه یک مسئلهٔ حقوقی است نه تجربهٔ کاربری. ابطال مبتنی بر برچسب که با وب‌هوک ERP فعال می‌شود در حدود ۴۰۰ میلی‌ثانیه منتشر می‌شود، و پرداخت به‌هرحال قیمت را سمت سرور دوباره اعتبارسنجی می‌کند، پس یک صفحهٔ کش‌شدهٔ کهنه هرگز نمی‌تواند فروشی را با قیمت اشتباه تکمیل کند.'),
   learned=('Measure the feature before you rebuild it — personalisation was costing every request 900 ms to serve 4% of sessions, and nobody had checked. The strangler pattern was slower and less satisfying than a rewrite would have been, and it is the only reason this shipped at all. Always re-validate price at the point of sale regardless of caching strategy.',
            'قابلیت را پیش از بازسازی اندازه بگیرید — شخصی‌سازی به‌ازای هر درخواست ۹۰۰ میلی‌ثانیه هزینه داشت تا ۴ درصد نشست‌ها را سرو کند و کسی بررسی نکرده بود. الگوی خفه‌کننده از یک بازنویسی کندتر و کم‌رضایت‌بخش‌تر بود و تنها دلیلی است که این پروژه اصلاً منتشر شد. صرف‌نظر از راهبرد کش، همیشه قیمت را در نقطهٔ فروش دوباره اعتبارسنجی کنید.')),

 'inclusive': dict(
   role=('Accessibility engineer', 'مهندس دسترس‌پذیری'),
   arch="""authoring                CI gate                  audit
─────────                ───────                  ─────
component ──┐
library     │  ┌────────────────────┐
            ├─►│ axe-core on every  │  blocks merge
            │  │ PR (unit + e2e)    │  on critical
tokens ─────┘  └─────────┬──────────┘
(contrast              ▼
 enforced)     ┌────────────────────┐
               │ manual screen      │  NVDA + VoiceOver
               │ reader pass per    │  per release
               │ release            │
               └─────────┬──────────┘
                         ▼
               ┌────────────────────┐
               │ EN 301 549 mapping │──► accessibility
               │ per clause         │    statement
               └────────────────────┘""",
   challenge=('A consumer banking portal had an accessibility audit listing 214 issues, 38 of them blocking, against a European Accessibility Act deadline. Two previous remediation attempts had fixed the reported issues and regressed within a quarter, because nothing prevented new violations from being merged.',
              'یک پورتال بانکداری مشتریان ممیزی دسترس‌پذیری با ۲۱۴ ایراد داشت که ۳۸ تای آن‌ها مسدودکننده بودند، در برابر ضرب‌الاجل قانون دسترس‌پذیری اروپا. دو تلاش اصلاحی قبلی ایرادهای گزارش‌شده را رفع کرده و ظرف یک فصل پس‌رفت کرده بودند، چون هیچ‌چیز جلوی ادغام نقض‌های جدید را نمی‌گرفت.'),
   research=('An overlay widget was proposed by a vendor and rejected: overlays do not fix the underlying semantics and have been the subject of litigation rather than a defence against it. The durable approach is fixing the component library and preventing regression in CI. Automated tooling catches roughly 40% of WCAG issues, so a manual screen-reader pass per release was budgeted rather than pretended away.',
             'یک ویجت پوششی از سوی یک فروشنده پیشنهاد و رد شد: پوشش‌ها معناشناسی زیرین را درست نمی‌کنند و خودشان موضوع دعاوی حقوقی بوده‌اند نه دفاعی در برابر آن. رویکرد پایدار، اصلاح کتابخانهٔ کامپوننت و جلوگیری از پس‌رفت در CI است. ابزار خودکار حدود ۴۰ درصد ایرادهای WCAG را می‌گیرد، پس یک عبور دستی با صفحه‌خوان به‌ازای هر انتشار بودجه گرفت نه اینکه وانمود شود لازم نیست.'),
   design=('Fixes went into the shared component library, so one correction propagates everywhere rather than being applied page by page. Colour contrast is enforced at the design-token level, which makes a failing combination impossible to express rather than merely discouraged. Focus management on route change and modal open was rebuilt from scratch, since it was the source of a third of the blocking issues.',
           'اصلاحات در کتابخانهٔ کامپوننت مشترک اعمال شدند، پس یک تصحیح همه‌جا منتشر می‌شود به‌جای اینکه صفحه‌به‌صفحه اعمال شود. کنتراست رنگ در سطح توکن طراحی اعمال می‌شود، که ترکیب مردود را به‌جای صرفاً ناپسند، غیرقابل بیان می‌کند. مدیریت فوکوس هنگام تغییر مسیر و باز شدن مودال از صفر بازنویسی شد، چون منشأ یک‌سوم ایرادهای مسدودکننده بود.'),
   development=('Automated tests passed while the transfer flow remained unusable with a screen reader: every element had a correct label, but the announcement order made the amount field read before the account it applied to. No automated tool detects that. It took a real user session with NVDA to find, which is why the manual pass is not optional.',
                'تست‌های خودکار قبول می‌شدند در حالی که جریان انتقال وجه با صفحه‌خوان همچنان غیرقابل استفاده بود: هر عنصر برچسب درستی داشت، اما ترتیب اعلام باعث می‌شد فیلد مبلغ پیش از حسابی که به آن مربوط بود خوانده شود. هیچ ابزار خودکاری این را تشخیص نمی‌دهد. پیدا کردنش یک نشست واقعی با NVDA لازم داشت، و به همین دلیل عبور دستی اختیاری نیست.'),
   learned=('Accessibility regresses unless a CI gate prevents it — the two previous attempts failed for exactly that reason and mine would have too. Enforcing contrast at the token level was the highest-leverage single change. And automated coverage is about 40%: treating a green axe run as compliance is how you end up with a technically labelled, practically unusable form.',
            'دسترس‌پذیری پس‌رفت می‌کند مگر اینکه یک دروازهٔ CI جلویش را بگیرد — دو تلاش قبلی دقیقاً به همین دلیل شکست خوردند و مال من هم می‌خورد. اعمال کنتراست در سطح توکن پراهرم‌ترین تغییر واحد بود. و پوشش خودکار حدود ۴۰ درصد است: تلقی یک اجرای سبز axe به‌عنوان انطباق، همان‌طوری است که به فرمی می‌رسید که از نظر فنی برچسب‌خورده و در عمل غیرقابل استفاده است.')),

 'designsys': dict(
   role=('Design systems engineer', 'مهندس سیستم طراحی'),
   arch="""source of truth          transform                targets
───────────────          ─────────                ───────
tokens.json ──┐
(1,240)       │  ┌────────────────────┐
              └─►│ Style Dictionary   │
                 └─────────┬──────────┘
                           ├──► CSS custom properties
                           ├──► Tailwind config
                           ├──► Figma variables (API)
                           └──► Dart theme (Flutter)
                                     │
                 ┌───────────────────▼────────┐
                 │ Storybook + visual diff    │
                 │ every PR, all 4 brands     │
                 └────────────────────────────┘
                 brand = token set swap,
                 not a component fork""",
   challenge=('Four brands shared a codebase through component forks, so a button fix had to be applied four times and usually was not. Figma and code had drifted so far apart that designers had stopped trusting the library and were redrawing components by hand. Two of the four brands had accessibility contrast failures nobody had noticed.',
              'چهار برند یک کدبیس را از طریق انشعاب کامپوننت‌ها به اشتراک می‌گذاشتند، پس یک اصلاح دکمه باید چهار بار اعمال می‌شد و معمولاً نمی‌شد. فیگما و کد آن‌قدر از هم فاصله گرفته بودند که طراحان اعتمادشان به کتابخانه را از دست داده بودند و کامپوننت‌ها را دستی از نو می‌کشیدند. دو برند از چهار برند خطای کنتراست دسترس‌پذیری داشتند که کسی متوجهش نشده بود.'),
   research=('Keeping brand variants as component forks is the common approach and is what had failed. The alternative is one component set parameterised by tokens, which requires discipline about what is allowed to vary. Auditing the four brands showed the genuine differences were colour, radius, type scale and spacing — not structure — so a token swap could express all of it.',
             'نگه‌داشتن گونه‌های برند به‌صورت انشعاب کامپوننت رویکرد رایج است و همانی است که شکست خورده بود. جایگزین، یک مجموعهٔ کامپوننت پارامتری‌شده با توکن است که دربارهٔ آنچه مجاز به تغییر است انضباط می‌خواهد. ممیزی چهار برند نشان داد تفاوت‌های واقعی رنگ، شعاع، مقیاس قلم و فاصله‌گذاری‌اند — نه ساختار — پس تعویض توکن می‌توانست همه‌اش را بیان کند.'),
   design=('Tokens are the single source of truth and generate CSS, Tailwind config, Figma variables and a Flutter theme from one file, so the platforms cannot disagree. Contrast is validated as part of token generation: a brand palette that fails WCAG AA fails the build rather than shipping. Visual regression runs across all four brands on every pull request, which is what actually keeps them consistent.',
           'توکن‌ها منبع واحد حقیقت‌اند و از یک فایل، CSS، پیکربندی Tailwind، متغیرهای فیگما و تم فلاتر تولید می‌کنند، پس پلتفرم‌ها نمی‌توانند اختلاف داشته باشند. کنتراست به‌عنوان بخشی از تولید توکن اعتبارسنجی می‌شود: پالت برندی که WCAG AA را رد کند بیلد را می‌شکند نه اینکه منتشر شود. رگرسیون بصری روی هر چهار برند در هر پول‌ریکوئست اجرا می‌شود، و همین است که واقعاً هماهنگشان نگه می‌دارد.'),
   development=('Migrating 96 components broke layouts in ways visual diff caught but nobody could triage — 400 diffs in one pull request is not reviewable. Splitting migration into one component family per PR, with diffs reviewed by the owning designer, made it tractable. It took three months instead of the planned three weeks.',
                'مهاجرت ۹۶ کامپوننت چیدمان‌ها را به شکل‌هایی شکست که تفاوت بصری می‌گرفت اما کسی نمی‌توانست بررسی‌شان کند — ۴۰۰ تفاوت در یک پول‌ریکوئست قابل بازبینی نیست. تقسیم مهاجرت به یک خانوادهٔ کامپوننت در هر پول‌ریکوئست، با تفاوت‌هایی که طراح مالک بازبینی می‌کرد، قابل مدیریتش کرد. سه ماه طول کشید به‌جای سه هفتهٔ برنامه‌ریزی‌شده.'),
   learned=('Validating contrast at token generation makes an entire class of accessibility bug unrepresentable, which is far better than catching it later. The migration lesson was about review capacity rather than tooling: a change that produces more diffs than a human can examine gets rubber-stamped, so the batch size has to fit the reviewer, not the schedule.',
            'اعتبارسنجی کنتراست هنگام تولید توکن، یک دستهٔ کامل از باگ دسترس‌پذیری را غیرقابل‌بیان می‌کند، که بسیار بهتر از گرفتنش در مراحل بعد است. درس مهاجرت دربارهٔ ظرفیت بازبینی بود نه ابزار: تغییری که بیش از آنچه انسان می‌تواند بررسی کند تفاوت تولید کند مهر تأیید صوری می‌خورد، پس اندازهٔ دسته باید به بازبین بخورد نه به زمان‌بندی.')),

 'aiseo': dict(
   role=('Technical SEO engineer', 'مهندس سئوی فنی'),
   arch="""content                  structure                consumers
───────                  ─────────                ─────────
900 pages ──┐
            │  ┌────────────────────┐
            ├─►│ JSON-LD per page   │  Product, FAQ,
            │  │ (generated, not    │  HowTo, Org
            │  │  hand-written)     │
            │  └─────────┬──────────┘
            │            ▼
            │  ┌────────────────────┐
            ├─►│ llms.txt           │──► answer engines
            │  │ agent-card.json    │
            │  └─────────┬──────────┘
            │            ▼
            └─►┌────────────────────┐
               │ clean HTML, no     │──► classic crawlers
               │ client-only content│
               └────────────────────┘""",
   challenge=('Organic traffic had fallen 30% over a year while rankings were unchanged, because answers were being surfaced directly in AI-generated summaries that cited competitors instead. The site\'s content was demonstrably better sourced, but it was rendered client-side and carried no structured data, so it was effectively invisible to the systems doing the summarising.',
              'ترافیک ارگانیک طی یک سال ۳۰ درصد افت کرده بود در حالی که رتبه‌ها تغییری نکرده بودند، چون پاسخ‌ها مستقیماً در خلاصه‌های تولیدشده با هوش مصنوعی ارائه می‌شدند که به‌جای این سایت به رقبا ارجاع می‌دادند. محتوای سایت به‌طور قابل اثبات بهتر مستند بود، اما سمت کلاینت رندر می‌شد و هیچ دادهٔ ساختاریافته‌ای نداشت، پس عملاً برای سامانه‌هایی که خلاصه می‌ساختند نامرئی بود.'),
   research=('The assumption was that this needed a content strategy. Testing showed otherwise: fetching pages as the crawlers do returned an empty shell, because content rendered only after a client-side data fetch. The problem was delivery, not quality. Structured data and an llms.txt manifest were added on top of fixing that, but server rendering was the change that mattered.',
             'فرض این بود که به راهبرد محتوا نیاز است. آزمایش خلافش را نشان داد: واکشی صفحات به همان شکلی که خزنده‌ها انجام می‌دهند یک پوستهٔ خالی برمی‌گرداند، چون محتوا فقط پس از یک واکشی دادهٔ سمت کلاینت رندر می‌شد. مسئله تحویل بود نه کیفیت. دادهٔ ساختاریافته و مانیفست llms.txt روی اصلاح آن اضافه شدند، اما رندر سمت سرور تغییری بود که اهمیت داشت.'),
   design=('Structured data is generated from the same source as the visible content, so the two cannot contradict each other — hand-maintained JSON-LD drifts and is worse than none, because it makes confident wrong assertions. The llms.txt file states what the site covers and what it does not, and canonical and hreflang were fixed at the same time since duplicate content was splitting authority across three URL variants.',
           'دادهٔ ساختاریافته از همان منبع محتوای قابل مشاهده تولید می‌شود، پس این دو نمی‌توانند با هم تناقض داشته باشند — JSON-LD نگهداری‌شده به‌صورت دستی رانش می‌کند و از نبودش بدتر است، چون ادعاهای مطمئنِ نادرست می‌سازد. فایل llms.txt می‌گوید سایت چه چیزی را پوشش می‌دهد و چه چیزی را نه، و canonical و hreflang هم‌زمان اصلاح شدند چون محتوای تکراری اعتبار را بین سه گونهٔ آدرس تقسیم می‌کرد.'),
   development=('Attribution was the hard part: there is no analytics view showing AI citations. A sampled panel of 200 representative questions was run monthly against four answer engines and the citations recorded manually. Crude, but it produced a measurable trend, and without it every change would have been guesswork.',
                'انتساب بخش سخت بود: هیچ نمای تحلیلی‌ای ارجاعات هوش مصنوعی را نشان نمی‌دهد. یک پنل نمونه‌گیری‌شده از ۲۰۰ پرسش نماینده ماهانه روی چهار موتور پاسخ اجرا و ارجاعات دستی ثبت می‌شد. خام، اما یک روند قابل اندازه‌گیری تولید کرد و بدون آن هر تغییری حدس‌وگمان می‌بود.'),
   learned=('Verify what a crawler actually receives before theorising about content quality — a two-minute check would have found the empty shell a year earlier. Generating structured data from the rendered content rather than maintaining it separately is the only version of this that stays true. And if a channel has no analytics, build a crude manual panel rather than optimising blind.',
            'پیش از نظریه‌پردازی دربارهٔ کیفیت محتوا، راستی‌آزمایی کنید خزنده واقعاً چه دریافت می‌کند — یک بررسی دو دقیقه‌ای آن پوستهٔ خالی را یک سال زودتر پیدا می‌کرد. تولید دادهٔ ساختاریافته از محتوای رندرشده به‌جای نگهداری جداگانه، تنها نسخه‌ای از این کار است که درست می‌ماند. و اگر کانالی تحلیل ندارد، به‌جای بهینه‌سازی کورکورانه یک پنل دستی خام بسازید.')),

 'bilingual': dict(
   role=('Frontend architect', 'معمار فرانت‌اند'),
   arch="""URL                      document                 typography
───                      ────────                 ──────────
/         ──► lang="fa" dir="rtl"  ──► Vazirmatn
                canonical: /            tracking: -0.012em
                og:locale: fa_IR        leading: 1.85
                     ▲
                     │ hreflang (reciprocal)
                     ▼
/en       ──► lang="en" dir="ltr"  ──► Inter
                canonical: /en          tracking: -0.02em
                og:locale: en_US

x-default → fa          Latin runs: unicode-bidi: isolate
two real documents      mixed labels: unicode-bidi: plaintext
no client-side toggle   motion mirrored on the axis""",
   challenge=('A Persian-language newsroom ran an English-first site with Persian added through a client-side toggle. Persian pages were not separately indexable, so the majority-language content ranked worse than the minority-language content. Typography was Latin metrics applied to Arabic script, which is legible but reads as machine-translated to a native eye.',
              'یک تحریریهٔ فارسی‌زبان سایتی انگلیسی-اول اجرا می‌کرد که فارسی از طریق یک کلید سمت کلاینت به آن اضافه شده بود. صفحه‌های فارسی جداگانه قابل نمایه‌سازی نبودند، پس محتوای زبان اکثریت بدتر از محتوای زبان اقلیت رتبه می‌گرفت. تایپوگرافی، متریک‌های لاتین اعمال‌شده روی خط عربی بود، که خواناست اما برای چشم بومی مثل ترجمهٔ ماشینی خوانده می‌شود.'),
   research=('Client-side locale switching is the common pattern and is what caused the indexing problem: one URL cannot rank for two languages. Two real documents with reciprocal hreflang was the only approach that made both crawlable. Persian was made canonical with x-default pointing to it, which is unusual but correct when it is the majority audience.',
             'تعویض زبان سمت کلاینت الگوی رایج است و همانی است که مسئلهٔ نمایه‌سازی را ساخت: یک آدرس نمی‌تواند برای دو زبان رتبه بگیرد. دو سند واقعی با hreflang متقابل تنها رویکردی بود که هر دو را قابل خزش می‌کرد. فارسی به‌عنوان زبان اصلی تعیین شد و x-default به آن اشاره می‌کند، که غیرمعمول است اما وقتی مخاطب اکثریت است درست است.'),
   design=('Persian typography was retuned rather than inherited: tracking from −0.045em to −0.012em, leading to 1.85, and the serif accent renders upright because Arabic script has no italic tradition. Latin runs inside Persian text are isolated so bidi reordering cannot scramble them. Motion mirrors on the axis, since a slide-in from the left reads backwards in an RTL layout.',
           'تایپوگرافی فارسی بازتنظیم شد نه به ارث برده: فاصلهٔ حروف از منفی ۰٫۰۴۵ به منفی ۰٫۰۱۲، ارتفاع خط ۱٫۸۵، و تأکید سریف ایستاده رندر می‌شود چون خط عربی سنت ایتالیک ندارد. متن‌های لاتین داخل متن فارسی جداسازی می‌شوند تا بازچینش دوسویه به‌هم‌شان نریزد. حرکت روی محور آینه می‌شود، چون ورود کشویی از چپ در چیدمان راست‌به‌چپ برعکس خوانده می‌شود.'),
   development=('A returning visitor was being silently redirected to their stored locale, which broke shared links: a Persian speaker sending an English article to a colleague found it opened in Persian. Redirects were replaced with a dismissible banner offering the other language. The URL a person shares must be the URL the recipient sees.',
                'بازدیدکنندهٔ بازگشتی بی‌صدا به زبان ذخیره‌شده‌اش هدایت می‌شد، که لینک‌های اشتراکی را می‌شکست: فارسی‌زبانی که مقاله‌ای انگلیسی برای همکارش می‌فرستاد، آن را به فارسی باز می‌کرد. هدایت‌ها با یک نوار قابل بستن که زبان دیگر را پیشنهاد می‌دهد جایگزین شدند. آدرسی که کسی به اشتراک می‌گذارد باید همان آدرسی باشد که گیرنده می‌بیند.'),
   learned=('Never silently redirect based on a stored preference; it breaks the shared-link contract that the whole web depends on. Retuning the typography rather than reusing Latin metrics is what made native speakers describe the site as written in Persian rather than translated into it, and it cost about a day of work.',
            'هرگز بر اساس ترجیح ذخیره‌شده بی‌صدا هدایت نکنید؛ قرارداد لینک-اشتراکی را می‌شکند که کل وب به آن وابسته است. بازتنظیم تایپوگرافی به‌جای استفادهٔ مجدد از متریک‌های لاتین، همان چیزی بود که باعث شد بومی‌زبانان سایت را «نوشته‌شده به فارسی» توصیف کنند نه «ترجمه‌شده به فارسی»، و حدود یک روز کار برد.')),

 'realtime': dict(
   role=('Frontend performance engineer', 'مهندس کارایی فرانت‌اند'),
   arch="""transport                worker                   render
─────────                ──────                   ──────
WebSocket ──┐
binary      │  ┌────────────────────┐
frames      ├─►│ decode to typed    │  no JSON,
            │  │ arrays             │  no GC churn
            │  └─────────┬──────────┘
            │            ▼
            │  ┌────────────────────┐
            │  │ downsample to      │  4,000 signals
            │  │ pixel resolution   │  → ~1,200 points
            │  └─────────┬──────────┘
            │            │ SharedArrayBuffer
            │            ▼
            │  ┌────────────────────┐
            └─►│ OffscreenCanvas    │  60 fps,
               │ on worker thread   │  main thread
               └────────────────────┘  stays free
                                       for input""",
   challenge=('A control-room console displaying 4,000 live signals ran at 11 fps and made the whole tab unresponsive, so operators could not interact during exactly the busy periods when they needed to. Command acknowledgement took 800 ms, long enough that operators pressed buttons twice.',
              'یک کنسول اتاق کنترل که ۴٬۰۰۰ سیگنال زنده نمایش می‌داد با ۱۱ فریم بر ثانیه اجرا می‌شد و کل تب را بی‌پاسخ می‌کرد، پس اپراتورها دقیقاً در همان دوره‌های شلوغی که نیاز داشتند نمی‌توانستند تعامل کنند. تأیید فرمان ۸۰۰ میلی‌ثانیه طول می‌کشید، آن‌قدر طولانی که اپراتورها دکمه‌ها را دو بار فشار می‌دادند.'),
   research=('Profiling showed the bottleneck was not rendering but JSON parsing and garbage collection: 4,000 objects allocated per frame, sixty times a second. Switching the wire format to a binary layout decoded into pre-allocated typed arrays eliminated the allocation entirely. Only after that did rendering become the limit, at which point moving to OffscreenCanvas on a worker mattered.',
             'پروفایل‌گیری نشان داد گلوگاه رندر نیست بلکه تجزیهٔ JSON و جمع‌آوری زباله است: ۴٬۰۰۰ شیء در هر فریم، شصت بار در ثانیه. تعویض قالب سیم به یک چیدمان باینری که در آرایه‌های تایپ‌شدهٔ از پیش تخصیص‌یافته رمزگشایی می‌شود، تخصیص را کاملاً حذف کرد. تنها پس از آن رندر به محدودیت تبدیل شد، و در آن نقطه انتقال به OffscreenCanvas روی یک ورکر اهمیت پیدا کرد.'),
   design=('Everything except input handling runs on a worker, so the main thread stays free and the UI responds even when the data rate spikes. Signals are downsampled to pixel resolution before drawing, because rendering 4,000 points into 1,200 pixels wastes work no one can see. Command acknowledgement is optimistic with server reconciliation, which is what took the perceived round-trip under 120 ms.',
           'همه‌چیز جز مدیریت ورودی روی یک ورکر اجرا می‌شود، پس نخ اصلی آزاد می‌ماند و رابط کاربری حتی وقتی نرخ داده اوج می‌گیرد پاسخ می‌دهد. سیگنال‌ها پیش از ترسیم به وضوح پیکسلی کاهش نمونه می‌یابند، چون رندر ۴٬۰۰۰ نقطه در ۱٬۲۰۰ پیکسل کاری را هدر می‌دهد که کسی نمی‌بیندش. تأیید فرمان خوش‌بینانه با تطبیق سروری است، و همین بود که رفت‌وبرگشت ادراک‌شده را زیر ۱۲۰ میلی‌ثانیه برد.'),
   development=('SharedArrayBuffer requires cross-origin isolation headers, which broke three embedded third-party widgets the console depended on. Two were replaced and one was moved into an iframe with its own origin. This is the kind of dependency that turns a two-week performance task into a five-week one, and it was not visible until integration.',
                'SharedArrayBuffer به هدرهای جداسازی بین‌مبدأ نیاز دارد، که سه ویجت شخص ثالث جاسازی‌شده را که کنسول به آن‌ها وابسته بود شکست. دوتایشان جایگزین شدند و یکی به یک آی‌فریم با مبدأ خودش منتقل شد. این همان نوع وابستگی است که یک کار کارایی دو هفته‌ای را به پنج هفته‌ای تبدیل می‌کند و تا زمان یکپارچه‌سازی دیده نمی‌شد.'),
   learned=('Profile before optimising: the obvious suspect was the renderer and the actual cause was allocation in the parse step. Downsampling to what the display can physically show is free performance that people routinely skip. And cross-origin isolation has consequences well beyond the feature that needs it — check the third-party dependencies first.',
            'پیش از بهینه‌سازی پروفایل بگیرید: مظنون بدیهی رندرکننده بود و علت واقعی تخصیص حافظه در مرحلهٔ تجزیه. کاهش نمونه به آنچه نمایشگر فیزیکاً می‌تواند نشان دهد، کاراییِ رایگانی است که آدم‌ها معمولاً از آن می‌گذرند. و جداسازی بین‌مبدأ پیامدهایی بسیار فراتر از قابلیتی که به آن نیاز دارد دارد — اول وابستگی‌های شخص ثالث را بررسی کنید.')),

 'studiofolio': dict(
   role=('Creative developer', 'توسعه‌دهندهٔ خلاق'),
   arch="""scroll                   shader                   budget
──────                   ──────                   ──────
scroll pos ──┐
             │  ┌────────────────────┐
             └─►│ uProgress uniform  │
                └─────────┬──────────┘
                          ▼
                ┌────────────────────┐
                │ fragment shader:   │
                │ noise → displace   │
                │ → resolve image    │
                └─────────┬──────────┘
                          ▼
                ┌────────────────────┐
                │ single full-screen │  1 draw call
                │ quad, WebGL2       │  per section
                └─────────┬──────────┘
                          ▼
                ┌────────────────────┐
                │ < 200 KB JS total  │  static HTML
                │ content in DOM     │  underneath
                └────────────────────┘""",
   challenge=('A design studio needed a portfolio that demonstrated capability, but the previous version shipped 2.8 MB of JavaScript, took 9 s to become interactive, and lost most mobile visitors before the hero animation finished. The studio was losing enquiries from the exact clients the site was meant to impress.',
              'یک استودیوی طراحی به پرتفولیویی نیاز داشت که توانمندی را نشان دهد، اما نسخهٔ قبلی ۲٫۸ مگابایت جاوااسکریپت ارسال می‌کرد، ۹ ثانیه طول می‌کشید تا تعاملی شود و بیشتر بازدیدکنندگان موبایل را پیش از پایان انیمیشن اصلی از دست می‌داد. استودیو دقیقاً از همان مشتریانی که سایت قرار بود تحت تأثیرشان قرار دهد استعلام از دست می‌داد.'),
   research=('Three.js plus a scroll library was the default and accounted for most of the weight. Since the site needed exactly one effect — a displacement reveal tied to scroll — a hand-written WebGL2 shader on a single full-screen quad replaced the entire stack. That is not a general recommendation; it was justified because the requirement was narrow and fixed.',
             'Three.js به‌همراه یک کتابخانهٔ اسکرول پیش‌فرض بود و بیشتر وزن را می‌ساخت. چون سایت دقیقاً به یک جلوه نیاز داشت — یک آشکارسازی جابه‌جایی گره‌خورده به اسکرول — یک شیدر WebGL2 دست‌نویس روی یک مربع تمام‌صفحه جای کل پشته را گرفت. این یک توصیهٔ عمومی نیست؛ توجیهش این بود که نیازمندی باریک و ثابت بود.'),
   design=('The 3D answers a question rather than decorating: scroll position drives the reveal of each case study, so the motion is the navigation. All content exists in the DOM as static HTML underneath, which means the site works completely with WebGL disabled and is fully indexable. The shader is an enhancement layer, not the content layer.',
           'سه‌بعدی به یک پرسش پاسخ می‌دهد نه اینکه تزئین کند: موقعیت اسکرول آشکارسازی هر نمونه‌کار را می‌راند، پس حرکت خودِ ناوبری است. تمام محتوا زیر آن به‌صورت HTML ایستا در DOM وجود دارد، یعنی سایت با WebGL غیرفعال کاملاً کار می‌کند و کاملاً قابل نمایه‌سازی است. شیدر یک لایهٔ بهبود است نه لایهٔ محتوا.'),
   development=('The effect ran at 60 fps on desktop and 22 fps on a mid-range Android because the fragment shader sampled noise four times per pixel. Precomputing the noise into a texture and sampling once brought mobile to 58 fps. Shader cost is per-pixel and mobile GPUs have far less fill rate than the desktop numbers suggest.',
                'جلوه روی دسکتاپ ۶۰ فریم و روی اندروید میان‌رده ۲۲ فریم اجرا می‌شد چون شیدر قطعه‌ای در هر پیکسل چهار بار نویز نمونه‌برداری می‌کرد. پیش‌محاسبهٔ نویز در یک بافت و نمونه‌برداری یک‌باره، موبایل را به ۵۸ فریم رساند. هزینهٔ شیدر به‌ازای هر پیکسل است و GPUهای موبایل نرخ پرکردن بسیار کمتری از آنچه اعداد دسکتاپ نشان می‌دهند دارند.'),
   learned=('Writing the one shader we needed instead of importing a framework that could write any shader cut 93% of the JavaScript. Building the static HTML version first meant the fallback was free rather than an afterthought. And always profile shaders on a mid-range phone: desktop frame rate tells you almost nothing about fill-rate-bound work.',
            'نوشتن همان یک شیدری که لازم داشتیم به‌جای وارد کردن فریم‌ورکی که می‌تواند هر شیدری بنویسد، ۹۳ درصد جاوااسکریپت را حذف کرد. ساختن نسخهٔ HTML ایستا در ابتدا یعنی حالت جایگزین رایگان بود نه فکر بعدی. و همیشه شیدرها را روی گوشی میان‌رده پروفایل بگیرید: نرخ فریم دسکتاپ دربارهٔ کار محدودشده به نرخ پرکردن تقریباً هیچ نمی‌گوید.')),

 'cmsflow': dict(
   role=('Full-stack engineer', 'مهندس فول‌استک'),
   arch="""editor                   CMS                      site
──────                   ───                      ────
draft ──┐
        │  ┌────────────────────┐
        ├─►│ live preview       │  same renderer
        │  │ (draft mode)       │  as production
        │  └─────────┬──────────┘
        │            ▼
        │  ┌────────────────────┐
        ├─►│ scheduled publish  │  timezone aware
        │  └─────────┬──────────┘
        │            ▼
        │  ┌────────────────────┐   ┌──────────────┐
        └─►│ revalidate by tag  │──►│ ISR: 11 s to │
           └─────────┬──────────┘   │ live         │
                     ▼               └──────────────┘
           ┌────────────────────┐
           │ rollback restores  │  content AND
           │ full snapshot      │  media refs
           └────────────────────┘""",
   challenge=('Every content change required a developer to run a deploy, so editors batched updates weekly and time-sensitive content went out late. A previous headless CMS had been abandoned because its preview showed a different layout from production, so editors did not trust it and published blind.',
              'هر تغییر محتوا نیازمند یک توسعه‌دهنده برای اجرای استقرار بود، پس سردبیرها به‌روزرسانی‌ها را هفتگی دسته می‌کردند و محتوای حساس به زمان دیر منتشر می‌شد. یک CMS هدلس قبلی رها شده بود چون پیش‌نمایشش چیدمانی متفاوت از تولید نشان می‌داد، پس سردبیرها به آن اعتماد نمی‌کردند و کورکورانه منتشر می‌کردند.'),
   research=('A SaaS CMS was the obvious choice and was rejected on one requirement: content had to stay in the client\'s own database for regulatory reasons. Building on Prisma and PostgreSQL with ISR gave the same editor experience without moving the data. The trade-off is that we now maintain the CMS, which was accepted with an explicit maintenance budget rather than discovered later.',
             'یک CMS ابری انتخاب بدیهی بود و به‌خاطر یک الزام رد شد: محتوا به دلایل مقرراتی باید در پایگاه دادهٔ خود مشتری می‌ماند. ساختن روی Prisma و PostgreSQL با ISR همان تجربهٔ سردبیر را بدون جابه‌جایی داده داد. مصالحه‌اش این است که حالا خودمان CMS را نگه می‌داریم، که با بودجهٔ نگهداری صریح پذیرفته شد نه اینکه بعداً کشف شود.'),
   design=('Preview renders through the exact production code path in draft mode, so what an editor sees is what ships — the previous system\'s failure was a separate preview renderer, and no amount of care keeps two renderers identical. Publishing revalidates by cache tag rather than rebuilding the site, which is what makes it 11 seconds instead of 6 minutes. Rollback restores a full snapshot including media references.',
           'پیش‌نمایش دقیقاً از همان مسیر کد تولید در حالت پیش‌نویس رندر می‌شود، پس آنچه سردبیر می‌بیند همان چیزی است که منتشر می‌شود — شکست سامانهٔ قبلی یک رندرکنندهٔ پیش‌نمایش جدا بود، و هیچ مقدار دقتی دو رندرکننده را یکسان نگه نمی‌دارد. انتشار به‌جای بازسازی سایت، بر اساس برچسب کش دوباره اعتبارسنجی می‌کند، و همین است که ۱۱ ثانیه‌اش می‌کند نه ۶ دقیقه. بازگردانی یک عکس فوری کامل شامل ارجاعات رسانه را برمی‌گرداند.'),
   development=('The first rollback implementation restored text but not media, so reverting a post left it referencing images that had been replaced. Making media immutable — a new upload never overwrites, it creates a new object — fixed it and also removed a class of caching bugs. Storage cost rose slightly and was worth it.',
                'اولین پیاده‌سازی بازگردانی متن را برمی‌گرداند اما رسانه را نه، پس بازگرداندن یک پست آن را با ارجاع به تصاویری رها می‌کرد که جایگزین شده بودند. تغییرناپذیر کردن رسانه — بارگذاری جدید هرگز بازنویسی نمی‌کند، یک شیء جدید می‌سازد — حلش کرد و یک دستهٔ کامل از باگ‌های کش را هم حذف کرد. هزینهٔ ذخیره‌سازی کمی بالا رفت و ارزشش را داشت.'),
   learned=('One renderer for preview and production, always — two renderers diverge and destroy the trust that makes a CMS usable, which is exactly what killed the previous system. Immutable media turned out to solve rollback and caching simultaneously, and it is the design I would now start with rather than arrive at.',
            'یک رندرکننده برای پیش‌نمایش و تولید، همیشه — دو رندرکننده واگرا می‌شوند و اعتمادی را که CMS را قابل استفاده می‌کند نابود می‌کنند، که دقیقاً همان چیزی است که سامانهٔ قبلی را کشت. رسانهٔ تغییرناپذیر معلوم شد هم‌زمان بازگردانی و کش را حل می‌کند، و طراحی‌ای است که حالا با آن شروع می‌کنم نه اینکه به آن برسم.')),
}
