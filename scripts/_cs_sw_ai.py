# -*- coding: utf-8 -*-
"""Case-study notes: Software & Platforms (10) and Intelligence (10)."""

NOTES = {
 # ══════════════════════════════════════════ SOFTWARE & PLATFORMS
 'fleetops': dict(
   role=('Platform architect', 'معمار پلتفرم'),
   arch="""edge (1,200 machines)      ingest              control plane
─────────────────────      ──────              ─────────────
agent ──┐
(Rust)  │  MQTT 8883  ┌─────────────┐
        ├────────────►│ NATS        │  fan-out
        │  14 kB/min  │ JetStream   │
        │             └──────┬──────┘
        │                    ├──────► TimescaleDB (raw)
        │                    ├──────► anomaly service
        │                    └──────► live WS gateway
        │                                    │
        │        command channel             ▼
        └◄───────────────────────────  ┌───────────┐
           signed, two-person approval  │ Next.js   │
           for anything that moves      │ operator  │
                                        │ console   │
                                        └───────────┘""",
   challenge=('An OEM supporting 1,200 deployed machines across 40 countries had no way to see fleet state without phoning the customer. Warranty claims were argued from memory, and a firmware regression took an average of nine days to be noticed. The platform had to work over customer networks that often blocked everything except outbound 443 and 8883.',
              'یک سازندهٔ تجهیزات با ۱٬۲۰۰ ماشین مستقر در ۴۰ کشور هیچ راهی برای دیدن وضعیت ناوگان بدون تماس تلفنی با مشتری نداشت. ادعاهای گارانتی از روی حافظه بحث می‌شد و یک پس‌رفت فرم‌ویر به‌طور میانگین نه روز طول می‌کشید تا دیده شود. پلتفرم باید روی شبکه‌های مشتری کار می‌کرد که اغلب همه‌چیز جز ۴۴۳ و ۸۸۸۳ خروجی را می‌بستند.'),
   research=('Kafka was the default assumption and was benchmarked against NATS JetStream. At this volume — 1,200 publishers, 14 kB/min each — Kafka\'s throughput advantage was irrelevant while its operational weight was not: three Kafka brokers plus ZooKeeper against a two-node NATS cluster the on-call team could actually reason about. NATS was chosen on operability, and the decision was documented with the threshold at which it should be revisited.',
             'Kafka فرض پیش‌فرض بود و در برابر NATS JetStream بنچمارک شد. در این حجم — ۱٬۲۰۰ منتشرکننده، هرکدام ۱۴ کیلوبایت در دقیقه — برتری توان عملیاتی Kafka بی‌ربط بود اما وزن عملیاتی‌اش نه: سه بروکر Kafka به‌همراه ZooKeeper در برابر خوشهٔ دونودی NATS که تیم کشیک واقعاً می‌توانست دربارهٔ آن استدلال کند. NATS بر اساس قابلیت بهره‌برداری انتخاب شد و تصمیم به‌همراه آستانه‌ای که باید بازبینی شود مستند شد.'),
   design=('Telemetry and control are separate paths with separate authorisation. Reading fleet state needs an ordinary session; commanding a machine to move requires a signed request and two-person approval, because the blast radius of a mistaken bulk command across 1,200 machines is a recall. Edge agents are written in Rust and statically linked so a customer\'s glibc version can never break a deployment.',
           'تله‌متری و کنترل مسیرهای جدا با مجوزدهی جدا هستند. خواندن وضعیت ناوگان یک نشست معمولی می‌خواهد؛ فرمان حرکت به یک ماشین نیازمند درخواست امضاشده و تأیید دونفره است، چون شعاع انفجار یک فرمان انبوه اشتباه روی ۱٬۲۰۰ ماشین یعنی فراخوان محصول. عامل‌های لبه با Rust نوشته و ایستا لینک شده‌اند تا نسخهٔ glibc مشتری هرگز نتواند استقرار را بشکند.'),
   development=('The console froze whenever a customer opened the all-fleet view: 1,200 rows each with a live sparkline meant 1,200 WebSocket subscriptions and a React reconciliation storm. Server-side aggregation into a single 1 Hz delta frame, plus virtualised rows, took render time from 4.2 s to 90 ms. The mistake was treating a fleet view like a scaled-up single-machine view.',
                'کنسول هرگاه مشتری نمای کل ناوگان را باز می‌کرد یخ می‌زد: ۱٬۲۰۰ ردیف که هرکدام نمودار زندهٔ کوچک داشتند یعنی ۱٬۲۰۰ اشتراک وب‌سوکت و طوفان تطبیق React. تجمیع سمت سرور در یک فریم دلتای ۱ هرتزی به‌همراه ردیف‌های مجازی‌سازی‌شده زمان رندر را از ۴٫۲ ثانیه به ۹۰ میلی‌ثانیه رساند. اشتباه این بود که نمای ناوگان را مثل نمای یک ماشین در مقیاس بزرگ‌تر می‌دیدیم.'),
   learned=('Choosing the less fashionable message broker because the on-call team could operate it was the highest-value decision on this project, and the one I had to defend most. The console incident taught me to design the aggregate view first: if the fleet view is an afterthought built from single-machine components, it will not scale past a few hundred rows.',
            'انتخاب بروکر پیام کم‌مدتر چون تیم کشیک می‌توانست بهره‌برداری‌اش کند، پرارزش‌ترین تصمیم این پروژه بود و همانی که بیشتر از همه باید از آن دفاع می‌کردم. حادثهٔ کنسول یادم داد نمای تجمیعی را اول طراحی کنم: اگر نمای ناوگان فکر بعدی و ساخته‌شده از اجزای تک‌ماشینی باشد، از چند صد ردیف فراتر مقیاس نمی‌گیرد.')),

 'calibrator': dict(
   role=('Desktop application engineer', 'مهندس نرم‌افزار دسکتاپ'),
   arch="""bench hardware           Tauri app                artefact
──────────────           ─────────                ────────
DUT ──┐
      │ USB CDC   ┌────────────────────┐
      ├──────────►│ Rust core          │
DMM ──┤ SCPI/USB  │ ├ serial I/O       │
      │           │ ├ curve fit        │
PSU ──┘ SCPI/LAN  │ └ report builder   │
                  │        ▲           │
                  │        │ IPC       │
                  │ ┌──────┴────────┐  │   ┌──────────────┐
                  │ │ React UI      │  │──►│ signed PDF   │
                  │ │ ~4 MB bundle  │  │   │ + CSV + JSON │
                  │ └───────────────┘  │   └──────┬───────┘
                  └────────────────────┘          │
                                                  ▼
                                          production DB
                                          (audit trail)""",
   challenge=('Calibrating each board took 40 minutes of an operator stepping through a spreadsheet, typing meter readings by hand. Transcription errors were the largest single cause of field returns, and there was no audit trail linking a serial number to the instruments used. An Electron prototype had been rejected by IT because the 180 MB installer and Chromium runtime failed their software policy.',
              'کالیبراسیون هر برد ۴۰ دقیقه وقت اپراتور می‌گرفت که در یک صفحه‌گسترده جلو می‌رفت و قرائت‌های مولتی‌متر را دستی تایپ می‌کرد. خطای رونویسی بزرگ‌ترین علت واحد مرجوعی‌های میدانی بود و هیچ ردِ ممیزی‌ای شمارهٔ سریال را به ابزارهای استفاده‌شده وصل نمی‌کرد. یک نمونهٔ اولیهٔ Electron را واحد فناوری اطلاعات رد کرده بود چون نصب‌کنندهٔ ۱۸۰ مگابایتی و رانتایم Chromium سیاست نرم‌افزاری‌شان را رد می‌کرد.'),
   research=('Three options: a Python + Qt app, keeping Electron and arguing with IT, or Tauri. Tauri won on two hard constraints — a 4 MB signed installer that passed IT policy, and direct native serial access without a Node bridge. The cost is that the team had to learn enough Rust to maintain the core, which was budgeted explicitly rather than discovered later.',
             'سه گزینه: برنامهٔ Python + Qt، ماندن روی Electron و بحث با فناوری اطلاعات، یا Tauri. Tauri روی دو محدودیت سخت برنده شد — نصب‌کنندهٔ امضاشدهٔ ۴ مگابایتی که از سیاست IT عبور کرد، و دسترسی مستقیم بومی به سریال بدون پل Node. هزینه‌اش این بود که تیم باید آن‌قدر Rust یاد می‌گرفت که هسته را نگه دارد، که صریحاً بودجه‌بندی شد نه اینکه بعداً کشف شود.'),
   design=('All instrument I/O, curve fitting and report generation live in the Rust core; the React layer only renders state and collects intent. That split means the calibration logic is unit-testable without a UI and can be driven headless from CI against a simulated bench. Every report embeds the instrument serial numbers and their last calibration dates, because a calibration certificate from an out-of-cal meter is worthless.',
           'تمام ورودی/خروجی ابزار، برازش منحنی و تولید گزارش در هستهٔ Rust هستند؛ لایهٔ React فقط وضعیت را رندر و نیت را جمع می‌کند. این تفکیک یعنی منطق کالیبراسیون بدون رابط کاربری قابل تست واحد است و می‌تواند از CI به‌صورت بدون‌نمایشگر روی میز شبیه‌سازی‌شده اجرا شود. هر گزارش شمارهٔ سریال ابزارها و تاریخ آخرین کالیبراسیونشان را جاسازی می‌کند، چون گواهی کالیبراسیون از مولتی‌متری که خودش کالیبره نیست بی‌ارزش است.'),
   development=('USB serial enumeration behaved differently on all three target platforms, and Windows in particular would reassign COM ports between reboots, silently pairing the app with the wrong instrument. Identifying instruments by SCPI *IDN? response rather than port number fixed it. This is obvious in hindsight and cost a week of intermittent, unreproducible failures.',
                'شمارش سریال USB روی هر سه پلتفرم هدف متفاوت رفتار می‌کرد و به‌ویژه ویندوز پورت‌های COM را بین ری‌استارت‌ها جابه‌جا می‌کرد و بی‌صدا برنامه را با ابزار اشتباه جفت می‌کرد. شناسایی ابزارها با پاسخ ‎*IDN?‎ در SCPI به‌جای شمارهٔ پورت حلش کرد. در نگاه پسینی بدیهی است و یک هفته خرابی متناوب و تکرارناپذیر هزینه داشت.'),
   learned=('Never identify hardware by the handle the operating system gave it. Ask the device who it is. The wider lesson was that IT policy is a real engineering constraint: the Electron prototype was technically fine and still could not ship, so I now check deployment constraints before choosing a framework rather than after building with it.',
            'هرگز سخت‌افزار را با دستگیره‌ای که سیستم‌عامل داده شناسایی نکنید. از خود دستگاه بپرسید کیست. درس گسترده‌تر این بود که سیاست فناوری اطلاعات یک محدودیت مهندسی واقعی است: نمونهٔ Electron از نظر فنی خوب بود و باز هم نمی‌توانست منتشر شود، پس حالا محدودیت‌های استقرار را پیش از انتخاب فریم‌ورک بررسی می‌کنم نه پس از ساختن با آن.')),

 'fieldapp': dict(
   role=('Mobile engineer', 'مهندس موبایل'),
   arch="""technician phone           local first            sync
────────────────           ───────────            ────
┌────────────────┐
│ Flutter UI     │
│ Riverpod       │
└───────┬────────┘
        │
┌───────▼────────┐   BLE GATT   ┌──────────────┐
│ SQLite (Drift) │ ◄───────────►│ device under │
│ source of      │              │ service      │
│ truth offline  │              │ (Matter/     │
└───────┬────────┘              │  Thread)     │
        │                       └──────────────┘
        │ CRDT merge on reconnect
        ▼
┌────────────────┐  HTTPS   ┌──────────────┐
│ sync engine    │ ────────►│ service API  │
│ conflict = LWW │          └──────────────┘
│ per field      │""",
   challenge=('Field technicians worked in plant rooms and basements with no signal, but the existing app assumed connectivity and lost work whenever it dropped. Technicians had started keeping paper notes as a backup, which defeated the point. Newer equipment was shipping with Matter and Thread commissioning, which the app could not do at all.',
              'تکنسین‌های میدانی در موتورخانه‌ها و زیرزمین‌های بدون آنتن کار می‌کردند، اما برنامهٔ موجود اتصال را فرض می‌کرد و هرگاه قطع می‌شد کار را از دست می‌داد. تکنسین‌ها شروع کرده بودند به نگه‌داشتن یادداشت کاغذی به‌عنوان پشتیبان، که کل هدف را از بین می‌برد. تجهیزات جدیدتر با راه‌اندازی Matter و Thread عرضه می‌شدند که برنامه اصلاً نمی‌توانست انجامش دهد.'),
   research=('React Native and Flutter were both prototyped against the actual requirement, which was not UI but reliable BLE and Thread commissioning on both platforms. Flutter\'s platform channel story for BLE was more predictable in our tests, and the Matter SDK bindings were less brittle. The decision was made on the hardware integration path, since that was the part that would be expensive to get wrong.',
             'هم React Native و هم Flutter در برابر نیاز واقعی نمونه‌سازی شدند، که نه رابط کاربری بلکه راه‌اندازی قابل‌اتکای BLE و Thread روی هر دو پلتفرم بود. داستان کانال پلتفرم Flutter برای BLE در تست‌های ما قابل پیش‌بینی‌تر بود و بایندینگ‌های SDK متر شکننده‌تر نبودند. تصمیم بر اساس مسیر یکپارچه‌سازی سخت‌افزار گرفته شد، چون همان بخشی بود که اشتباه‌کردنش گران تمام می‌شد.'),
   design=('The local SQLite database is the source of truth, not a cache. The UI never waits on the network, and sync is a background reconciliation that can fail without the technician noticing. Conflicts resolve last-write-wins per field rather than per record, so two technicians editing different fields of the same job do not clobber each other. Photos queue separately because they dominate upload time.',
           'پایگاه دادهٔ محلی SQLite منبع حقیقت است، نه کش. رابط کاربری هرگز منتظر شبکه نمی‌ماند و همگام‌سازی یک تطبیق پس‌زمینه است که می‌تواند بدون اطلاع تکنسین شکست بخورد. تعارض‌ها به‌صورت آخرین-نوشته-برنده در سطح فیلد حل می‌شوند نه در سطح رکورد، پس دو تکنسین که فیلدهای مختلف یک کار را ویرایش می‌کنند کار هم را خراب نمی‌کنند. عکس‌ها جدا صف می‌شوند چون بر زمان بارگذاری غالب‌اند.'),
   development=('BLE reconnection after the phone slept was unreliable on Android across vendors — Samsung, Xiaomi and Pixel each behaved differently with background scanning. Rather than fight each OEM\'s battery optimiser, the app now requires an explicit foreground service during a commissioning session and tells the user why. Less elegant, but it works on every handset in the fleet.',
                'اتصال مجدد BLE پس از خواب گوشی روی اندروید بین سازندگان قابل‌اتکا نبود — سامسونگ، شیائومی و پیکسل هرکدام با اسکن پس‌زمینه متفاوت رفتار می‌کردند. به‌جای جنگیدن با بهینه‌ساز باتری هر سازنده، برنامه حالا در جلسهٔ راه‌اندازی یک سرویس پیش‌زمینهٔ صریح می‌خواهد و به کاربر می‌گوید چرا. کم‌ظرافت‌تر، اما روی هر گوشی ناوگان کار می‌کند.'),
   learned=('Offline-first is an architecture, not a feature you add later — retrofitting it into the old app would have cost more than the rewrite. On Android BLE specifically: stop trying to be clever about background execution and just be explicit with the user. The honest foreground notification annoyed nobody and eliminated an entire class of support tickets.',
            'آفلاین-اول یک معماری است نه قابلیتی که بعداً اضافه کنید — جاسازی‌اش در برنامهٔ قدیمی از بازنویسی گران‌تر می‌شد. مشخصاً دربارهٔ BLE اندروید: تلاش برای زیرکی در اجرای پس‌زمینه را رها کنید و با کاربر صریح باشید. آن اعلان پیش‌زمینهٔ صادقانه کسی را آزار نداد و یک دستهٔ کامل از تیکت‌های پشتیبانی را حذف کرد.')),

 'twin': dict(
   role=('Simulation engineer', 'مهندس شبیه‌سازی'),
   arch="""physical cell            twin runtime             consumers
─────────────            ────────────             ─────────
robot ─┐
       │ OPC UA   ┌──────────────────┐
PLC ───┼─────────►│ state sync 50 Hz │
       │          │ (read-only)      │
vision ┘          └────────┬─────────┘
                           │
                  ┌────────▼─────────┐
                  │ Unity headless   │──► operator HMI
                  │ physics + kine-  │
                  │ matics           │──► training sim
                  └────────┬─────────┘
                           │
                  ┌────────▼─────────┐
                  │ VLA policy eval  │  sandboxed:
                  │ (offline only)   │  never writes
                  └──────────────────┘  to the cell""",
   challenge=('Commissioning a new robot cell took three weeks on the physical line, and every hour of that was production downtime worth about €4,000. Programmers could not test a trajectory change without stopping the cell. The customer also wanted to evaluate vision-language-action policies for part handling, which would have been unthinkable to try on live hardware.',
              'راه‌اندازی یک سلول رباتیک جدید سه هفته روی خط فیزیکی طول می‌کشید و هر ساعتش توقف تولید به ارزش حدود ۴٬۰۰۰ یورو بود. برنامه‌نویسان نمی‌توانستند تغییر مسیر را بدون توقف سلول تست کنند. مشتری همچنین می‌خواست سیاست‌های زبانی-بینایی-کنشی را برای جابه‌جایی قطعه ارزیابی کند، که آزمودنش روی سخت‌افزار زنده غیرقابل تصور بود.'),
   research=('A dedicated robotics simulator like Gazebo or Isaac Sim would have given better physics, but the customer\'s engineers already knew Unity and needed to build custom operator views on top. Unity with a constrained physics profile was accurate enough for reach, collision and cycle-time questions — which were the actual questions — and it removed a training cost. The trade-off was documented: this twin does not model compliance or contact dynamics well.',
             'یک شبیه‌ساز رباتیک اختصاصی مثل Gazebo یا Isaac Sim فیزیک بهتری می‌داد، اما مهندسان مشتری از قبل Unity بلد بودند و باید نماهای اپراتور سفارشی روی آن می‌ساختند. Unity با پروفایل فیزیک محدودشده برای پرسش‌های دسترسی، برخورد و زمان سیکل به‌اندازهٔ کافی دقیق بود — که پرسش‌های واقعی همان‌ها بودند — و یک هزینهٔ آموزش را حذف کرد. مصالحه مستند شد: این دوقلو دینامیک انطباق و تماس را خوب مدل نمی‌کند.'),
   design=('The twin subscribes to real cell state over OPC UA and never publishes back. That one-way boundary is what makes it safe to run policy experiments against: the worst outcome of a bad policy is a wrong simulation, not a damaged robot. Trajectories validated in the twin are exported as a signed programme that a human loads deliberately, keeping a person in the loop at the point of consequence.',
           'دوقلو وضعیت واقعی سلول را روی OPC UA مشترک می‌شود و هرگز چیزی پس نمی‌فرستد. همین مرز یک‌طرفه است که اجرای آزمایش سیاست روی آن را امن می‌کند: بدترین پیامد یک سیاست بد، شبیه‌سازی اشتباه است نه ربات آسیب‌دیده. مسیرهای اعتبارسنجی‌شده در دوقلو به‌صورت یک برنامهٔ امضاشده صادر می‌شوند که انسان عمداً بارگذاری می‌کند و در نقطهٔ پیامد، آدم را در حلقه نگه می‌دارد.'),
   development=('Simulated cycle times were consistently 8–12% optimistic. The models used nominal acceleration limits, while the real controller applied jerk limiting the simulation did not model. Importing the actual motion profile parameters from the robot controller brought agreement to within 2%, which was the point at which planners started trusting the numbers.',
                'زمان‌های سیکل شبیه‌سازی‌شده به‌طور مداوم ۸ تا ۱۲ درصد خوش‌بینانه بودند. مدل‌ها از حدود شتاب اسمی استفاده می‌کردند، در حالی که کنترلر واقعی محدودسازی جرک اعمال می‌کرد که شبیه‌سازی مدلش نکرده بود. وارد کردن پارامترهای واقعی پروفایل حرکت از کنترلر ربات، توافق را به داخل ۲ درصد رساند، و همان نقطه‌ای بود که برنامه‌ریزان شروع به اعتماد به اعداد کردند.'),
   learned=('A digital twin is worthless until someone trusts it, and trust comes from a measured agreement figure, not from visual fidelity. Nobody cared how good the renders looked; they cared that cycle time matched to 2%. I now start every simulation project by picking the one number that must agree and validating that before building anything else.',
            'دوقلوی دیجیتال تا وقتی کسی به آن اعتماد نکند بی‌ارزش است، و اعتماد از یک رقم توافقِ اندازه‌گیری‌شده می‌آید نه از وفاداری بصری. هیچ‌کس اهمیت نمی‌داد رندرها چقدر خوب‌اند؛ اهمیت می‌دادند که زمان سیکل تا ۲ درصد بخواند. حالا هر پروژهٔ شبیه‌سازی را با انتخاب همان یک عددی که باید توافق کند شروع می‌کنم و پیش از ساختن هر چیز دیگری اعتبارسنجی‌اش می‌کنم.')),

 'mescore': dict(
   role=('Backend engineer', 'مهندس بک‌اند'),
   arch="""shop floor              service layer            downstream
──────────              ─────────────            ──────────
scanners ─┐
          │      ┌────────────────────┐
PLCs ─────┼─────►│ ingest (idempotent)│
          │      └─────────┬──────────┘
manual ───┘                │
entry                      ▼
                 ┌────────────────────┐
                 │ genealogy service  │  every batch
                 │ append-only event  │  linked to its
                 │ log, PostgreSQL    │  inputs
                 └─────────┬──────────┘
                           ├──────► ERP (SAP)
                           ├──────► quality module
                           └──────► DPP export
                                    (per-unit passport)""",
   challenge=('A manufacturer could not answer, within a working day, which finished units contained a suspect raw-material lot. A recall therefore meant recalling everything made in a month. Their MES stored current state but overwrote history, so genealogy simply did not exist as data. Incoming DPP rules also required per-unit traceability they had no way to produce.',
              'یک تولیدکننده نمی‌توانست ظرف یک روز کاری پاسخ دهد کدام واحدهای نهایی حاوی یک بچ مادهٔ اولیهٔ مشکوک‌اند. پس فراخوان یعنی جمع‌آوری هرچه در یک ماه ساخته شده. سامانهٔ MES آن‌ها وضعیت جاری را ذخیره می‌کرد اما تاریخچه را بازنویسی می‌کرد، پس شجره‌نامه اصلاً به‌عنوان داده وجود نداشت. قوانین آیندهٔ DPP هم ردیابی در سطح واحد را الزام می‌کردند که هیچ راهی برای تولیدش نداشتند.'),
   research=('Full event sourcing was the textbook answer and was prototyped, then scoped down. Rebuilding the entire MES around an event store would have taken a year the business did not have. Instead only genealogy — the input-to-output linkage — became append-only, while current state stayed as conventional tables. A hybrid is less pure and shipped in four months.',
             'رویدادمحوری کامل پاسخ کتابی بود و نمونه‌سازی شد، سپس محدود شد. بازسازی کل MES حول یک انبار رویداد یک سال طول می‌کشید که کسب‌وکار نداشت. به‌جایش فقط شجره‌نامه — پیوند ورودی به خروجی — فقط-افزودنی شد، در حالی که وضعیت جاری به‌صورت جدول‌های متعارف ماند. ترکیب کمتر خالص است و در چهار ماه منتشر شد.'),
   design=('Ingest is idempotent on a client-supplied event id, because shop-floor scanners retry aggressively on flaky Wi-Fi and duplicate consumption events would corrupt genealogy silently. The append-only table has no UPDATE or DELETE grant at the database role level, not merely in application code — a policy enforced where it cannot be bypassed by a future developer in a hurry.',
           'دریافت بر اساس شناسهٔ رویداد ارائه‌شده از سمت کلاینت خودتوان است، چون اسکنرهای سالن تولید روی وای‌فای ناپایدار تهاجمی تلاش مجدد می‌کنند و رویدادهای مصرف تکراری شجره‌نامه را بی‌صدا خراب می‌کردند. جدول فقط-افزودنی در سطح نقش پایگاه داده مجوز UPDATE یا DELETE ندارد، نه صرفاً در کد برنامه — سیاستی که جایی اعمال شده که توسعه‌دهندهٔ عجول آینده نتواند دورش بزند.'),
   development=('The first genealogy query for a recall scenario took 40 seconds because it walked the event log recursively. A materialised closure table, refreshed incrementally on insert, brought it to 200 ms. The lesson was that append-only storage is cheap to write and expensive to query, so the read model has to be designed at the same time, not afterwards.',
                'اولین پرس‌وجوی شجره‌نامه برای سناریوی فراخوان ۴۰ ثانیه طول کشید چون لاگ رویداد را بازگشتی می‌پیمود. یک جدول بستار مادی‌شده که به‌صورت افزایشی هنگام درج تازه می‌شود آن را به ۲۰۰ میلی‌ثانیه رساند. درس این بود که ذخیره‌سازی فقط-افزودنی نوشتنش ارزان و پرس‌وجویش گران است، پس مدل خواندن باید هم‌زمان طراحی شود نه بعداً.'),
   learned=('Scoping event sourcing to only the part that genuinely needs history was the decision that let this ship. I have seen the full-rewrite version of this project elsewhere and it was still going after 18 months. Also: enforce immutability at the database permission level, because application-level discipline does not survive a deadline.',
            'محدودکردن رویدادمحوری فقط به بخشی که واقعاً تاریخچه لازم دارد، تصمیمی بود که اجازه داد این پروژه منتشر شود. نسخهٔ بازنویسی-کامل همین پروژه را جای دیگری دیده‌ام که پس از ۱۸ ماه هنوز ادامه داشت. همچنین: تغییرناپذیری را در سطح مجوز پایگاه داده اعمال کنید، چون انضباط سطح برنامه از یک ضرب‌الاجل جان سالم به در نمی‌برد.')),

 'cliforge': dict(
   role=('Tooling engineer', 'مهندس ابزارسازی'),
   arch="""developer               forge CLI                 release
─────────               ─────────                 ───────
$ forge release
        │
        ▼
┌───────────────┐
│ reproducible  │  same input →
│ build (Yocto) │  same hash
└───────┬───────┘
        ▼
┌───────────────┐
│ SBOM (SPDX)   │──┐
└───────┬───────┘  │
        ▼          │
┌───────────────┐  │   ┌──────────────┐
│ CVE scan vs   │  ├──►│ signed       │
│ NVD + OSV     │  │   │ artefact     │
└───────┬───────┘  │   │ + provenance │
        ▼          │   └──────┬───────┘
┌───────────────┐  │          ▼
│ cosign sign   │──┘   ┌──────────────┐
└───────────────┘      │ OTA channel  │
                       └──────────────┘""",
   challenge=('Seven firmware teams each had their own release script, and none produced the artefacts the Cyber Resilience Act would require from September 2026: a signed SBOM, provenance, and a documented vulnerability response. Release took a day per product and was performed by whoever knew the script. Two teams could not reproduce a build from six months earlier at all.',
              'هفت تیم فرم‌ویر هرکدام اسکریپت انتشار خودشان را داشتند و هیچ‌کدام خروجی‌هایی را که قانون تاب‌آوری سایبری از سپتامبر ۲۰۲۶ می‌خواهد تولید نمی‌کردند: SBOM امضاشده، منشأ، و پاسخ مستندشده به آسیب‌پذیری. انتشار برای هر محصول یک روز طول می‌کشید و هرکس که اسکریپت را بلد بود انجامش می‌داد. دو تیم اصلاً نمی‌توانستند بیلد شش ماه قبل را بازتولید کنند.'),
   research=('Buying a commercial supply-chain platform was costed and rejected: the products assumed container workloads and none of them understood a Yocto image or an ELF for a Cortex-M. Building on Sigstore and Syft — open, standard formats — meant the output would still be verifiable if the tooling was replaced later, which mattered for a compliance artefact with a ten-year retention requirement.',
             'خرید یک پلتفرم تجاری زنجیرهٔ تأمین قیمت‌گذاری و رد شد: محصولات بار کاری کانتینری را فرض می‌کردند و هیچ‌کدام ایمیج Yocto یا یک ELF برای Cortex-M را نمی‌فهمیدند. ساختن روی Sigstore و Syft — فرمت‌های باز و استاندارد — یعنی خروجی حتی اگر ابزار بعداً عوض شود باز هم قابل راستی‌آزمایی می‌ماند، که برای خروجی انطباقی با الزام نگهداری ده‌ساله اهمیت داشت.'),
   design=('The CLI is one binary with no runtime dependencies, because a release tool that needs its own environment set up correctly will eventually produce a release nobody can reproduce. Builds are bit-for-bit reproducible: same source and same toolchain hash produce the same artefact, which is what makes provenance meaningful. The tool refuses to sign if the CVE scan finds an unmitigated critical, and that refusal cannot be flagged away.',
           'ابزار خط فرمان یک باینری بدون وابستگی رانتایم است، چون ابزار انتشاری که خودش نیاز به محیط درست‌تنظیم‌شده دارد سرانجام انتشاری تولید می‌کند که کسی نمی‌تواند بازتولیدش کند. بیلدها بیت‌به‌بیت بازتولیدپذیرند: همان منبع و همان هش زنجیرهٔ ابزار همان خروجی را تولید می‌کند، و همین است که منشأ را معنادار می‌کند. ابزار اگر اسکن CVE یک مورد بحرانیِ رفع‌نشده پیدا کند از امضا امتناع می‌کند، و این امتناع با هیچ پرچمی دور نمی‌شود.'),
   development=('Reproducibility failed for weeks because of embedded build timestamps and non-deterministic file ordering in the archive step. SOURCE_DATE_EPOCH and a sorted tar fixed most of it; the last offender was a random temporary path leaking into a debug symbol table. Verifying reproducibility in CI — building twice and diffing — is now a gate, since it silently regresses otherwise.',
                'بازتولیدپذیری هفته‌ها شکست می‌خورد به‌خاطر مهرهای زمانی جاسازی‌شده در بیلد و ترتیب غیرقطعی فایل‌ها در مرحلهٔ بایگانی. SOURCE_DATE_EPOCH و tar مرتب‌شده بیشترش را حل کرد؛ آخرین مقصر یک مسیر موقت تصادفی بود که به جدول نمادهای اشکال‌زدایی نشت می‌کرد. راستی‌آزمایی بازتولیدپذیری در CI — دو بار بیلد و تفاوت‌گیری — حالا یک دروازه است، چون در غیر این صورت بی‌صدا پس‌رفت می‌کند.'),
   learned=('Reproducible builds are a continuous property, not a milestone: without a CI gate they break within a fortnight and nobody notices until an audit. The other thing worth saying plainly is that CRA compliance is mostly release engineering. The security content was straightforward; making seven teams produce identical, verifiable artefacts was the actual work.',
            'بیلدهای بازتولیدپذیر یک ویژگی پیوسته‌اند نه یک نقطهٔ عطف: بدون دروازهٔ CI ظرف دو هفته می‌شکنند و کسی تا زمان ممیزی متوجه نمی‌شود. چیز دیگری که ارزش صریح گفتن دارد این است که انطباق CRA عمدتاً مهندسی انتشار است. محتوای امنیتی سرراست بود؛ وادار کردن هفت تیم به تولید خروجی‌های یکسان و قابل راستی‌آزمایی، کار واقعی بود.')),

 'arservice': dict(
   role=('AR and vision engineer', 'مهندس واقعیت افزوده و بینایی'),
   arch="""handset                  on-device                overlay
───────                  ─────────                ───────
camera ──┐
         │   ┌──────────────────────┐
IMU ─────┼──►│ ARCore / ARKit pose  │
         │   └──────────┬───────────┘
depth ───┘              │
                        ▼
              ┌──────────────────────┐
              │ VLM (2B, INT8)       │  identifies part,
              │ runs locally         │  reads nameplate
              └──────────┬───────────┘
                         │
              ┌──────────▼───────────┐   ┌─────────────┐
              │ anchor + step overlay│◄──│ procedure   │
              │ 30 fps               │   │ store (dpp) │
              └──────────┬───────────┘   └─────────────┘
                         ▼
                   technician view
                   (hands-free)""",
   challenge=('A service organisation supported 30 machine variants and technicians frequently fitted the wrong part because visually similar assemblies differed internally. Each wrong-part visit cost about €700 and a second trip. Paper manuals were 400 pages and out of date, and the plants where the work happened often had no usable network.',
              'یک سازمان خدمات از ۳۰ گونهٔ ماشین پشتیبانی می‌کرد و تکنسین‌ها مکرراً قطعهٔ اشتباه نصب می‌کردند چون مجموعه‌های ظاهراً مشابه از درون فرق داشتند. هر مراجعهٔ با قطعهٔ اشتباه حدود ۷۰۰ یورو و یک سفر دوم هزینه داشت. دفترچه‌های کاغذی ۴۰۰ صفحه و منسوخ بودند و کارخانه‌هایی که کار در آن‌ها انجام می‌شد اغلب شبکهٔ قابل استفاده نداشتند.'),
   research=('Marker-based AR was the reliable option but required placing fiducials on 30 variants of installed equipment, which was not going to happen. Markerless tracking plus a VLM that identifies the assembly from its appearance and nameplate removed that deployment barrier. Cloud inference was excluded by the connectivity constraint, so the model had to fit and run on the handset.',
             'واقعیت افزودهٔ نشانه‌محور گزینهٔ قابل‌اتکا بود اما نصب نشانگر روی ۳۰ گونه از تجهیزات نصب‌شده را می‌طلبید، که قرار نبود اتفاق بیفتد. ردیابی بدون نشانه به‌همراه یک مدل زبانی-بینایی که مجموعه را از ظاهر و پلاک شناسایی می‌کند، آن مانع استقرار را حذف کرد. استنتاج ابری با محدودیت اتصال کنار گذاشته شد، پس مدل باید روی گوشی جا می‌شد و اجرا می‌شد.'),
   design=('The VLM runs once per identification, not per frame — pose tracking is handled by ARCore/ARKit at 30 fps while the model only re-runs when the technician points at something new. That keeps thermal load survivable on a phone. Every identification shows its confidence and the nameplate crop it read, so a technician can overrule it; the system advises, it does not authorise.',
           'مدل زبانی-بینایی یک بار در هر شناسایی اجرا می‌شود نه در هر فریم — ردیابی وضعیت را ARCore/ARKit با ۳۰ فریم بر ثانیه انجام می‌دهد و مدل فقط وقتی تکنسین به چیز جدیدی نشانه می‌رود دوباره اجرا می‌شود. این کار بار حرارتی را روی گوشی قابل تحمل نگه می‌دارد. هر شناسایی اطمینانش و برش پلاکی را که خوانده نشان می‌دهد، تا تکنسین بتواند ردش کند؛ سیستم توصیه می‌کند، مجوز نمی‌دهد.'),
   development=('Sustained use pushed handsets into thermal throttling after about eleven minutes, at which point tracking drifted badly. Dropping inference to on-demand and capping the preview resolution extended it past a full service call. The lesson is that on-device AI benchmarks are usually quoted cold, and a real session is not cold.',
                'استفادهٔ ممتد گوشی‌ها را پس از حدود یازده دقیقه به محدودسازی حرارتی می‌رساند و در آن نقطه ردیابی به‌شدت رانش می‌کرد. کاهش استنتاج به حالت درخواستی و محدودکردن وضوح پیش‌نمایش آن را فراتر از یک تماس خدماتی کامل برد. درس این است که بنچمارک‌های هوش مصنوعی روی دستگاه معمولاً در حالت سرد اعلام می‌شوند و یک جلسهٔ واقعی سرد نیست.'),
   learned=('Thermal behaviour, not peak throughput, decides whether on-device inference is viable. I now benchmark every mobile AI feature for thirty minutes continuous rather than a single pass. Second: designing the model as an adviser rather than an authority meant the occasional misidentification was a minor annoyance instead of an incident.',
            'رفتار حرارتی، نه توان اوج، تعیین می‌کند استنتاج روی دستگاه شدنی هست یا نه. حالا هر قابلیت هوش مصنوعی موبایل را سی دقیقهٔ پیوسته بنچمارک می‌کنم نه یک بار اجرا. دوم: طراحی مدل به‌عنوان مشاور نه مرجع، باعث شد شناسایی اشتباه گاه‌به‌گاه یک آزار جزئی باشد نه یک حادثه.')),

 'shopfloor': dict(
   role=('Frontend engineer', 'مهندس فرانت‌اند'),
   arch="""data                     rendering                display
────                     ─────────                ───────
MQTT ──┐
       │   ┌────────────────────┐
REST ──┼──►│ worker: aggregate  │
       │   │ to 1 Hz frame      │
       └──►└─────────┬──────────┘
                     │ SharedArrayBuffer
                     ▼
           ┌────────────────────┐
           │ WebGPU renderer    │  400 live
           │ instanced draw     │  elements,
           │ single pass        │  1 draw call
           └─────────┬──────────┘
                     ▼
           ┌────────────────────┐
           │ 55" panel, 6 m     │  legible at
           │ viewing distance   │  distance:
           └────────────────────┘  min 42 px type""",
   challenge=('Andon boards on the shop floor ran a DOM-based dashboard that dropped to 6 fps with 400 live elements and had to be restarted daily because memory climbed until the browser crashed. Operators six metres away could not read half the values. The panels run 24/7 on cheap mini-PCs with integrated graphics.',
              'تابلوهای اندون سالن تولید یک داشبورد مبتنی بر DOM اجرا می‌کردند که با ۴۰۰ عنصر زنده به ۶ فریم بر ثانیه می‌افتاد و باید روزانه ری‌استارت می‌شد چون حافظه بالا می‌رفت تا مرورگر کرش کند. اپراتورهای شش متر آن‌طرف‌تر نیمی از مقادیر را نمی‌توانستند بخوانند. پنل‌ها ۲۴ ساعته روی مینی‌پی‌سی‌های ارزان با گرافیک مجتمع کار می‌کنند.'),
   research=('Canvas 2D was the obvious upgrade and was measured first: it reached about 30 fps, adequate but with no headroom for the planned expansion to 800 elements. WebGPU with instanced rendering held 60 fps at 800 with the GPU mostly idle. Since these panels are fixed hardware running a known browser, the usual WebGPU support caveat did not apply — a WebGL2 path exists but has never been used in production.',
             'کنواس دوبعدی ارتقای بدیهی بود و اول اندازه‌گیری شد: به حدود ۳۰ فریم رسید، کافی اما بدون حاشیه برای گسترش برنامه‌ریزی‌شده به ۸۰۰ عنصر. WebGPU با رندر نمونه‌ای ۶۰ فریم را در ۸۰۰ عنصر نگه داشت در حالی که GPU عمدتاً بیکار بود. چون این پنل‌ها سخت‌افزار ثابت با مرورگر مشخص‌اند، اخطار معمول پشتیبانی WebGPU مصداق نداشت — مسیر WebGL2 وجود دارد اما هرگز در تولید استفاده نشده.'),
   design=('Typography was specified before the architecture: at six metres the minimum legible size is about 42 px, which fixed how much information could appear on one panel and therefore what needed rendering at all. Data aggregation happens in a worker and hands the renderer one frame per second via SharedArrayBuffer, so the render thread never allocates. Colour encodes state redundantly with shape, because a meaningful proportion of operators are colour-blind.',
           'تایپوگرافی پیش از معماری مشخص شد: در شش متری حداقل اندازهٔ خوانا حدود ۴۲ پیکسل است، که تعیین کرد چه مقدار اطلاعات می‌تواند روی یک پنل بیاید و بنابراین اصلاً چه چیزی نیاز به رندر دارد. تجمیع داده در یک ورکر انجام می‌شود و هر ثانیه یک فریم را از طریق SharedArrayBuffer به رندرکننده می‌دهد، پس نخ رندر هرگز تخصیص حافظه نمی‌کند. رنگ وضعیت را به‌صورت افزونه با شکل کدگذاری می‌کند، چون نسبت قابل توجهی از اپراتورها کوررنگ‌اند.'),
   development=('The original memory leak turned out to be event listeners attached to elements that were replaced on every update — a classic, and it had been in production for two years. The WebGPU rewrite removed it by construction since there are no DOM nodes per element. A weekly automated 72-hour soak test now guards against regressions of the same class.',
                'نشت حافظهٔ اصلی معلوم شد شنوندگان رویدادی هستند که به عناصری متصل شده بودند که در هر به‌روزرسانی جایگزین می‌شدند — یک کلاسیک، و دو سال در تولید بود. بازنویسی WebGPU آن را بنا به ساختار حذف کرد چون هیچ گره DOM به‌ازای هر عنصر وجود ندارد. حالا یک تست خیساندن خودکار ۷۲ ساعتهٔ هفتگی از پس‌رفت همان دسته محافظت می‌کند.'),
   learned=('Deciding the minimum type size before the data model was the most useful thing I did, because it deleted requirements rather than optimising them. Half the performance problem was rendering information nobody could read from where they stood. Also, a 72-hour soak test is cheap and would have caught the original leak before it ever shipped.',
            'تصمیم‌گیری دربارهٔ حداقل اندازهٔ قلم پیش از مدل داده مفیدترین کاری بود که کردم، چون به‌جای بهینه‌سازی الزامات، حذفشان کرد. نیمی از مشکل کارایی، رندر کردن اطلاعاتی بود که کسی از جایی که ایستاده بود نمی‌توانست بخواند. ضمناً تست خیساندن ۷۲ ساعته ارزان است و نشت اولیه را پیش از انتشار می‌گرفت.')),

 'simgame': dict(
   role=('Simulation and graphics engineer', 'مهندس شبیه‌سازی و گرافیک'),
   arch="""browser                  simulation               scoring
───────                  ──────────               ───────
learner ─┐
input    │   ┌────────────────────┐
         ├──►│ fixed-step physics │  60 Hz
         │   │ deterministic      │  lockstep
         │   └─────────┬──────────┘
         │             │ state
         │   ┌─────────▼──────────┐
         │   │ WebGPU render      │
         │   │ + WASM core (Rust) │
         │   └─────────┬──────────┘
         │             │
         │   ┌─────────▼──────────┐   ┌─────────────┐
         └──►│ event recorder     │──►│ assessment  │
             │ replayable seed    │   │ + LMS xAPI  │
             └────────────────────┘   └─────────────┘""",
   challenge=('Training operators on a hazardous packaging line meant taking the real line out of production, and mistakes during training risked equipment damage. Existing e-learning was slide-based and did not transfer: assessment scores were high while on-the-job error rates were unchanged. The training had to run in a browser on plant PCs with no installation rights.',
              'آموزش اپراتورها روی یک خط بسته‌بندی پرخطر یعنی خارج‌کردن خط واقعی از تولید، و اشتباه حین آموزش خطر آسیب به تجهیزات داشت. آموزش الکترونیکی موجود اسلایدمحور بود و انتقال نمی‌داد: نمرات ارزیابی بالا بود در حالی که نرخ خطا در محیط کار تغییری نکرده بود. آموزش باید در مرورگر روی رایانه‌های کارخانه بدون حق نصب اجرا می‌شد.'),
   research=('Unity WebGL builds were tested and rejected: a 40 MB download and 12 s startup on plant hardware, plus poor keyboard accessibility. A hand-built Rust/WASM core with WebGPU rendering came in at 3.8 MB and started in under two seconds. The trade-off is that everything — physics, audio, UI — had to be written rather than assembled, which was justified only because the simulation scope was narrow.',
             'بیلدهای Unity WebGL آزمایش و رد شدند: دانلود ۴۰ مگابایتی و راه‌اندازی ۱۲ ثانیه‌ای روی سخت‌افزار کارخانه، به‌علاوهٔ دسترس‌پذیری ضعیف صفحه‌کلید. یک هستهٔ دست‌ساز Rust/WASM با رندر WebGPU در ۳٫۸ مگابایت درآمد و زیر دو ثانیه بالا آمد. مصالحه این است که همه‌چیز — فیزیک، صدا، رابط کاربری — باید نوشته می‌شد نه سرهم‌بندی، که فقط به این دلیل توجیه شد که دامنهٔ شبیه‌سازی باریک بود.'),
   design=('The physics runs at a fixed 60 Hz step independent of render rate, which makes every session deterministic from a seed. That is what allows an instructor to replay exactly what a learner did and discuss it, and it makes the assessment defensible. Failure states are the content: the simulation is designed around the six mistakes that actually cause incidents on this line, rather than teaching the happy path.',
           'فیزیک با گام ثابت ۶۰ هرتز مستقل از نرخ رندر اجرا می‌شود، که هر جلسه را از روی یک بذر قطعی می‌کند. همین است که به مربی اجازه می‌دهد دقیقاً آنچه فراگیر انجام داده را بازپخش و دربارهٔ آن گفتگو کند، و ارزیابی را قابل دفاع می‌سازد. حالت‌های شکست، خودِ محتوا هستند: شبیه‌سازی حول شش اشتباهی طراحی شده که واقعاً روی این خط حادثه می‌سازند، نه آموزش مسیر بی‌دردسر.'),
   development=('Determinism broke across machines because of floating-point differences in the WASM runtime between browsers. Switching the physics accumulator to fixed-point integers restored bit-exact replay. This was a two-week detour that would have been avoided by testing replay across browsers in week one instead of week six.',
                'قطعیت بین ماشین‌ها می‌شکست به‌خاطر تفاوت‌های ممیز شناور در رانتایم WASM بین مرورگرها. تعویض انباشتگر فیزیک به اعداد ممیز ثابت، بازپخش بیت-دقیق را بازگرداند. این یک انحراف دو هفته‌ای بود که با تست بازپخش بین مرورگرها در هفتهٔ اول به‌جای هفتهٔ ششم اجتناب‌پذیر بود.'),
   learned=('If replay matters, use fixed-point from the start; floating-point determinism across runtimes is a promise nobody actually keeps. The more important lesson was pedagogical: measuring transfer to on-the-job error rate rather than quiz scores changed what we built, and it is the only metric I would accept on a training project now.',
            'اگر بازپخش مهم است، از ابتدا ممیز ثابت به کار ببرید؛ قطعیت ممیز شناور بین رانتایم‌ها وعده‌ای است که کسی واقعاً به آن عمل نمی‌کند. درس مهم‌تر آموزشی بود: سنجش انتقال به نرخ خطا در محیط کار به‌جای نمرات آزمون، آنچه ساختیم را عوض کرد، و تنها متریکی است که حالا در یک پروژهٔ آموزشی می‌پذیرم.')),

 'partsdb': dict(
   role=('Full-stack engineer', 'مهندس فول‌استک'),
   arch="""sources                  portal                   consumers
───────                  ──────                   ─────────
distributor ─┐
APIs         │   ┌────────────────────┐
             ├──►│ normaliser         │
manufacturer │   │ MPN canonicalise   │
PCNs ────────┤   └─────────┬──────────┘
             │             ▼
internal ────┘   ┌────────────────────┐
BOMs             │ PostgreSQL         │──► BOM risk view
                 │ 40k parts          │
                 │ + lifecycle state  │──► alt-part finder
                 └─────────┬──────────┘
                           ▼
                 ┌────────────────────┐
                 │ DPP export         │──► compliance
                 │ per-part passport  │
                 └────────────────────┘""",
   challenge=('An engineering group discovered a component end-of-life notice only when a purchase order failed, by which point the last-time-buy window had closed on two parts. Component data lived in spreadsheets per project, so nobody could answer which products shared a part. Digital Product Passport rules also required per-part provenance they did not track.',
              'یک گروه مهندسی اعلامیهٔ پایان عمر یک قطعه را فقط زمانی کشف کرد که یک سفارش خرید رد شد، و تا آن موقع پنجرهٔ آخرین خرید روی دو قطعه بسته شده بود. دادهٔ قطعات در صفحه‌گسترده‌های هر پروژه بود، پس هیچ‌کس نمی‌توانست بگوید کدام محصولات یک قطعه را مشترک دارند. قوانین گذرنامهٔ دیجیتال محصول هم منشأ هر قطعه را الزام می‌کرد که ردیابی نمی‌کردند.'),
   research=('Commercial PLM systems were evaluated and were capable but priced per seat in a way that meant only purchasing would use them — leaving engineers, the people who choose parts, outside the system. A focused internal tool with an open API was chosen instead, accepting that it does not do change management, on the basis that a tool everyone uses beats a complete tool nobody opens.',
             'سیستم‌های تجاری PLM ارزیابی شدند و توانمند بودند اما قیمت‌گذاری به‌ازای هر کاربر به‌گونه‌ای بود که فقط واحد خرید از آن‌ها استفاده می‌کرد — و مهندسان، یعنی کسانی که قطعه را انتخاب می‌کنند، بیرون سیستم می‌ماندند. به‌جایش ابزار داخلی متمرکز با API باز انتخاب شد و پذیرفته شد که مدیریت تغییر ندارد، بر این مبنا که ابزاری که همه استفاده می‌کنند بر ابزار کاملی که کسی بازش نمی‌کند برتری دارد.'),
   design=('Manufacturer part numbers are canonicalised on ingest, because the same part appears with a dozen formatting variants across distributors and matching on raw strings produces both false alerts and missed ones. Lifecycle state is stored with its source and timestamp so an alert can always be traced to the notice that caused it. The alternates graph is manually curated for critical parts, since automated substitution suggestions were wrong often enough to be dangerous.',
           'شماره‌های قطعهٔ سازنده هنگام دریافت متعارف می‌شوند، چون یک قطعه با ده‌ها گونهٔ قالب‌بندی بین توزیع‌کنندگان ظاهر می‌شود و تطبیق روی رشتهٔ خام هم هشدار کاذب می‌سازد هم موارد ازدست‌رفته. وضعیت چرخهٔ عمر با منبع و مهر زمانی‌اش ذخیره می‌شود تا هر هشدار همیشه به اعلامیه‌ای که سببش بوده قابل ردیابی باشد. گراف جایگزین‌ها برای قطعات بحرانی دستی نگهداری می‌شود، چون پیشنهادهای جایگزینی خودکار به‌قدر کافی اشتباه بودند که خطرناک باشند.'),
   development=('The first alerting run produced 1,400 notifications and everyone muted them within a day. Filtering to parts actually present in an active BOM, and grouping by product rather than by part, cut it to about a dozen actionable items a week. An alerting system that is ignored is worse than none, because it creates a false sense of coverage.',
                'اولین اجرای هشداردهی ۱٬۴۰۰ اعلان تولید کرد و همه ظرف یک روز بی‌صدایشان کردند. فیلترکردن به قطعاتی که واقعاً در یک BOM فعال حضور دارند و گروه‌بندی بر اساس محصول به‌جای قطعه، آن را به حدود ده‌دوازده مورد قابل اقدام در هفته رساند. سامانهٔ هشداری که نادیده گرفته می‌شود از نبودنش بدتر است، چون حس کاذب پوشش می‌سازد.'),
   learned=('Alert relevance is a product feature, not a configuration detail — I have now seen the same mute-everything failure three times and the fix is always to filter by consequence rather than by event. Choosing the tool engineers would actually open, over the more complete one they would not, is the decision that made the data accurate enough to be useful.',
            'ارتباط‌داشتن هشدار یک قابلیت محصول است نه جزئیات پیکربندی — حالا همین شکستِ همه‌را-بی‌صدا-کن را سه بار دیده‌ام و راه‌حل همیشه فیلترکردن بر اساس پیامد است نه بر اساس رویداد. انتخاب ابزاری که مهندسان واقعاً بازش می‌کنند بر ابزار کامل‌تری که بازش نمی‌کنند، تصمیمی بود که داده را آن‌قدر دقیق کرد که مفید باشد.')),

 # ══════════════════════════════════════════════ INTELLIGENCE
 'defectvision': dict(
   role=('Machine learning engineer', 'مهندس یادگیری ماشین'),
   arch="""line camera              inference                action
───────────              ─────────                ──────
12 MP ──┐
global  │  GigE   ┌────────────────────┐
shutter ├────────►│ Jetson Orin NX     │
        │  8 fps  │ ┌────────────────┐ │
strobe ─┘         │ │ YOLO detector  │ │ fast path
                  │ └───────┬────────┘ │ 12 ms
                  │         │ crops    │
                  │ ┌───────▼────────┐ │
                  │ │ Qwen2.5-VL 2B  │ │ slow path
                  │ │ classify +     │ │ 180 ms
                  │ │ explain        │ │ (uncertain only)
                  │ └───────┬────────┘ │
                  └─────────┼──────────┘
                            ▼
                  ┌────────────────────┐
                  │ reject actuator    │
                  │ + reviewed queue   │
                  └────────────────────┘""",
   challenge=('A rule-based vision system on a moulding line caught 71% of defects and produced so many false rejects that operators had switched it to advisory mode, which meant it did nothing. Defect types drifted with tooling wear, so every new defect class needed a vision engineer and two weeks. Escaped defects were reaching customers at about 340 ppm.',
              'یک سامانهٔ بینایی قاعده‌محور روی خط قالب‌گیری ۷۱ درصد عیوب را می‌گرفت و آن‌قدر رد کاذب تولید می‌کرد که اپراتورها آن را به حالت مشورتی برده بودند، یعنی هیچ کاری نمی‌کرد. انواع عیب با سایش قالب رانش می‌کردند، پس هر کلاس عیب جدید یک مهندس بینایی و دو هفته می‌خواست. عیوب فراری با حدود ۳۴۰ در میلیون به دست مشتری می‌رسیدند.'),
   research=('A supervised CNN was trained first and reached 94% on known classes but, by construction, could not handle a defect type absent from training data — which was the actual operational problem. A vision-language model can be given a description of an unfamiliar defect and reason about it zero-shot. The cost is latency: 180 ms against 12 ms, too slow for every part at line rate.',
             'ابتدا یک CNN بانظارت آموزش داده شد و روی کلاس‌های شناخته‌شده به ۹۴ درصد رسید اما بنا به ساختار نمی‌توانست نوع عیبی را که در دادهٔ آموزشی نبود مدیریت کند — که مسئلهٔ عملیاتی واقعی همان بود. به مدل زبانی-بینایی می‌توان توصیف یک عیب ناآشنا را داد تا صفر-شات دربارهٔ آن استدلال کند. هزینه‌اش تأخیر است: ۱۸۰ میلی‌ثانیه در برابر ۱۲ میلی‌ثانیه، برای هر قطعه با نرخ خط بیش از حد کند.'),
   design=('A two-stage cascade resolves the latency conflict: the fast detector handles every part, and only parts it is uncertain about go to the VLM. About 4% of parts take the slow path, which fits the cycle budget. The VLM also returns a short natural-language reason for its verdict, which is what convinced quality engineers to take the system out of advisory mode — they could audit its reasoning.',
           'یک آبشار دومرحله‌ای تعارض تأخیر را حل می‌کند: آشکارساز سریع همهٔ قطعات را مدیریت می‌کند و فقط قطعاتی که دربارهٔ آن‌ها نامطمئن است به مدل زبانی-بینایی می‌روند. حدود ۴ درصد قطعات مسیر کند را می‌روند، که در بودجهٔ سیکل جا می‌شود. مدل زبانی-بینایی همچنین یک دلیل کوتاه به زبان طبیعی برای حکمش برمی‌گرداند، و همین بود که مهندسان کیفیت را قانع کرد سامانه را از حالت مشورتی خارج کنند — می‌توانستند استدلالش را ممیزی کنند.'),
   development=('Precision looked excellent in validation and dropped in production. The training set had been collected over four days on one tool, and the model had partly learned that tool\'s specific surface texture rather than the defects. Rebuilding the set across three tools and six weeks fixed it. Validation splits drawn from the same collection window will hide this every time.',
                'دقت در اعتبارسنجی عالی به‌نظر می‌رسید و در تولید افت کرد. مجموعهٔ آموزشی طی چهار روز روی یک قالب جمع شده بود و مدل تا حدی بافت سطح همان قالب را یاد گرفته بود نه عیوب را. بازسازی مجموعه روی سه قالب و شش هفته حلش کرد. تقسیم‌بندی‌های اعتبارسنجی که از همان پنجرهٔ جمع‌آوری برداشته شوند این را هر بار پنهان می‌کنند.'),
   learned=('Split validation data by collection session, not randomly — a random split on temporally clustered data reports a number that means nothing. The cascade pattern is the other thing I reuse constantly: pay for the expensive model only where the cheap one is unsure, and you usually get the accuracy of the former at close to the cost of the latter.',
            'دادهٔ اعتبارسنجی را بر اساس جلسهٔ جمع‌آوری تقسیم کنید نه تصادفی — تقسیم تصادفی روی دادهٔ خوشه‌ای زمانی، عددی گزارش می‌کند که هیچ معنایی ندارد. الگوی آبشاری چیز دیگری است که مدام استفاده می‌کنم: هزینهٔ مدل گران را فقط جایی بپردازید که مدل ارزان نامطمئن است، و معمولاً دقت اولی را نزدیک به هزینهٔ دومی می‌گیرید.')),

 'predmaint': dict(
   role=('ML and reliability engineer', 'مهندس یادگیری ماشین و قابلیت اطمینان'),
   arch="""signals                  features                 decision
───────                  ────────                 ────────
vibration ─┐
           │  ┌──────────────────┐
current ───┼─►│ windowed stats   │
           │  │ + FFT bands      │
temp ──────┤  │ + trend slopes   │
           │  └────────┬─────────┘
runtime ───┘           ▼
hours         ┌──────────────────┐
              │ gradient boosted │  P(failure
              │ trees            │  within 14 d)
              └────────┬─────────┘
                       ▼
              ┌──────────────────┐   ┌─────────────┐
              │ threshold tuned  │──►│ CMMS work   │
              │ on cost, not F1  │   │ order       │
              └──────────────────┘   └─────────────┘""",
   challenge=('A plant ran 60 critical pumps on fixed 90-day maintenance intervals. Roughly half the interventions found nothing wrong, while two failures a year still happened between services, each costing about 14 hours of lost output. The maintenance team had been burned by a previous analytics project and were openly sceptical.',
              'یک کارخانه ۶۰ پمپ بحرانی را با بازه‌های نگهداری ثابت ۹۰ روزه اجرا می‌کرد. تقریباً نیمی از مداخلات هیچ ایرادی پیدا نمی‌کردند، در حالی که سالی دو خرابی همچنان بین سرویس‌ها رخ می‌داد که هرکدام حدود ۱۴ ساعت توقف تولید هزینه داشت. تیم نگهداری از یک پروژهٔ تحلیلی قبلی زخم خورده بود و آشکارا شکاک بودند.'),
   research=('An LSTM was the fashionable choice and was benchmarked against gradient-boosted trees on engineered features. The trees matched it on ROC-AUC with a tenth of the training data and, decisively, produced feature attributions a maintenance engineer could read. Given the team\'s scepticism, a model they could interrogate was worth more than a marginally better opaque one.',
             'یک LSTM انتخاب مد روز بود و در برابر درخت‌های تقویت‌شدهٔ گرادیانی روی ویژگی‌های مهندسی‌شده بنچمارک شد. درخت‌ها با یک‌دهم دادهٔ آموزشی روی ROC-AUC برابری کردند و به‌طور تعیین‌کننده، انتساب ویژگی‌ای تولید کردند که مهندس نگهداری می‌توانست بخواند. با توجه به شکاکیت تیم، مدلی که بتوانند بازخواستش کنند از مدل مبهم اندکی بهتر ارزشمندتر بود.'),
   design=('The decision threshold is set from cost, not from a balanced F1: a missed failure costs about €18,000 and an unnecessary inspection about €400, so the operating point is deliberately far towards recall. Predictions are expressed as a probability of failure within 14 days rather than a remaining-useful-life number, because the horizon matters for scheduling and a false-precision RUL figure destroys trust the first time it is wrong.',
           'آستانهٔ تصمیم از روی هزینه تنظیم می‌شود نه F1 متوازن: یک خرابی ازدست‌رفته حدود ۱۸ هزار یورو و یک بازرسی غیرضروری حدود ۴۰۰ یورو هزینه دارد، پس نقطهٔ کار عمداً به‌سمت فراخوانی متمایل است. پیش‌بینی‌ها به‌صورت احتمال خرابی ظرف ۱۴ روز بیان می‌شوند نه عدد عمر مفید باقی‌مانده، چون افق برای زمان‌بندی مهم است و رقم RUL با دقت کاذب، اولین باری که اشتباه از آب دربیاید اعتماد را نابود می‌کند.'),
   development=('The model initially learned to predict maintenance rather than failure, because the training labels came from work orders and pumps were serviced on a schedule. Relabelling from actual failure events, and excluding the fortnight after any intervention from training, removed the leakage. Reported accuracy fell from 96% to 84% and became real.',
                'مدل در ابتدا یاد گرفت نگهداری را پیش‌بینی کند نه خرابی را، چون برچسب‌های آموزشی از دستورکارها می‌آمدند و پمپ‌ها طبق برنامه سرویس می‌شدند. برچسب‌گذاری مجدد از روی رویدادهای واقعی خرابی و حذف دو هفتهٔ پس از هر مداخله از آموزش، نشت را برطرف کرد. دقت گزارش‌شده از ۹۶ به ۸۴ درصد افت کرد و واقعی شد.'),
   learned=('Target leakage through maintenance records is the standard failure mode of predictive maintenance projects, and it produces a model that looks superb and is useless. I now audit label provenance before training anything. Setting the threshold from an explicit cost ratio also gave the maintenance team a lever they controlled, which did more for adoption than any accuracy improvement.',
            'نشت هدف از طریق سوابق نگهداری، حالت شکست استاندارد پروژه‌های نگهداری پیش‌بینانه است و مدلی می‌سازد که عالی به‌نظر می‌رسد و بی‌فایده است. حالا پیش از آموزش هر چیزی منشأ برچسب را ممیزی می‌کنم. تنظیم آستانه از روی نسبت هزینهٔ صریح هم به تیم نگهداری اهرمی داد که خودشان کنترلش می‌کردند، و این برای پذیرش بیش از هر بهبود دقتی مؤثر بود.')),
}
