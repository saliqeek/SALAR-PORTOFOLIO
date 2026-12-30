# -*- coding: utf-8 -*-
"""Case-study notes: Hardware & Control (8 of 10; kiln and vibe use add())."""

NOTES = {
 # ─────────────────────────────────── HARDWARE (8 remaining)
 'bottling': dict(
   role=('Controls and network engineer', 'مهندس کنترل و شبکه'),
   arch="""legacy islands            TSN backbone             cell
──────────────            ────────────             ────
Profibus  ─┐
DeviceNet ─┼─► ┌──────────┐  IEEE 802.1Qbv  ┌──────────────┐
CC-Link   ─┼─► │ protocol │ ═══════════════►│ S7-1500 ×4   │
ASi       ─┘   │ gateway  │  scheduled       │ 1 ms cycle   │
               └──────────┘  traffic         └──────┬───────┘
                                                    │ OPC UA
               ┌───────────────┐                    ▼
               │ grandmaster   │            ┌──────────────┐
               │ clock 802.1AS │───────────►│ MES / SCADA  │
               └───────────────┘  ±1 µs     └──────────────┘""",
   challenge=(
     'A bottling line from 1994 ran four incompatible fieldbuses, and the filler and capper drifted out of phase whenever the line changed speed. Each phase error produced a spill that stopped the line for eleven minutes. Replacing the machines was quoted at €2.4M; the budget was a tenth of that, so the network had to change instead of the mechanics.',
     'خط بطری‌پرکنی ساخت ۱۹۹۴ چهار فیلدباس ناسازگار داشت و هرگاه سرعت خط عوض می‌شد، پرکن و درب‌بند از فاز خارج می‌شدند. هر خطای فاز یک ریزش تولید می‌کرد که خط را یازده دقیقه متوقف می‌کرد. تعویض ماشین‌آلات ۲٫۴ میلیون یورو قیمت خورد؛ بودجه یک‌دهم آن بود، پس شبکه باید عوض می‌شد نه مکانیک.'),
   research=(
     'Plain switched Ethernet was tested first and rejected: under load the jitter reached 8 ms, far beyond the 1 ms the motion profile needed. EtherCAT would have been deterministic but demanded replacing every drive. TSN with 802.1Qbv scheduling let the existing PROFINET drives keep working while guaranteeing the time-critical traffic a reserved window, so it was chosen on migration cost rather than on technical elegance.',
     'ابتدا اترنت سوئیچی ساده آزمایش و رد شد: زیر بار، جیتر به ۸ میلی‌ثانیه می‌رسید، بسیار فراتر از ۱ میلی‌ثانیه‌ای که پروفایل حرکت نیاز داشت. EtherCAT قطعی بود اما تعویض همهٔ درایوها را می‌طلبید. TSN با زمان‌بندی 802.1Qbv اجازه داد درایوهای PROFINET موجود کار کنند و در عین حال به ترافیک حساس به زمان پنجرهٔ رزروشده بدهد، پس بر اساس هزینهٔ مهاجرت انتخاب شد نه ظرافت فنی.'),
   design=(
     'Traffic was split into three classes: scheduled (motion, reserved window), reserved (I/O), and best-effort (diagnostics, video). The grandmaster clock is redundant with automatic failover, because a single clock source would have turned a network fault into a mechanical crash. Legacy buses were not migrated — they terminate at a protocol gateway, which was the decision that kept the project inside budget.',
     'ترافیک به سه کلاس تقسیم شد: زمان‌بندی‌شده (حرکت، پنجرهٔ رزرو)، رزروشده (ورودی/خروجی) و بهترین‌تلاش (عیب‌یابی، ویدیو). ساعت مرجع افزونه با جابه‌جایی خودکار است، چون منبع ساعت واحد یک خطای شبکه را به تصادف مکانیکی تبدیل می‌کرد. باس‌های قدیمی مهاجرت نکردند — به یک گیت‌وی پروتکل ختم می‌شوند، و همین تصمیم پروژه را داخل بودجه نگه داشت.'),
   development=(
     'Commissioning revealed that two switches from different vendors disagreed on how to handle a Qbv gate-close event mid-frame: one truncated, the other queued. The result was a 3 ms outlier roughly once an hour — rare enough to look random, frequent enough to spill. Standardising on one switch family for the scheduled domain removed it. Mixed-vendor TSN is specified but not yet reliably interoperable.',
     'راه‌اندازی نشان داد دو سوئیچ از دو سازنده دربارهٔ رفتار با رویداد بسته‌شدن گیت Qbv وسط فریم اختلاف دارند: یکی کوتاه می‌کرد، دیگری صف می‌کرد. نتیجه یک داده‌ی پرت ۳ میلی‌ثانیه‌ای تقریباً هر ساعت بود — آن‌قدر نادر که تصادفی به‌نظر برسد، آن‌قدر مکرر که ریزش بسازد. یکسان‌سازی روی یک خانوادهٔ سوئیچ برای دامنهٔ زمان‌بندی‌شده حذفش کرد. TSN چندسازنده‌ای مشخصات دارد اما هنوز قابل‌اتکا هم‌کار نیست.'),
   learned=(
     'I budgeted two days for network commissioning and it took nine, entirely because of that vendor interop gap. TSN conformance certificates say a device implements the standard; they do not say two certified devices behave identically at the edges. On the next line I built an interop test rig before ordering hardware, which cost two days and saved a fortnight.',
     'دو روز برای راه‌اندازی شبکه بودجه گرفته بودم و نه روز طول کشید، کاملاً به‌خاطر همان شکاف هم‌کاری سازندگان. گواهی انطباق TSN می‌گوید دستگاه استاندارد را پیاده کرده؛ نمی‌گوید دو دستگاه گواهی‌شده در لبه‌ها یکسان رفتار می‌کنند. در خط بعدی پیش از سفارش سخت‌افزار یک بستر تست هم‌کاری ساختم که دو روز هزینه داشت و دو هفته صرفه‌جویی کرد.')),

 'safeguard': dict(
   role=('Functional safety engineer', 'مهندس ایمنی عملکردی'),
   arch="""demand path (SIL 2, 1oo2)              diagnostic path
─────────────────────────              ───────────────
light curtain ─┬─► ┌─────────┐
               │   │ safety  │ ─────► contactor K1 ─┐
e-stop ────────┼─► │ relay A │                      ├─► press
               │   └─────────┘                      │   ram
two-hand ──────┤   ┌─────────┐                      │
               └─► │ safety  │ ─────► contactor K2 ─┘
                   │ relay B │
                   └─────────┘   both must open
                        │
                        │ readback   ┌──────────────┐
                        └───────────►│ standard PLC │
                                     │ logs + CRA   │
                                     │ SBOM, no     │
                                     │ safety role  │
                                     └──────────────┘""",
   challenge=(
     'A 400-tonne hydraulic press had a stop response of 240 ms measured at the ram, against a 250 ms limit derived from the light-curtain distance. It passed, but with almost no margin, and the plant wanted to move the curtain closer to improve ergonomics. That meant a redesign to SIL 2 with a documented response time under 20 ms, and from September 2026 the same product also had to satisfy Cyber Resilience Act vulnerability reporting.',
     'یک پرس هیدرولیک ۴۰۰ تنی زمان توقف ۲۴۰ میلی‌ثانیه اندازه‌گیری‌شده روی سنبه داشت، در برابر حد ۲۵۰ میلی‌ثانیه‌ای که از فاصلهٔ پردهٔ نوری می‌آمد. قبول می‌شد، اما تقریباً بدون حاشیه، و کارخانه می‌خواست پرده را برای ارگونومی بهتر نزدیک‌تر کند. یعنی بازطراحی تا SIL 2 با زمان پاسخ مستندشدهٔ زیر ۲۰ میلی‌ثانیه، و از سپتامبر ۲۰۲۶ همان محصول باید گزارش‌دهی آسیب‌پذیری قانون تاب‌آوری سایبری را هم برآورده می‌کرد.'),
   research=(
     'A safety PLC would have been the obvious choice and was costed first. But the certification effort scales with how much software sits in the demand path, and here the logic was simple enough — three inputs, one output, no sequencing — that hardwired dual-channel safety relays achieved the same SIL with a fraction of the evidence burden. The standard PLC was kept, demoted to logging only, which also kept it outside the safety-related CRA scope.',
     'یک PLC ایمنی انتخاب بدیهی بود و اول قیمت‌گذاری شد. اما تلاش گواهی با میزان نرم‌افزاری که در مسیر تقاضا می‌نشیند مقیاس می‌گیرد، و اینجا منطق آن‌قدر ساده بود — سه ورودی، یک خروجی، بدون توالی — که رله‌های ایمنی دوکاناله سیم‌کشی‌شده همان SIL را با کسری از بار شواهد به دست آوردند. PLC استاندارد ماند اما به نقش فقط-ثبت تنزل یافت، که آن را از دامنهٔ ایمنی‌محورِ CRA هم بیرون نگه داشت.'),
   design=(
     'The architecture is 1oo2 with cross-monitoring: two independent relays each drive a contactor, both must open, and each reads back the other\'s state. Diagnostic coverage comes from forced dynamic testing on every cycle rather than periodic proof tests, which suits a press that cycles constantly. The deliberate trade-off is cost — two contactors and two relays instead of one of each — bought in exchange for a much shorter certification file.',
     'معماری 1oo2 با پایش متقابل است: دو رلهٔ مستقل هرکدام یک کنتاکتور را می‌رانند، هر دو باید باز شوند و هرکدام وضعیت دیگری را بازخوانی می‌کند. پوشش تشخیصی از تست دینامیک اجباری در هر سیکل می‌آید نه تست‌های اثبات دوره‌ای، که مناسب پرسی است که مدام سیکل می‌زند. مصالحهٔ عمدی هزینه است — دو کنتاکتور و دو رله به‌جای یکی از هرکدام — که در ازای پرونده‌ی گواهی بسیار کوتاه‌تر خریده شد.'),
   development=(
     'Measured stop time came in at 18 ms, but only after finding that the hydraulic dump valve response dominated the budget: the electrical chain took 4 ms and the valve took the rest. No amount of controller optimisation would have helped. The fix was mechanical — a larger pilot orifice — which is worth stating because the initial brief assumed this was an electronics problem.',
     'زمان توقف اندازه‌گیری‌شده ۱۸ میلی‌ثانیه درآمد، اما فقط پس از کشف اینکه پاسخ شیر تخلیهٔ هیدرولیک بر بودجه غالب است: زنجیرهٔ الکتریکی ۴ میلی‌ثانیه می‌گرفت و شیر بقیه را. هیچ مقدار بهینه‌سازی کنترلر کمکی نمی‌کرد. راه‌حل مکانیکی بود — دهانهٔ پایلوت بزرگ‌تر — و ارزش گفتن دارد چون شرح اولیهٔ کار فرض کرده بود این مسئلهٔ الکترونیک است.'),
   learned=(
     'Measure the whole chain before optimising any part of it. I spent a week shaving microseconds off a controller that contributed 4 ms to a 240 ms problem. The second lesson is that keeping software out of the demand path is often cheaper than proving the software is safe — an unpopular conclusion with engineers, including me.',
     'کل زنجیره را پیش از بهینه‌سازی هر بخشی از آن اندازه بگیرید. یک هفته صرف تراشیدن میکروثانیه از کنترلری کردم که ۴ میلی‌ثانیه از یک مسئلهٔ ۲۴۰ میلی‌ثانیه‌ای را می‌ساخت. درس دوم اینکه بیرون نگه‌داشتن نرم‌افزار از مسیر تقاضا اغلب ارزان‌تر از اثبات ایمن‌بودن نرم‌افزار است — نتیجه‌ای که مهندسان، از جمله خودم، دوستش ندارند.')),

 'gateway': dict(
   role=('Embedded Linux engineer', 'مهندس لینوکس نهفته'),
   arch="""plant floor                gateway                   cloud
───────────                ───────                   ─────
Modbus RTU ──┐        ┌──────────────────┐
(RS-485)     │        │ secure boot      │
             ├───────►│ dm-verity rootfs │
CAN 2.0B ────┤        │                  │  mTLS   ┌─────────┐
             │        │ ┌──────────────┐ │ ───────►│ MQTT    │
4–20 mA ─────┘        │ │ normaliser   │ │  8883   │ broker  │
                      │ │ 40k tags/s   │ │         └─────────┘
                      │ └──────┬───────┘ │
                      │        ▼         │         ┌─────────┐
                      │ ┌──────────────┐ │ ───────►│ SBOM +  │
                      │ │ store & fwd  │ │         │ CVE     │
                      │ │ 72 h buffer  │ │         │ feed    │
                      │ └──────────────┘ │         └─────────┘
                      └──────────────────┘""",
   challenge=(
     'Twelve production sites needed their legacy Modbus and CAN equipment reporting to a central platform, but the plants had intermittent connectivity and the security team refused any device that could not prove what software it was running. From September 2026 the Cyber Resilience Act also requires exploited-vulnerability reporting within 24 hours, which is an operational commitment, not a firmware feature.',
     'دوازده سایت تولیدی نیاز داشتند تجهیزات قدیمی Modbus و CAN‌شان به یک پلتفرم مرکزی گزارش دهند، اما کارخانه‌ها اتصال ناپایدار داشتند و تیم امنیت هر دستگاهی را که نمی‌توانست اثبات کند چه نرم‌افزاری اجرا می‌کند رد می‌کرد. از سپتامبر ۲۰۲۶ قانون تاب‌آوری سایبری گزارش آسیب‌پذیری بهره‌برداری‌شده ظرف ۲۴ ساعت را هم الزام می‌کند، که یک تعهد عملیاتی است نه یک قابلیت فرم‌ویر.'),
   research=(
     'Off-the-shelf industrial gateways were evaluated and most failed the same test: they could not produce a bill of materials for their own firmware. Yocto with a locked-down layer set was chosen over Debian because it makes the SBOM a build artefact rather than an audit exercise. The cost is a slower development loop, which was mitigated by keeping application code in containers that deploy independently of the base image.',
     'گیت‌وی‌های صنعتی آماده ارزیابی شدند و بیشترشان در یک آزمون یکسان رد شدند: نمی‌توانستند فهرست اجزای فرم‌ویر خودشان را تولید کنند. Yocto با مجموعه‌لایهٔ قفل‌شده به‌جای Debian انتخاب شد چون SBOM را به یک خروجی بیلد تبدیل می‌کند نه یک تمرین ممیزی. هزینه‌اش حلقهٔ توسعهٔ کندتر است، که با نگه‌داشتن کد برنامه در کانتینرهایی که مستقل از ایمیج پایه مستقر می‌شوند جبران شد.'),
   design=(
     'The gateway normalises everything to a single tag model before publishing, so downstream consumers never learn whether a value came from Modbus or CAN. Store-and-forward buffers 72 hours locally because the worst observed outage was 61 hours. Secure boot plus dm-verity means a modified rootfs will not boot at all — chosen over signature-checking at runtime, which detects tampering but only after the tampered code has run.',
     'گیت‌وی همه‌چیز را پیش از انتشار به یک مدل تگ واحد نرمال می‌کند، پس مصرف‌کنندگان پایین‌دست هرگز نمی‌فهمند مقدار از Modbus آمده یا CAN. ذخیره-و-ارسال ۷۲ ساعت محلی بافر می‌کند چون بدترین قطعی مشاهده‌شده ۶۱ ساعت بود. راه‌اندازی امن به‌همراه dm-verity یعنی rootfs دستکاری‌شده اصلاً بالا نمی‌آید — که بر بررسی امضا در زمان اجرا ترجیح داده شد، چون آن دستکاری را تشخیص می‌دهد اما فقط پس از اجرای کد دستکاری‌شده.'),
   development=(
     'Throughput collapsed from 40k to about 6k tags per second once TLS was enabled on the older gateway hardware, which had no crypto accelerator. Batching publishes into 100 ms windows and enabling session resumption recovered most of it. The remaining gap was closed by moving to a SoC with an ARM CryptoCell, a hardware change discovered late because early load tests ran without encryption.',
     'با فعال‌شدن TLS روی سخت‌افزار قدیمی‌تر گیت‌وی که شتاب‌دهندهٔ رمزنگاری نداشت، توان عملیاتی از ۴۰ هزار به حدود ۶ هزار تگ در ثانیه سقوط کرد. دسته‌بندی انتشارها در پنجره‌های ۱۰۰ میلی‌ثانیه‌ای و فعال‌کردن از‌سرگیری نشست بیشترش را بازیافت. شکاف باقی‌مانده با مهاجرت به SoC دارای ARM CryptoCell بسته شد؛ تغییری سخت‌افزاری که دیر کشف شد چون تست‌های بار اولیه بدون رمزنگاری اجرا شده بودند.'),
   learned=(
     'Never benchmark without the security layer enabled. The 85% throughput loss was entirely predictable and I simply had not measured it, which turned a software schedule into a hardware respin. On CRA specifically: the technical requirements are the easy part, and the 24-hour reporting obligation is what actually needs organisational design.',
     'هرگز بدون لایهٔ امنیتی فعال بنچمارک نگیرید. آن افت ۸۵ درصدی توان کاملاً قابل پیش‌بینی بود و من صرفاً اندازه‌اش نگرفته بودم، که یک زمان‌بندی نرم‌افزاری را به بازطراحی سخت‌افزار تبدیل کرد. مشخصاً دربارهٔ CRA: الزامات فنی بخش آسان ماجراست، و تعهد گزارش‌دهی ۲۴ساعته چیزی است که واقعاً طراحی سازمانی می‌خواهد.')),

 'smartmeter': dict(
   role=('Hardware security engineer', 'مهندس امنیت سخت‌افزار'),
   arch="""metrology                secure element            utility
─────────                ──────────────            ───────
3× shunt ──┐
           │  SPI   ┌────────────────┐
3× CT ─────┼───────►│ ADE9000 AFE    │
           │        │ class 0.5S     │
voltage ───┘        └───────┬────────┘
                            │ raw energy
                            ▼
                    ┌────────────────┐
                    │ OpenTitan RoT  │  keys never leave
                    │ ML-DSA sign    │  the boundary
                    │ ML-KEM wrap    │
                    └───────┬────────┘
                            │ signed reading
                            ▼           ┌──────────────┐
                    ┌────────────────┐  │ head-end     │
                    │ DLMS/COSEM     │─►│ verify sig   │
                    └────────────────┘  └──────────────┘""",
   challenge=(
     'A utility deploying meters with a 20-year service life had to answer a procurement question it could not previously answer: what happens to billing integrity when a cryptographically relevant quantum computer exists. Meters signed with ECDSA today would need a field replacement that costs more than the meters. Migration also could not break the DLMS/COSEM head-end already in production.',
     'شرکت برقی که کنتورهایی با عمر خدمت ۲۰ ساله مستقر می‌کرد باید به پرسشی در تدارکات پاسخ می‌داد که پیش‌تر نمی‌توانست: بر سر یکپارچگی صورت‌حساب چه می‌آید وقتی رایانهٔ کوانتومی مرتبط با رمزنگاری وجود داشته باشد. کنتورهایی که امروز با ECDSA امضا می‌کنند به تعویض میدانی نیاز پیدا می‌کردند که از خود کنتورها گران‌تر است. مهاجرت همچنین نباید سامانهٔ مرکزی DLMS/COSEM موجود در تولید را می‌شکست.'),
   research=(
     'ML-DSA (Dilithium) and Falcon were both viable. Falcon has smaller signatures, which matters on a constrained uplink, but its reference implementation needs floating-point and is notoriously hard to make constant-time on a small core. ML-DSA was chosen for implementation safety over bandwidth, and the larger signature was absorbed by reducing reporting frequency from 15 to 30 minutes — a change the tariff model tolerated.',
     'هر دو گزینهٔ ML-DSA (دیلیتیوم) و Falcon قابل استفاده بودند. Falcon امضاهای کوچک‌تری دارد که روی لینک بالارو محدود اهمیت دارد، اما پیاده‌سازی مرجعش به ممیز شناور نیاز دارد و معروف است که سخت می‌توان روی هستهٔ کوچک زمان-ثابتش کرد. ML-DSA به‌خاطر ایمنی پیاده‌سازی بر پهنای باند ترجیح داده شد و امضای بزرگ‌تر با کاهش فراوانی گزارش از ۱۵ به ۳۰ دقیقه جذب شد — تغییری که مدل تعرفه تحملش کرد.'),
   design=(
     'The signing key is generated inside an OpenTitan-based secure element and has no export path, so even full firmware compromise cannot exfiltrate it. Metrology and security are separate silicon: the analogue front end has no network access, and the secure element cannot alter a reading, only attest to it. Both classical ECDSA and ML-DSA signatures are emitted during the transition so the head-end can migrate at its own pace.',
     'کلید امضا داخل یک المان امن مبتنی بر OpenTitan تولید می‌شود و هیچ مسیر خروجی ندارد، پس حتی مصالحهٔ کامل فرم‌ویر هم نمی‌تواند استخراجش کند. اندازه‌شناسی و امنیت روی سیلیکون جدا هستند: بخش آنالوگ ورودی دسترسی شبکه ندارد و المان امن نمی‌تواند قرائت را تغییر دهد، فقط می‌تواند گواهی‌اش کند. در دورهٔ گذار هر دو امضای ECDSA کلاسیک و ML-DSA صادر می‌شوند تا سامانهٔ مرکزی با سرعت خودش مهاجرت کند.'),
   development=(
     'Signing latency was 340 ms on first integration, enough to miss the metering window. Profiling showed 80% of it was not the lattice arithmetic but the SPI transfer of the message to the secure element, done byte-at-a-time by the vendor driver. Switching to DMA burst transfers brought it to 38 ms. The cryptography was never the bottleneck, which is usually the case.',
     'تأخیر امضا در یکپارچه‌سازی اول ۳۴۰ میلی‌ثانیه بود، به‌اندازهٔ کافی برای از دست دادن پنجرهٔ اندازه‌گیری. پروفایل‌گیری نشان داد ۸۰ درصدش نه محاسبات مشبکه‌ای بلکه انتقال SPI پیام به المان امن است که درایور سازنده بایت‌به‌بایت انجام می‌داد. تعویض به انتقال انفجاری DMA به ۳۸ میلی‌ثانیه رساندش. رمزنگاری هرگز گلوگاه نبود، که معمولاً همین‌طور است.'),
   learned=(
     'Post-quantum migration is mostly an integration problem, not a cryptography problem. The algorithms are standardised and the libraries work; what breaks is everything around them — key storage, message sizes, transport, and the head-end that was written assuming a 64-byte signature. Budget accordingly, and dual-sign during transition even though it doubles the payload.',
     'مهاجرت پساکوانتومی عمدتاً مسئلهٔ یکپارچه‌سازی است نه مسئلهٔ رمزنگاری. الگوریتم‌ها استاندارد شده‌اند و کتابخانه‌ها کار می‌کنند؛ آنچه می‌شکند همه‌چیزِ پیرامون آن‌هاست — ذخیرهٔ کلید، اندازهٔ پیام، انتقال، و سامانهٔ مرکزی که با فرض امضای ۶۴ بایتی نوشته شده. بر همین اساس بودجه بگیرید و در دورهٔ گذار دوگانه امضا کنید حتی اگر بار داده را دو برابر کند.')),

 'agrimesh': dict(
   role=('RF and embedded engineer', 'مهندس RF و نهفته'),
   arch="""field nodes              relay tier              backhaul
───────────              ──────────              ────────
soil probe ─┐
(×48)       │ LoRa 868  ┌────────────┐
            ├──────────►│ mesh relay │
weather ────┤  SF7–SF12 │ solar 5 W  │
station ────┤           └─────┬──────┘
            │                 │ store & forward
valve ──────┘                 ▼
actuator            ┌──────────────────┐   NTN
                    │ satellite modem  │ ═══════► LEO
                    │ 3GPP NTN NB-IoT  │          constellation
                    └──────────────────┘              │
                                                      ▼
                    no terrestrial cell         ┌──────────┐
                    coverage on this site       │ farm SaaS│
                                                └──────────┘""",
   challenge=(
     'An irrigation operator farmed 1,100 hectares with no cellular coverage and no practical way to trench fibre. Existing telemetry meant a technician driving the fields weekly with a handheld reader, so decisions were always a week stale. Water allocation penalties made that delay expensive: over-irrigation on one block had cost €38,000 the previous season.',
     'یک بهره‌بردار آبیاری ۱٬۱۰۰ هکتار را بدون پوشش سلولی و بدون راه عملی برای کانال‌کشی فیبر کشت می‌کرد. تله‌متری موجود یعنی یک تکنسین که هفتگی با قرائت‌گر دستی مزارع را می‌گشت، پس تصمیم‌ها همیشه یک هفته کهنه بودند. جریمه‌های تخصیص آب آن تأخیر را گران می‌کرد: آبیاری بیش از حد یک قطعه فصل قبل ۳۸ هزار یورو هزینه داشت.'),
   research=(
     'Three backhaul options were compared on five-year total cost: a private LTE cell (high capex, needed a mast and power), traditional GEO satellite (high latency and cost per byte), and 3GPP NTN over LEO. NTN won because the payload is tiny and tolerant of minutes of delay — 14 bytes per node per hour — so the per-byte cost that usually rules out satellite simply did not bite at this volume.',
     'سه گزینهٔ بک‌هال بر اساس هزینهٔ کل پنج‌ساله مقایسه شدند: سلول LTE خصوصی (سرمایهٔ اولیهٔ بالا، نیازمند دکل و برق)، ماهوارهٔ GEO سنتی (تأخیر و هزینهٔ هر بایت بالا) و 3GPP NTN روی LEO. NTN برنده شد چون بار داده کوچک و نسبت به چند دقیقه تأخیر بردبار است — ۱۴ بایت به‌ازای هر نود در ساعت — پس هزینهٔ هر بایتی که معمولاً ماهواره را رد می‌کند در این حجم اصلاً گاز نمی‌گرفت.'),
   design=(
     'Field nodes never talk to the satellite: they mesh over LoRa to solar-powered relays, and only the relays hold an NTN modem. That keeps the expensive, power-hungry component down to four units instead of forty-eight. Spreading factor is adaptive per link, and the mesh is deliberately store-and-forward rather than routed, because a routing protocol would have needed more state than the nodes have RAM.',
     'نودهای مزرعه هرگز با ماهواره حرف نمی‌زنند: روی LoRa به رله‌های خورشیدی مش می‌شوند و فقط رله‌ها مودم NTN دارند. این کار قطعهٔ گران و پرمصرف را به چهار واحد به‌جای چهل‌وهشت می‌رساند. ضریب گسترش برای هر لینک تطبیقی است و مش عمداً ذخیره-و-ارسال است نه مسیریابی‌شده، چون پروتکل مسیریابی به وضعیتی بیش از RAM نودها نیاز داشت.'),
   development=(
     'Link budget calculations said the far corner of the property would work at SF10. In practice a hedgerow that grew 1.5 m over the season pushed it to SF12 and then to nothing. Adding one relay fixed it, but the real fix was adding link-margin telemetry to every node so degradation shows up as a trend before it becomes an outage.',
     'محاسبات بودجهٔ لینک می‌گفت گوشهٔ دور ملک با SF10 کار می‌کند. در عمل یک پرچین که در طول فصل ۱٫۵ متر رشد کرد آن را به SF12 و بعد به هیچ رساند. افزودن یک رله حلش کرد، اما راه‌حل واقعی افزودن تله‌متری حاشیهٔ لینک به هر نود بود تا افت پیش از تبدیل‌شدن به قطعی، به‌صورت روند دیده شود.'),
   learned=(
     'RF link budgets assume a static world and farms are not static. Crops grow, equipment moves, and a margin that looked generous in March is gone by August. Every wireless deployment I do now ships link-margin as a first-class metric alongside the sensor data, because the network degrading is more common than the sensor failing.',
     'بودجهٔ لینک RF جهان را ایستا فرض می‌کند و مزرعه ایستا نیست. محصول رشد می‌کند، تجهیزات جابه‌جا می‌شوند و حاشیه‌ای که در مارس سخاوتمندانه به‌نظر می‌رسید تا آگوست رفته است. هر استقرار بی‌سیمی که حالا انجام می‌دهم حاشیهٔ لینک را به‌عنوان یک متریک درجه‌یک کنار دادهٔ سنسور ارسال می‌کند، چون افت شبکه شایع‌تر از خرابی سنسور است.')),

 'motorctl': dict(
   role=('Motion control engineer', 'مهندس کنترل حرکت'),
   arch="""feedback                 controller               power
────────                 ──────────               ─────
encoder ───┐
20-bit     │  EnDat  ┌──────────────┐
           ├────────►│ FOC loop     │  SVPWM  ┌──────────┐
current ───┤  16 kHz │ 16 kHz       │ ───────►│ SiC 3-ph │
sense ×3   │         │              │         │ inverter │
           │         │ ┌──────────┐ │         └────┬─────┘
temp ──────┘         │ │ learned  │ │              │
                     │ │ friction │ │              ▼
                     │ │ model    │ │           motor
                     │ └──────────┘ │           + load
                     └──────┬───────┘
                            │ 1 kHz telemetry
                            ▼
                     ┌──────────────┐
                     │ adaptation   │ retrains offline,
                     │ service      │ deploys as table
                     └──────────────┘""",
   challenge=(
     'A pick-and-place gantry lost accuracy as it warmed up: cold, it settled within 12 µm; after four hours of production, 60 µm. The mechanical cause was thermal growth and changing friction in the linear guides. Retuning by hand each shift was not viable, and mechanical compensation would have meant rebuilding the gantry.',
     'یک گنتری چیدمان قطعه با گرم‌شدن دقتش را از دست می‌داد: سرد، در ۱۲ میکرومتر می‌نشست؛ پس از چهار ساعت تولید، ۶۰ میکرومتر. علت مکانیکی رشد حرارتی و تغییر اصطکاک در راهنماهای خطی بود. تنظیم دستی در هر شیفت عملی نبود و جبران مکانیکی یعنی بازسازی گنتری.'),
   research=(
     'Classical gain scheduling against temperature was tried first and recovered about half the error, because friction depends on more than temperature — velocity history and dwell time matter too. A small learned model over those inputs captured the rest. Reinforcement learning was considered and rejected: it needs exploration on a machine that cannot afford bad moves, so supervised learning on logged production data was used instead.',
     'ابتدا زمان‌بندی بهرهٔ کلاسیک بر حسب دما امتحان شد و حدود نیمی از خطا را جبران کرد، چون اصطکاک به چیزی بیش از دما وابسته است — تاریخچهٔ سرعت و زمان توقف هم مهم‌اند. یک مدل یادگرفتهٔ کوچک روی همان ورودی‌ها بقیه را گرفت. یادگیری تقویتی بررسی و رد شد: به کاوش روی ماشینی نیاز دارد که توان حرکت بد را ندارد، پس به‌جایش یادگیری بانظارت روی دادهٔ ثبت‌شدهٔ تولید استفاده شد.'),
   design=(
     'The learned model never runs inside the 16 kHz control loop. It produces a friction feed-forward table offline, which the deterministic FOC loop reads. That boundary is deliberate: the real-time path stays analysable and certifiable, and a bad model degrades accuracy rather than causing an uncommanded move. Model updates are versioned and can be rolled back from the HMI.',
     'مدل یادگرفته هرگز داخل حلقهٔ کنترل ۱۶ کیلوهرتزی اجرا نمی‌شود. به‌صورت آفلاین یک جدول پیش‌خور اصطکاک تولید می‌کند که حلقهٔ قطعی FOC می‌خواندش. این مرز عمدی است: مسیر بلادرنگ قابل تحلیل و گواهی می‌ماند و مدل بد به‌جای ایجاد حرکت بدون فرمان، دقت را کاهش می‌دهد. به‌روزرسانی مدل نسخه‌بندی می‌شود و از HMI قابل بازگردانی است.'),
   development=(
     'The first model overfitted to the specific product being run during data collection and made settling worse on a different part. Adding the part programme identifier as an input, and refusing to apply the model for programmes with fewer than 500 logged moves, fixed it. The fallback is the classical gain schedule, which is always present underneath.',
     'مدل اول روی همان محصول خاصی که هنگام جمع‌آوری داده در حال تولید بود بیش‌برازش کرد و نشست را روی قطعهٔ دیگری بدتر کرد. افزودن شناسهٔ برنامهٔ قطعه به‌عنوان ورودی و امتناع از اعمال مدل برای برنامه‌های با کمتر از ۵۰۰ حرکت ثبت‌شده حلش کرد. بازگشت به زمان‌بندی بهرهٔ کلاسیک است که همیشه زیرش حاضر است.'),
   learned=(
     'Keeping the model outside the real-time loop cost some performance and bought the ability to ship at all — a safety reviewer will not certify a neural network in a 16 kHz path, and arguing otherwise wastes months. The overfitting incident also taught me to gate model application on data sufficiency rather than trusting validation metrics from a narrow production window.',
     'نگه‌داشتن مدل بیرون حلقهٔ بلادرنگ کمی کارایی هزینه داشت و در عوض امکان انتشار را خرید — ممیز ایمنی شبکهٔ عصبی در مسیر ۱۶ کیلوهرتزی را گواهی نمی‌کند و بحث کردن سر آن ماه‌ها تلف می‌کند. حادثهٔ بیش‌برازش هم یادم داد اعمال مدل را به کفایت داده مشروط کنم نه اعتماد به متریک‌های اعتبارسنجی از یک پنجرهٔ تولید باریک.')),

 'coldchain': dict(
   role=('Embedded and compliance engineer', 'مهندس نهفته و انطباق'),
   arch="""transport logger            immutable record         DPP
────────────────            ────────────────         ───
PT1000 ×4 ─┐
           │  ┌───────────────┐
door ──────┼─►│ MSP430 + RTC  │
sensor     │  │ ±0.1 °C, 60 s │
           │  │               │
GPS ───────┘  │ ATECC608 sign │
              └───────┬───────┘
                      │ per-record HMAC
                      ▼
              ┌───────────────┐  BLE   ┌──────────────┐
              │ 90-day flash  │ ──────►│ handset app  │
              │ ring buffer   │        └──────┬───────┘
              └───────────────┘               │ HTTPS
                                              ▼
                                    ┌──────────────────┐
                                    │ EU Digital       │
                                    │ Product Passport │
                                    │ append-only      │
                                    └──────────────────┘""",
   challenge=(
     'A pharmaceutical distributor had chain-of-custody records that auditors would not accept, because temperature logs lived in a spreadsheet that anyone could edit after the fact. A single disputed shipment had already forced the destruction of €120,000 of product that was probably fine. From 2026 the EU Digital Product Passport also required the record to be machine-readable and tamper-evident.',
     'یک توزیع‌کنندهٔ دارویی سوابق زنجیرهٔ نگهداری داشت که ممیزان نمی‌پذیرفتند، چون لاگ‌های دما در صفحه‌گسترده‌ای بودند که هرکسی می‌توانست بعداً ویرایشش کند. یک محمولهٔ مورد اختلاف پیش‌تر باعث امحای ۱۲۰ هزار یورو محصولی شده بود که احتمالاً سالم بود. از ۲۰۲۶ گذرنامهٔ دیجیتال محصول اتحادیهٔ اروپا هم الزام می‌کرد سابقه ماشین‌خوان و دستکاری‌آشکار باشد.'),
   research=(
     'A blockchain was proposed by the client and evaluated seriously, then rejected: the trust problem here is between a device and a verifier, not among mutually distrusting parties, so a per-record HMAC from a key held in a secure element gives the same tamper evidence without the operational overhead. The DPP itself provides the append-only, externally hosted record that a distributed ledger would otherwise have supplied.',
     'مشتری بلاکچین پیشنهاد داد و جدی ارزیابی شد، سپس رد شد: مسئلهٔ اعتماد اینجا بین یک دستگاه و یک راستی‌آزماست، نه میان طرف‌های بی‌اعتماد به هم، پس HMAC برای هر رکورد از کلیدی که در المان امن نگه‌داشته می‌شود همان آشکارسازی دستکاری را بدون سربار عملیاتی می‌دهد. خود DPP همان سابقهٔ فقط-افزودنی و میزبانی‌شدهٔ بیرونی را فراهم می‌کند که دفتر توزیع‌شده قرار بود بدهد.'),
   design=(
     'Each record is signed at the moment of capture, not at upload, so a gap in the sequence is detectable and an altered value fails verification. The logger stores 90 days in a ring buffer and survives a flat battery with a supercapacitor backed RTC, because a logger that loses its clock produces records no auditor will accept. Excursion alarms are computed on-device so the driver is told immediately rather than after the shipment lands.',
     'هر رکورد در لحظهٔ ثبت امضا می‌شود نه هنگام بارگذاری، پس شکاف در توالی قابل تشخیص است و مقدار تغییریافته در راستی‌آزمایی رد می‌شود. لاگر ۹۰ روز را در بافر حلقوی ذخیره می‌کند و با RTC پشتیبانی‌شده با ابرخازن از باتری خالی جان سالم به در می‌برد، چون لاگری که ساعتش را از دست بدهد رکوردی تولید می‌کند که هیچ ممیزی نمی‌پذیرد. هشدار انحراف روی دستگاه محاسبه می‌شود تا راننده فوراً مطلع شود نه پس از رسیدن محموله.'),
   development=(
     'Field units showed clock drift of up to 90 seconds a month at low temperature, enough to misorder records against a warehouse scan. The crystal was within spec; the load capacitors were not matched for the −25 °C end of the range. Recalculating them and adding a monthly GPS time sync fixed it, but 200 units had already shipped and needed a service visit.',
     'واحدهای میدانی رانش ساعت تا ۹۰ ثانیه در ماه در دمای پایین نشان دادند، به‌اندازهٔ کافی برای بی‌ترتیب‌شدن رکوردها نسبت به اسکن انبار. کریستال در محدودهٔ مشخصات بود؛ خازن‌های بار برای انتهای منفی ۲۵ درجه تطبیق نشده بودند. بازمحاسبه‌شان و افزودن همگام‌سازی ماهانهٔ زمان GPS حلش کرد، اما ۲۰۰ واحد قبلاً ارسال شده بود و نیاز به مراجعهٔ خدماتی داشت.'),
   learned=(
     'Crystal load capacitance is the single most commonly wrong value on a schematic and the errors only appear at temperature extremes, long after sign-off. I now test every timekeeping design across the full rated range before release, which would have caught this in an afternoon. On the compliance side: signing at capture rather than at upload is what makes a record defensible, and it costs almost nothing to do.',
     'ظرفیت بار کریستال شایع‌ترین مقدار اشتباه روی یک شماتیک است و خطاهایش فقط در دماهای حدی ظاهر می‌شوند، مدت‌ها پس از تأیید نهایی. حالا هر طراحی زمان‌نگهدار را پیش از انتشار در تمام محدودهٔ نامی تست می‌کنم، که این را در یک بعدازظهر می‌گرفت. در سمت انطباق: امضا در لحظهٔ ثبت به‌جای هنگام بارگذاری چیزی است که رکورد را قابل دفاع می‌کند و هزینه‌اش تقریباً هیچ است.')),

 'hmipanel': dict(
   role=('Embedded systems engineer', 'مهندس سیستم‌های نهفته'),
   arch="""operator                 panel                    plant
────────                 ─────                    ─────
        ┌──────────────────────────────┐
speech ►│ Whisper-tiny INT8            │
        │ on-device, no cloud          │
        └──────────────┬───────────────┘
                       │ intent
        ┌──────────────▼───────────────┐  OPC UA  ┌────────┐
camera ►│ Qwen2.5-VL 2B                │ ────────►│ PLC    │
        │ reads legacy analogue gauges │  read    │ S7-1500│
        │ 8 fps on NPU                 │  only    └────────┘
        └──────────────┬───────────────┘
                       │
        ┌──────────────▼───────────────┐
        │ 15" panel, IP65              │  writes require
        │ confirm-before-write dialog  │  physical key switch
        └──────────────────────────────┘""",
   challenge=(
     'An operator supervising 14 machines had to walk the line to read analogue gauges on older equipment that had no digital output, and the walk took 20 minutes per round. Retrofitting transmitters to every gauge was quoted at €90,000 and required shutting down each machine. The plant also refused any solution that sent images of the factory floor to a cloud service.',
     'اپراتوری که ۱۴ ماشین را نظارت می‌کرد باید خط را می‌پیمود تا گیج‌های آنالوگ تجهیزات قدیمی‌تر را که خروجی دیجیتال نداشتند بخواند، و هر دور ۲۰ دقیقه طول می‌کشید. نصب ترانسمیتر روی هر گیج ۹۰ هزار یورو قیمت خورد و توقف هر ماشین را می‌طلبید. کارخانه همچنین هر راه‌حلی را که تصویر سالن تولید را به سرویس ابری بفرستد رد می‌کرد.'),
   research=(
     'Classical computer vision for gauge reading was implemented first and worked at 94% on clean gauges but collapsed on scratched or reflective glass, which described most of the fleet. A 2B-parameter vision-language model handled those cases because it reasons about the gauge rather than template-matching it. Running it locally on an NPU at INT8 kept inference at 8 fps within a 12 W budget, which satisfied the no-cloud constraint.',
     'ابتدا بینایی ماشین کلاسیک برای خواندن گیج پیاده شد و روی گیج‌های تمیز ۹۴ درصد کار کرد اما روی شیشهٔ خط‌افتاده یا بازتابنده فرومی‌ریخت، که وصف بیشتر ناوگان بود. یک مدل زبانی-بینایی ۲ میلیارد پارامتری آن موارد را مدیریت کرد چون دربارهٔ گیج استدلال می‌کند نه اینکه الگو تطبیق دهد. اجرای محلی روی NPU با INT8 استنتاج را با ۸ فریم در ثانیه در بودجهٔ ۱۲ وات نگه داشت، که محدودیت بدون-ابر را برآورده کرد.'),
   design=(
     'The model is read-only by construction: it has an OPC UA client with read permissions and no write path at all. Any control action requires the operator to turn a physical key switch and confirm on screen, which means a model hallucination can produce a wrong reading but never a wrong command. Confidence below threshold shows the raw camera frame instead of a number, so the operator can judge for themselves.',
     'مدل بنا به ساختار فقط-خواندنی است: یک کلاینت OPC UA با مجوز خواندن دارد و اصلاً مسیر نوشتن ندارد. هر اقدام کنترلی نیازمند چرخاندن یک کلید فیزیکی توسط اپراتور و تأیید روی صفحه است، یعنی توهم مدل می‌تواند قرائت اشتباه بسازد اما هرگز فرمان اشتباه. اطمینان زیر آستانه به‌جای عدد، فریم خام دوربین را نشان می‌دهد تا اپراتور خودش قضاوت کند.'),
   development=(
     'Accuracy dropped sharply on the night shift. The cause was the plant\'s sodium lighting shifting colour temperature, which the model had never seen in training data collected during the day. Adding a fixed ring light to each camera removed the variable entirely — cheaper and more reliable than augmenting the dataset and retraining.',
     'دقت در شیفت شب به‌شدت افت کرد. علت، جابه‌جایی دمای رنگ نور سدیمی کارخانه بود که مدل هرگز در دادهٔ آموزشی جمع‌آوری‌شده در روز ندیده بود. افزودن یک حلقهٔ نور ثابت به هر دوربین متغیر را کاملاً حذف کرد — ارزان‌تر و قابل‌اتکاتر از افزودن داده و بازآموزی.'),
   learned=(
     'When a vision model fails, fix the scene before you fix the model. A €40 ring light solved what would have been weeks of data collection and retraining. The other principle I now apply everywhere: a model that can only read is a fundamentally different safety proposition from one that can act, and designing that boundary in from the start is what got this past the plant safety review.',
     'وقتی مدل بینایی شکست می‌خورد، پیش از اصلاح مدل صحنه را اصلاح کنید. یک حلقهٔ نور ۴۰ یورویی چیزی را حل کرد که هفته‌ها جمع‌آوری داده و بازآموزی می‌شد. اصل دیگری که حالا همه‌جا اعمال می‌کنم: مدلی که فقط می‌تواند بخواند از نظر ایمنی اساساً با مدلی که می‌تواند عمل کند فرق دارد، و طراحی این مرز از ابتدا چیزی بود که این پروژه را از بازبینی ایمنی کارخانه عبور داد.')),

 'kiln': dict(
   role=('Firmware and control engineer', 'مهندس فرم‌ویر و کنترل'),
   arch="""sensor bus                controller                actuator
──────────                ──────────                ────────
8x type-K  --+
thermocouple |   SPI    +--------------+  PWM   +--------------+
  MAX31856 --+--------->|  RISC-V core | -----> | SSR bank x8  |
             |          |  RVA23       |        | 3-phase 400V |
door switch -+          |              |        +--------------+
                        |  PID x8      |
                        |  10 Hz loop  |              +---------+
                        +------+-------+              | e-stop  |
                               | Modbus RTU           | hard-   |
                               v                      | wired   |
                        +--------------+              +----+----+
                        | HMI + logger |<------------------+
                        +--------------+   independent of firmware""",
   challenge=(
     'A ceramics plant needed a +/-0.5 C hold across an eight-zone kiln, but the existing controller drifted up to 4 C between zones during ramp. Every degree of overshoot cost glaze quality, and a failed firing wasted 14 hours of furnace time. The replacement also had to pass a functional-safety review, which ruled out the single-core design already in place.',
     'یک کارخانهٔ سرامیک به نگه‌داشتن دمای ±۰٫۵ درجه در کورهٔ هشت‌ناحیه‌ای نیاز داشت، اما کنترلر موجود هنگام شیب حرارتی تا ۴ درجه بین نواحی رانش داشت. هر درجه اضافه به کیفیت لعاب آسیب می‌زد و یک پخت خراب، ۱۴ ساعت وقت کوره را هدر می‌داد. جایگزین باید از بازبینی ایمنی عملکردی هم عبور می‌کرد، که طراحی تک‌هسته‌ای موجود را رد می‌کرد.'),
   research=(
     'Three MCU families were benchmarked against the same PID workload: an STM32H7, an NXP i.MX RT, and an RVA23-profile RISC-V core. The ARM parts were faster in raw MIPS but carried per-unit royalties that mattered at this volume. RISC-V won on two counts: no licence cost, and the RVA23 profile is stable enough that GCC 14 and Zephyr both support it without vendor patches. The smaller-ecosystem risk was accepted after confirming the toolchain produced bit-identical builds.',
     'سه خانوادهٔ میکروکنترلر با همان بار کاری PID سنجیده شدند: STM32H7، NXP i.MX RT و یک هستهٔ RISC-V با پروفایل RVA23. قطعات ARM در MIPS خام سریع‌تر بودند اما حق‌امتیاز هر واحد در این تیراژ اهمیت داشت. RISC-V از دو جهت برنده شد: بدون هزینهٔ مجوز، و پروفایل RVA23 آن‌قدر پایدار هست که GCC 14 و Zephyr بدون وصلهٔ اختصاصی سازنده پشتیبانی‌اش کنند. ریسک اکوسیستم کوچک‌تر، پس از تأیید اینکه زنجیرهٔ ابزار بیلد بیت-به-بیت یکسان تولید می‌کند، پذیرفته شد.'),
   design=(
     'Each zone runs its own PID instance at 10 Hz with feed-forward from the ramp schedule, rather than one controller multiplexed across zones. That costs more RAM but removes the coupling that caused the original drift. The safety chain is deliberately not in software: the over-temperature cutout is a hardwired thermostat in series with the contactor coil, so firmware cannot override it. Certification reviewers accept a physical interlock far more readily than a software one.',
     'هر ناحیه نمونهٔ PID مستقل خودش را با نرخ ۱۰ هرتز و پیش‌خور از برنامهٔ شیب اجرا می‌کند، به‌جای یک کنترلر که بین نواحی چندگانه شود. این کار حافظهٔ بیشتری می‌خواهد اما جفت‌شدگی‌ای را که عامل رانش اولیه بود حذف می‌کند. زنجیرهٔ ایمنی عمداً در نرم‌افزار نیست: قطع‌کن دمای بیش‌ازحد یک ترموستات سیم‌کشی‌شده در سری با بوبین کنتاکتور است، پس فرم‌ویر نمی‌تواند دورش بزند. ممیزان گواهی، اینترلاک فیزیکی را بسیار راحت‌تر از نرم‌افزاری می‌پذیرند.'),
   development=(
     'The first build oscillated badly on zones 6-8. The cause was not the control law but the thermocouple amplifier: all eight MAX31856 chips shared one SPI bus, and the conversion time meant zone 8 was reading data 180 ms older than zone 1. Staggering conversions and timestamping each reading at acquisition fixed it. A control loop is only as good as the age of its oldest input.',
     'بیلد اول روی نواحی ۶ تا ۸ نوسان شدید داشت. علت قانون کنترل نبود، بلکه تقویت‌کنندهٔ ترموکوپل بود: هر هشت تراشهٔ MAX31856 روی یک باس SPI مشترک بودند و زمان تبدیل باعث می‌شد ناحیهٔ ۸ داده‌ای ۱۸۰ میلی‌ثانیه قدیمی‌تر از ناحیهٔ ۱ بخواند. پلکانی‌کردن تبدیل‌ها و مهر زمانی زدن به هر قرائت در لحظهٔ اکتساب حلش کرد. یک حلقهٔ کنترل فقط به‌اندازهٔ سنِ قدیمی‌ترین ورودی‌اش خوب است.'),
   learned=(
     'The oscillation cost three weeks because we assumed a control problem and spent two of them tuning gains. Instrumenting the data path — logging the age of every sample, not just its value — would have found it in a day. Every control project I take on now logs acquisition timestamps from the first prototype, even when nobody asks for it.',
     'آن نوسان سه هفته وقت گرفت چون فرض کردیم مسئلهٔ کنترل است و دو هفته‌اش را صرف تنظیم بهره کردیم. ابزارگذاری مسیر داده — ثبت سنِ هر نمونه، نه فقط مقدارش — در یک روز پیدایش می‌کرد. هر پروژهٔ کنترلی که حالا می‌گیرم از همان نمونهٔ اول مهر زمانی اکتساب را لاگ می‌کند، حتی وقتی کسی نخواسته باشد.')),

 'vibe': dict(
   role=('Hardware and embedded ML engineer', 'مهندس سخت‌افزار و یادگیری ماشین نهفته'),
   arch="""harvester                  node                     uplink
---------                  ----                     ------
machine        +--------+        +-------------+
vibration ---> | piezo  | 180 uW | MSP430FR    |
20-200 Hz      | + LTC  | -----> | FRAM, 1 KB  |
               | 3588   |        | TinyML      |
               +--------+        | 8 kB model  |
                    |            +------+------+
               +----v----+              | classify only
               | 47 mF   |              | (no raw data)
               | supercap|              v
               +---------+        +--------------+  LoRa
                                  | tx window    | ------>
                                  | 1x / 6 h     |  gateway
                                  +--------------+  14 B payload""",
   challenge=(
     'A pump hall with 340 motors needed condition monitoring, but half the machines were in places a maintenance crew could not safely reach on a battery-change schedule. Any design requiring batteries would have created a recurring access problem worse than the failures it was meant to prevent. Available energy from a piezo harvester on a running motor measured 180 uW — roughly one thousandth of what a conventional wireless sensor draws.',
     'سالن پمپ با ۳۴۰ موتور به پایش وضعیت نیاز داشت، اما نیمی از ماشین‌ها جایی بودند که تیم نگهداری نمی‌توانست با برنامهٔ تعویض باتری ایمن به آن‌ها برسد. هر طراحی نیازمند باتری، مسئلهٔ دسترسی تکرارشونده‌ای می‌ساخت بدتر از خرابی‌هایی که قرار بود جلویشان را بگیرد. انرژی در دسترس از برداشت‌کنندهٔ پیزو روی موتور در حال کار ۱۸۰ میکرووات اندازه‌گیری شد — تقریباً یک‌هزارم آنچه یک سنسور بی‌سیم متعارف مصرف می‌کند.'),
   research=(
     'Two approaches were possible: send raw vibration data and classify in the cloud, or classify on the node and send only the verdict. The radio dominates the energy budget, so the arithmetic settled it — transmitting a 2 kB FFT hourly needs about forty times the energy of transmitting a 14-byte classification. Local inference on an 8 kB quantised model costs microjoules by comparison. Cloud classification was rejected purely on the power budget, not on accuracy.',
     'دو رویکرد ممکن بود: ارسال دادهٔ خام ارتعاش و طبقه‌بندی در ابر، یا طبقه‌بندی روی نود و ارسال فقط حکم نهایی. رادیو بر بودجهٔ انرژی غالب است، پس حساب‌وکتاب تکلیف را روشن کرد — ارسال یک FFT دو کیلوبایتی هر ساعت حدود چهل برابر انرژیِ ارسال یک طبقه‌بندی ۱۴ بایتی می‌خواهد. استنتاج محلی روی مدل کوانتیزهٔ ۸ کیلوبایتی در مقایسه، میکروژول هزینه دارد. طبقه‌بندی ابری صرفاً به‌خاطر بودجهٔ توان رد شد، نه به‌خاطر دقت.'),
   design=(
     'The node sleeps 99.7% of its life, waking on a comparator interrupt when vibration exceeds a threshold. Feature extraction runs in FRAM rather than RAM so state survives a brownout mid-computation — a real risk when the machine stops and the harvester stops with it. The design accepts that a node can miss an event while its supercap recharges; for slowly developing bearing faults that trade-off is safe, and it was documented explicitly so nobody later assumes real-time coverage.',
     'نود ۹۹٫۷٪ عمرش را می‌خوابد و با وقفهٔ مقایسه‌گر وقتی ارتعاش از آستانه بگذرد بیدار می‌شود. استخراج ویژگی در FRAM اجرا می‌شود نه RAM، تا وضعیت از افت ولتاژ وسط محاسبه جان سالم به در ببرد — ریسکی واقعی وقتی ماشین می‌ایستد و برداشت‌کننده هم با آن می‌ایستد. طراحی می‌پذیرد که نود ممکن است رویدادی را هنگام شارژ مجدد خازن از دست بدهد؛ برای عیب‌های یاتاقان که کند پیشرفت می‌کنند این مصالحه امن است و صریحاً مستند شد تا کسی بعداً پوشش بلادرنگ فرض نکند.'),
   development=(
     'Early units died silently after two to three weeks. Supercap leakage was higher than the datasheet typical at the 55 C ambient of the pump hall, and at that temperature the harvest could not keep up. A low-leakage part plus a hysteresis band — the node refuses to wake below 2.9 V rather than browning out repeatedly — took the fleet to continuous operation. The failure was invisible because a dead node and a healthy silent node look identical, so a heartbeat was added.',
     'واحدهای اولیه بعد از دو تا سه هفته بی‌صدا می‌مردند. نشتی خازن در دمای محیط ۵۵ درجهٔ سالن پمپ بالاتر از مقدار نوعی دیتاشیت بود و در آن دما برداشت نمی‌توانست جبران کند. یک قطعهٔ کم‌نشت به‌همراه باند هیسترزیس — نود زیر ۲٫۹ ولت از بیدارشدن امتناع می‌کند به‌جای افت ولتاژ مکرر — ناوگان را به کار پیوسته رساند. خرابی نامرئی بود چون نود مرده و نود سالمِ ساکت یکسان به‌نظر می‌رسند، پس ضربان زنده‌بودن اضافه شد.'),
   learned=(
     'Designing for the datasheet typical instead of the maximum at the actual operating temperature cost a full redeployment of 60 units. The first thing I check on any energy-harvesting design now is the leakage budget at worst-case ambient, not at 25 C. The second lesson was cheaper but just as important: a sensor that reports nothing must still report that it is alive.',
     'طراحی بر اساس مقدار نوعی دیتاشیت به‌جای مقدار بیشینه در دمای واقعی کار، هزینهٔ استقرار مجدد کامل ۶۰ واحد را داشت. حالا اولین چیزی که در هر طراحی برداشت انرژی بررسی می‌کنم بودجهٔ نشتی در بدترین دمای محیط است، نه در ۲۵ درجه. درس دوم ارزان‌تر بود اما به همان اندازه مهم: سنسوری که هیچ گزارشی نمی‌دهد، باز هم باید گزارش دهد که زنده است.')),
}
