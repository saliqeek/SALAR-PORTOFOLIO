# -*- coding: utf-8 -*-
"""Case-study notes: remaining Intelligence (8) and Data/Ops (10)."""

NOTES = {
 # ══════════════════════════════════════ INTELLIGENCE (remaining 8)
 'tinyanomaly': dict(
   role=('Edge ML engineer', 'مهندس یادگیری ماشین لبه'),
   arch="""sensor                   MCU (Cortex-M4F)          uplink
──────                   ────────────────          ──────
IMU ──┐
1 kHz │   ┌──────────────────────────┐
      ├──►│ ring buffer 1024 samples │
mic ──┘   └────────────┬─────────────┘
                       ▼
          ┌──────────────────────────┐
          │ MFCC / spectral features │  2.1 ms
          └────────────┬─────────────┘
                       ▼
          ┌──────────────────────────┐
          │ autoencoder, LiteRT      │  6.4 ms
          │ INT8, 14 kB weights      │  reconstruction
          └────────────┬─────────────┘  error = score
                       ▼
          ┌──────────────────────────┐
          │ score > threshold?       │──► BLE alert
          │ (no cloud in the loop)   │    (12 B)
          └──────────────────────────┘""",
   challenge=('Anomaly detection on 200 machines was running in the cloud, costing about €2,800 a month in ingest and compute for data that was 99.9% normal. Latency from event to alert was 4–6 seconds, too slow to stop a machine before damage. Some sites had bandwidth caps that the raw stream regularly exceeded.',
              'تشخیص ناهنجاری روی ۲۰۰ ماشین در ابر اجرا می‌شد و ماهانه حدود ۲٬۸۰۰ یورو بابت دریافت و پردازش داده‌ای هزینه داشت که ۹۹٫۹ درصدش عادی بود. تأخیر از رویداد تا هشدار ۴ تا ۶ ثانیه بود، برای توقف ماشین پیش از آسیب بیش از حد کند. برخی سایت‌ها سقف پهنای باند داشتند که جریان خام مرتباً از آن می‌گذشت.'),
   research=('A supervised classifier would have needed labelled failure examples, and the whole point was catching failures nobody had seen. An autoencoder trained only on normal operation flags anything it cannot reconstruct, which suits the problem. Quantisation to INT8 was necessary to fit 14 kB of weights on the target MCU; accuracy loss against the float model was measured at 0.4 percentage points, which was acceptable.',
             'یک طبقه‌بند بانظارت به نمونه‌های خرابی برچسب‌خورده نیاز داشت، و کل هدف گرفتن خرابی‌هایی بود که کسی ندیده بود. یک خودرمزگذار که فقط روی کارکرد عادی آموزش دیده، هرچه را نتواند بازسازی کند علامت می‌زند، که مناسب این مسئله است. کوانتیزه‌سازی به INT8 برای جا شدن ۱۴ کیلوبایت وزن روی میکروکنترلر هدف لازم بود؛ افت دقت نسبت به مدل ممیز شناور ۰٫۴ واحد درصد اندازه‌گیری شد که قابل قبول بود.'),
   design=('Everything runs on the MCU: features, inference and thresholding, with the network used only to report a verdict. The threshold adapts slowly to each machine\'s own baseline, because identical machines have measurably different normal signatures and a global threshold produced constant false alarms on the two oldest units. Raw windows around an alert are retained locally for later diagnosis but never streamed continuously.',
           'همه‌چیز روی میکروکنترلر اجرا می‌شود: ویژگی‌ها، استنتاج و آستانه‌گذاری، و شبکه فقط برای گزارش حکم استفاده می‌شود. آستانه به‌کندی با خط پایهٔ خود هر ماشین تطبیق می‌یابد، چون ماشین‌های یکسان امضاهای عادی به‌طور قابل اندازه‌گیری متفاوتی دارند و آستانهٔ سراسری روی دو واحد قدیمی‌تر هشدار کاذب مداوم تولید می‌کرد. پنجره‌های خام پیرامون هشدار به‌صورت محلی برای تشخیص بعدی نگه داشته می‌شوند اما هرگز پیوسته استریم نمی‌شوند.'),
   development=('The model drifted into flagging normal operation after a bearing was replaced on one machine, because the new baseline was genuinely different. Adding a supervised re-baseline step, triggered from the maintenance system when work is completed, resolved it. Automatic drift adaptation was tried first and was worse: it slowly learned to accept a developing fault as normal.',
                'مدل پس از تعویض یاتاقان روی یک ماشین به علامت‌زدن کارکرد عادی رانش کرد، چون خط پایهٔ جدید واقعاً متفاوت بود. افزودن یک مرحلهٔ بازتعریف خط پایه با نظارت، که از سامانهٔ نگهداری هنگام تکمیل کار فعال می‌شود، حلش کرد. تطبیق خودکار رانش اول امتحان شد و بدتر بود: به‌کندی یاد می‌گرفت عیب در حال توسعه را عادی بپذیرد.'),
   learned=('Automatic drift adaptation on an anomaly detector will eventually learn to accept the anomaly. Re-baselining must be an explicit, logged event tied to a known physical change. The economics were also clearer than expected: moving inference to the edge cut the monthly bill by 96% and the latency by two orders of magnitude, and the accuracy cost was a rounding error.',
            'تطبیق خودکار رانش روی آشکارساز ناهنجاری سرانجام یاد می‌گیرد ناهنجاری را بپذیرد. بازتعریف خط پایه باید یک رویداد صریح و ثبت‌شده و گره‌خورده به یک تغییر فیزیکی شناخته‌شده باشد. اقتصادش هم روشن‌تر از انتظار بود: انتقال استنتاج به لبه صورت‌حساب ماهانه را ۹۶ درصد و تأخیر را دو مرتبهٔ بزرگی کاهش داد، و هزینهٔ دقت خطای گردکردن بود.')),

 'docsassist': dict(
   role=('Applied AI engineer', 'مهندس هوش مصنوعی کاربردی'),
   arch="""corpus                   retrieval                answer
──────                   ─────────                ──────
14k PDFs ─┐
schematics│  ┌──────────────────────┐
datasheets├─►│ ColPali page         │  visual
manuals ──┘  │ embeddings           │  retrieval:
             │ (no OCR step)        │  keeps layout
             └──────────┬───────────┘
                        ▼
             ┌──────────────────────┐
             │ top-k pages + boxes  │
             └──────────┬───────────┘
                        ▼
             ┌──────────────────────┐
             │ VLM reads the page   │
             │ image directly       │
             └──────────┬───────────┘
                        ▼
             ┌──────────────────────┐
             │ answer + page cite   │  refuses if
             │ + highlighted region │  no support
             └──────────────────────┘""",
   challenge=('Engineers spent a measurable share of each week searching 14,000 pages of datasheets and schematics. A conventional RAG system had been built and abandoned: OCR destroyed table structure and could not read schematic symbols at all, so the retrieval returned plausible text from the wrong page and answers were confidently wrong.',
              'مهندسان سهم قابل اندازه‌گیری از هر هفته را صرف جستجو در ۱۴ هزار صفحه دیتاشیت و شماتیک می‌کردند. یک سامانهٔ RAG متعارف ساخته و رها شده بود: OCR ساختار جدول را نابود می‌کرد و اصلاً نمی‌توانست نمادهای شماتیک را بخواند، پس بازیابی متن محتمل از صفحهٔ اشتباه برمی‌گرداند و پاسخ‌ها با اطمینان غلط بودند.'),
   research=('The failure was in retrieval, not generation, so the work went there. ColPali embeds page images directly and skips the OCR stage entirely, preserving layout and diagrams. Measured on a 200-question benchmark built from real engineer queries, page-level retrieval accuracy went from 61% with OCR-based chunking to 93%. Generation quality barely changed; it had never been the problem.',
             'شکست در بازیابی بود نه تولید، پس کار همان‌جا متمرکز شد. ColPali تصاویر صفحه را مستقیماً جاسازی می‌کند و مرحلهٔ OCR را کاملاً کنار می‌گذارد و چیدمان و نمودار را حفظ می‌کند. اندازه‌گیری روی بنچمارک ۲۰۰ پرسشی ساخته‌شده از پرسش‌های واقعی مهندسان، دقت بازیابی در سطح صفحه را از ۶۱ درصد با تکه‌بندی مبتنی بر OCR به ۹۳ درصد رساند. کیفیت تولید تقریباً تغییری نکرد؛ هرگز مسئله نبوده.'),
   design=('Every answer cites the source page and highlights the region it came from, so verification takes seconds. The system refuses when retrieval confidence is low rather than composing something from weakly related pages — an explicit product decision, since for datasheet work a wrong answer is far more costly than no answer. Refusals are logged and reviewed as a corpus gap signal.',
           'هر پاسخ صفحهٔ منبع را ارجاع می‌دهد و ناحیه‌ای را که از آن آمده برجسته می‌کند، پس راستی‌آزمایی چند ثانیه طول می‌کشد. سامانه وقتی اطمینان بازیابی پایین است امتناع می‌کند به‌جای سرهم‌کردن چیزی از صفحات ضعیف‌مرتبط — یک تصمیم صریح محصولی، چون در کار دیتاشیت پاسخ اشتباه بسیار پرهزینه‌تر از بی‌پاسخی است. امتناع‌ها ثبت و به‌عنوان سیگنال شکاف در مجموعه بررسی می‌شوند.'),
   development=('Indexing the full corpus took 40 hours on the available GPU and had to be redone whenever the embedding model changed. Splitting the index by document family and versioning embeddings so only changed families reindex brought incremental updates to about 20 minutes. This is unglamorous work that determines whether the system stays current or quietly goes stale.',
                'نمایه‌سازی کل مجموعه روی GPU موجود ۴۰ ساعت طول می‌کشید و هرگاه مدل جاسازی عوض می‌شد باید از نو انجام می‌شد. تقسیم نمایه بر اساس خانوادهٔ سند و نسخه‌بندی جاسازی‌ها تا فقط خانواده‌های تغییریافته دوباره نمایه شوند، به‌روزرسانی افزایشی را به حدود ۲۰ دقیقه رساند. این کار بی‌زرق‌وبرقی است که تعیین می‌کند سامانه به‌روز می‌ماند یا بی‌صدا کهنه می‌شود.'),
   learned=('When a RAG system gives bad answers, measure retrieval before touching the prompt. I have now seen three teams spend months on prompt engineering for what was a retrieval problem in every case. Building the 200-question benchmark first cost three days and made every subsequent decision measurable instead of a matter of opinion.',
            'وقتی یک سامانهٔ RAG پاسخ بد می‌دهد، پیش از دست‌زدن به پرامپت، بازیابی را اندازه بگیرید. حالا سه تیم را دیده‌ام که ماه‌ها روی مهندسی پرامپت صرف کرده‌اند برای چیزی که در هر سه مورد مسئلهٔ بازیابی بود. ساختن آن بنچمارک ۲۰۰ پرسشی در ابتدا سه روز هزینه داشت و هر تصمیم بعدی را به‌جای موضوع سلیقه، قابل اندازه‌گیری کرد.')),

 'yieldopt': dict(
   role=('Data scientist', 'دانشمند داده'),
   arch="""process data             modelling                use
────────────             ─────────                ───
recipe params ─┐
(38 vars)      │  ┌────────────────────┐
               ├─►│ GBM yield model    │
env sensors ───┤  │ + SHAP attribution │
               │  └─────────┬──────────┘
lot genealogy ─┘            │
                            ▼
                  ┌────────────────────┐
                  │ constrained search │  respects
                  │ over safe envelope │  process limits
                  └─────────┬──────────┘
                            ▼
                  ┌────────────────────┐   ┌───────────┐
                  │ suggested setpoint │──►│ engineer  │
                  │ + expected gain    │   │ approves  │
                  │ + confidence       │   └───────────┘
                  └────────────────────┘   never auto""",
   challenge=('A process with 38 controllable parameters had a yield varying between 82% and 94% for reasons nobody could explain. Process engineers changed one variable at a time, which took a week per experiment and could not find interactions. A full factorial design was arithmetically impossible.',
              'فرایندی با ۳۸ پارامتر قابل کنترل، بازدهی متغیر بین ۸۲ تا ۹۴ درصد داشت به دلایلی که کسی نمی‌توانست توضیح دهد. مهندسان فرایند هر بار یک متغیر را عوض می‌کردند، که برای هر آزمایش یک هفته طول می‌کشید و نمی‌توانست برهم‌کنش‌ها را پیدا کند. طرح فاکتوریل کامل از نظر محاسباتی ناممکن بود.'),
   research=('Bayesian optimisation was the natural fit for expensive experiments and was proposed, but it requires running suggested experiments, and this line could not spare the capacity. Instead a model was fitted to two years of historical production data — observational rather than experimental, which weakens causal claims. That limitation was stated explicitly to the engineers rather than glossed over, and suggestions were framed as hypotheses to test.',
             'بهینه‌سازی بیزی برای آزمایش‌های گران انتخاب طبیعی بود و پیشنهاد شد، اما اجرای آزمایش‌های پیشنهادی را می‌طلبد و این خط ظرفیتش را نداشت. به‌جایش مدلی روی دو سال دادهٔ تولید تاریخی برازش شد — مشاهده‌ای نه آزمایشی، که ادعاهای علّی را تضعیف می‌کند. آن محدودیت صریحاً به مهندسان گفته شد نه اینکه لاپوشانی شود، و پیشنهادها به‌عنوان فرضیه‌هایی برای آزمودن قاب‌بندی شدند.'),
   design=('The optimiser searches only within the envelope the process engineers defined as safe, so it cannot propose a setpoint that violates a validated limit. Every suggestion carries an expected gain and a confidence interval, and nothing is applied automatically — an engineer approves each change. SHAP attributions accompany each suggestion so the reasoning is inspectable rather than oracular.',
           'بهینه‌ساز فقط داخل پوششی که مهندسان فرایند به‌عنوان ایمن تعریف کرده‌اند جستجو می‌کند، پس نمی‌تواند نقطه‌تنظیمی پیشنهاد دهد که حد اعتبارسنجی‌شده را نقض کند. هر پیشنهاد یک سود مورد انتظار و بازهٔ اطمینان دارد و هیچ‌چیز خودکار اعمال نمی‌شود — یک مهندس هر تغییر را تأیید می‌کند. انتساب‌های SHAP همراه هر پیشنهادند تا استدلال به‌جای غیب‌گویی، قابل بازرسی باشد.'),
   development=('The model\'s strongest predictor turned out to be ambient humidity, which nobody had been logging deliberately — it was recoverable from a building-management system nobody had connected to production data. That single finding accounted for about a third of the unexplained variance and would never have surfaced from one-variable-at-a-time experiments.',
                'قوی‌ترین پیش‌بین مدل، رطوبت محیط از آب درآمد که کسی عمداً ثبتش نمی‌کرد — از سامانهٔ مدیریت ساختمانی قابل بازیابی بود که کسی به دادهٔ تولید وصلش نکرده بود. همین یک یافته حدود یک‌سوم واریانس توضیح‌داده‌نشده را توجیه می‌کرد و هرگز از آزمایش‌های تک‌متغیره بیرون نمی‌آمد.'),
   learned=('The valuable output was not the optimiser but the discovery of an unlogged variable, which is common: joining datasets nobody had joined before beats tuning models. Being explicit that observational data supports correlation and not causation kept the engineers as collaborators rather than sceptics, and they designed the confirming experiments themselves.',
            'خروجی ارزشمند بهینه‌ساز نبود بلکه کشف یک متغیر ثبت‌نشده بود، که شایع است: پیوند دادن مجموعه‌داده‌هایی که کسی قبلاً پیوندشان نداده بر تنظیم مدل می‌چربد. صراحت دربارهٔ اینکه دادهٔ مشاهده‌ای همبستگی را پشتیبانی می‌کند نه علیت را، مهندسان را به‌جای شکاک، همکار نگه داشت و خودشان آزمایش‌های تأییدی را طراحی کردند.')),

 'countvision': dict(
   role=('Computer vision engineer', 'مهندس بینایی ماشین'),
   arch="""capture                  zero-shot                output
───────                  ─────────                ──────
overhead ──┐
camera     │  ┌──────────────────────┐
           ├─►│ open-vocabulary      │  text prompt:
handheld ──┘  │ detector (OWL-ViT)   │  "blue fitting"
              └──────────┬───────────┘
                         ▼
              ┌──────────────────────┐
              │ dedupe + tracking    │  avoids
              │ across overlapping   │  double count
              │ frames               │
              └──────────┬───────────┘
                         ▼
              ┌──────────────────────┐   ┌───────────┐
              │ count + confidence   │──►│ inventory │
              │ + annotated image    │   │ system    │
              └──────────────────────┘   └───────────┘""",
   challenge=('Stocktaking across a warehouse of 1,800 part types took four people three days each quarter and was accurate to about 92%. Training a detector per part type was infeasible: the catalogue changed monthly and most parts had no labelled images at all.',
              'انبارگردانی در انباری با ۱٬۸۰۰ نوع قطعه هر فصل چهار نفر و سه روز وقت می‌گرفت و دقتش حدود ۹۲ درصد بود. آموزش یک آشکارساز به‌ازای هر نوع قطعه شدنی نبود: کاتالوگ ماهانه تغییر می‌کرد و بیشتر قطعات اصلاً تصویر برچسب‌خورده نداشتند.'),
   research=('Closed-vocabulary detectors were ruled out by the labelling cost. Open-vocabulary detection accepts a text description at inference time, so a new part needs a sentence rather than a dataset. Accuracy is lower than a purpose-trained model — measured at 89% against 97% for the twelve parts where a trained comparison existed — but it works on the 1,788 parts where no trained model would ever exist.',
             'آشکارسازهای واژگان-بسته به‌خاطر هزینهٔ برچسب‌گذاری کنار گذاشته شدند. آشکارسازی واژگان-باز در زمان استنتاج یک توصیف متنی می‌پذیرد، پس قطعهٔ جدید به‌جای مجموعه‌داده یک جمله می‌خواهد. دقتش از مدل اختصاصی‌آموزش‌دیده کمتر است — ۸۹ در برابر ۹۷ درصد برای دوازده قطعه‌ای که مقایسهٔ آموزش‌دیده وجود داشت — اما روی ۱٬۷۸۸ قطعه‌ای کار می‌کند که هرگز مدل آموزش‌دیده‌ای برایشان وجود نخواهد داشت.'),
   design=('Counts are always presented with an annotated image and a confidence figure; the operator confirms or corrects rather than accepting a number. Corrections feed a prompt-refinement loop, so the text description for a troublesome part improves over time without retraining anything. Deduplication across overlapping frames uses simple tracking rather than a learned model, because it was accurate enough and far easier to debug.',
           'شمارش‌ها همیشه با تصویر حاشیه‌نویسی‌شده و رقم اطمینان ارائه می‌شوند؛ اپراتور تأیید یا تصحیح می‌کند نه اینکه عددی را بپذیرد. تصحیح‌ها یک حلقهٔ پالایش پرامپت را تغذیه می‌کنند، پس توصیف متنی برای قطعهٔ دردسرساز به‌مرور بهتر می‌شود بدون بازآموزی هیچ‌چیز. حذف تکراری بین فریم‌های همپوشان از ردیابی ساده استفاده می‌کند نه مدل یادگرفته، چون به‌اندازهٔ کافی دقیق و اشکال‌زدایی‌اش بسیار آسان‌تر بود.'),
   development=('Two visually similar fittings that differed only in thread pitch were consistently conflated, and no prompt wording separated them. Rather than force the model to solve it, those twelve part numbers were flagged for manual count. Knowing where the system does not work is more valuable than pretending it works everywhere.',
                'دو اتصال ظاهراً مشابه که فقط در گام رزوه تفاوت داشتند به‌طور مداوم با هم اشتباه گرفته می‌شدند و هیچ عبارت پرامپتی جدایشان نمی‌کرد. به‌جای واداشتن مدل به حل آن، همان دوازده شمارهٔ قطعه برای شمارش دستی علامت زده شدند. دانستن اینکه سامانه کجا کار نمی‌کند از وانمود کردن به اینکه همه‌جا کار می‌کند ارزشمندتر است.'),
   learned=('Zero-shot at 89% that covers the whole catalogue beat 97% that covers 1% of it — the right accuracy comparison is against the status quo, not against a better model that cannot be built. Explicitly carving out the cases the system cannot handle was what made operators trust the rest of its output.',
            'صفر-شات با ۸۹ درصد که کل کاتالوگ را پوشش می‌دهد بر ۹۷ درصدی که ۱ درصدش را پوشش می‌دهد چربید — مقایسهٔ درست دقت با وضع موجود است نه با مدل بهتری که ساختنی نیست. کنار گذاشتن صریح مواردی که سامانه نمی‌تواند مدیریت کند، همان چیزی بود که اپراتورها را به بقیهٔ خروجی‌اش معتمد کرد.')),

 'n8nops': dict(
   role=('Automation engineer', 'مهندس اتوماسیون'),
   arch="""triggers                 orchestration            actions
────────                 ─────────────            ───────
alarm ──┐
        │   ┌──────────────────────┐
email ──┼──►│ n8n workflow engine  │
        │   │ (self-hosted)        │
form ───┘   └──────────┬───────────┘
                       │
            ┌──────────▼───────────┐
            │ LLM step via MCP     │  tool access
            │ tools: CMMS, docs,   │  is explicit
            │ inventory (read)     │  and scoped
            └──────────┬───────────┘
                       ▼
            ┌──────────────────────┐
            │ human approval gate  │  anything that
            │ for writes           │  costs money
            └──────────┬───────────┘
                       ▼
            ┌──────────────────────┐
            │ create work order    │
            │ order part / notify  │
            └──────────────────────┘""",
   challenge=('When a machine alarm fired, a coordinator spent 20–40 minutes reading the fault code, checking the manual, looking up spare stock and raising a work order. Roughly 60 alarms a week followed one of eight predictable patterns. Previous automation attempts had been brittle scripts that broke whenever a system changed and had no owner.',
              'وقتی هشدار یک ماشین فعال می‌شد، یک هماهنگ‌کننده ۲۰ تا ۴۰ دقیقه صرف خواندن کد خطا، بررسی دفترچه، جستجوی موجودی قطعه و صدور دستورکار می‌کرد. تقریباً ۶۰ هشدار در هفته یکی از هشت الگوی قابل پیش‌بینی را دنبال می‌کردند. تلاش‌های اتوماسیون قبلی اسکریپت‌های شکننده‌ای بودند که هرگاه سامانه‌ای تغییر می‌کرد می‌شکستند و صاحبی نداشتند.'),
   research=('Writing bespoke services was the engineering-default answer and was rejected for the same reason the previous scripts failed: the maintenance team could not modify them, so any process change required a developer and the automation decayed. n8n gives that team a workflow they can read and edit, at the cost of less elegant version control. MCP was used for tool access so the LLM\'s permissions are declared rather than implicit in prompt text.',
             'نوشتن سرویس‌های اختصاصی پاسخ پیش‌فرض مهندسی بود و به همان دلیلی رد شد که اسکریپت‌های قبلی شکست خوردند: تیم نگهداری نمی‌توانست تغییرشان دهد، پس هر تغییر فرایند یک توسعه‌دهنده می‌خواست و اتوماسیون می‌پوسید. n8n به آن تیم گردش‌کاری می‌دهد که می‌توانند بخوانند و ویرایش کنند، به قیمت کنترل نسخهٔ کم‌ظرافت‌تر. MCP برای دسترسی به ابزار استفاده شد تا مجوزهای مدل زبانی اعلام‌شده باشند نه ضمنی در متن پرامپت.'),
   design=('The LLM has read access to documentation, inventory and machine history, and no write access to anything. Every action with a cost — raising an order, dispatching a technician — passes through a human approval step showing exactly what will happen. Workflows fail loudly to a queue rather than retrying silently, because a silent failure in maintenance automation means a machine stays broken and nobody knows.',
           'مدل زبانی به مستندات، موجودی و تاریخچهٔ ماشین دسترسی خواندن دارد و به هیچ‌چیز دسترسی نوشتن ندارد. هر اقدام هزینه‌دار — صدور سفارش، اعزام تکنسین — از یک مرحلهٔ تأیید انسانی می‌گذرد که دقیقاً نشان می‌دهد چه اتفاقی خواهد افتاد. گردش‌کارها به‌جای تلاش مجدد بی‌صدا، با صدای بلند به یک صف شکست می‌خورند، چون شکست بی‌صدا در اتوماسیون نگهداری یعنی ماشین خراب می‌ماند و کسی خبر ندارد.'),
   development=('The model occasionally invented plausible part numbers when the inventory lookup returned nothing. Constraining it to select from returned results only, and returning an explicit "not found" that the workflow handles as a branch rather than passing to the model, eliminated it. Hallucination here was a design error in the tool contract, not a model defect.',
                'مدل گاهی وقتی جستجوی موجودی چیزی برنمی‌گرداند شماره‌قطعه‌های محتمل اختراع می‌کرد. محدودکردنش به انتخاب فقط از نتایج بازگشتی و برگرداندن یک «یافت نشد» صریح که گردش‌کار به‌عنوان یک شاخه مدیریتش می‌کند نه اینکه به مدل پاس بدهد، حذفش کرد. توهم اینجا خطای طراحی در قرارداد ابزار بود نه نقص مدل.'),
   learned=('Most LLM hallucination in agent workflows is a tool-contract problem: if a tool can return nothing and you hand that nothing to the model, it will fill the gap. Handle empty results as control flow. Choosing a tool the maintenance team could own, rather than the cleaner code I wanted to write, is why this automation is still running a year later.',
            'بیشتر توهم مدل زبانی در گردش‌کارهای عاملی مسئلهٔ قرارداد ابزار است: اگر ابزاری بتواند هیچ برنگرداند و شما آن هیچ را به مدل بدهید، خلأ را پر می‌کند. نتایج خالی را به‌عنوان جریان کنترل مدیریت کنید. انتخاب ابزاری که تیم نگهداری می‌توانست مالکش باشد، به‌جای کد تمیزتری که دلم می‌خواست بنویسم، دلیل این است که این اتوماسیون یک سال بعد هنوز کار می‌کند.')),

 'forecast': dict(
   role=('Data scientist', 'دانشمند داده'),
   arch="""inputs                   model                    output
──────                   ─────                    ──────
order history ─┐
               │  ┌────────────────────┐
promotions ────┼─►│ seasonal decomp    │
               │  └─────────┬──────────┘
lead times ────┤            ▼
               │  ┌────────────────────┐
calendar ──────┘  │ quantile GBM       │  P10 / P50 / P90
                  │ per SKU-week       │  not a point
                  └─────────┬──────────┘  estimate
                            ▼
                  ┌────────────────────┐
                  │ safety stock calc  │  service level
                  │ from P90 - P50     │  is a choice
                  └─────────┬──────────┘
                            ▼
                  ┌────────────────────┐
                  │ purchasing plan    │
                  └────────────────────┘""",
   challenge=('Demand planning ran on a spreadsheet using a three-month moving average. Stockouts on fast movers coexisted with 14 months of cover on slow ones, and working capital was tied up in the wrong inventory. Every previous forecasting attempt had been evaluated on mean absolute error, improved that number, and changed nothing about stock levels.',
              'برنامه‌ریزی تقاضا روی یک صفحه‌گسترده با میانگین متحرک سه‌ماهه اجرا می‌شد. کمبود موجودی روی اقلام پرگردش هم‌زمان با ۱۴ ماه پوشش روی اقلام کم‌گردش وجود داشت و سرمایه در گردش در موجودی اشتباه گیر کرده بود. هر تلاش پیش‌بینی قبلی با خطای مطلق میانگین ارزیابی شده بود، آن عدد را بهتر کرده بود و هیچ تغییری در سطوح موجودی نداده بود.'),
   research=('Point forecasts were the problem, not the algorithm. Inventory decisions need a distribution: safety stock is a function of demand variance and lead time, and a single expected value cannot express it. Quantile regression producing P10/P50/P90 changed what the output could be used for. A more accurate point forecast would have been useless in exactly the same way as the previous attempts.',
             'پیش‌بینی نقطه‌ای مسئله بود نه الگوریتم. تصمیم‌های موجودی به توزیع نیاز دارند: موجودی اطمینان تابعی از واریانس تقاضا و زمان تدارک است و یک مقدار مورد انتظار واحد نمی‌تواند بیانش کند. رگرسیون چندکی که P10/P50/P90 تولید می‌کند، آنچه خروجی برایش قابل استفاده بود را عوض کرد. یک پیش‌بینی نقطه‌ای دقیق‌تر دقیقاً به همان شکل تلاش‌های قبلی بی‌فایده می‌شد.'),
   design=('Forecasts are produced per SKU-week as three quantiles, and safety stock is computed from the spread rather than set as a blanket policy. Service level becomes an explicit business choice per product class instead of an accident of the averaging window. Products with fewer than 24 observations fall back to a simple seasonal-naive baseline, because a sophisticated model on thin data is worse than an honest simple one.',
           'پیش‌بینی‌ها به‌ازای هر کالا-هفته به‌صورت سه چندک تولید می‌شوند و موجودی اطمینان از روی پراکندگی محاسبه می‌شود نه به‌عنوان سیاست فراگیر. سطح خدمت به‌جای تصادفِ پنجرهٔ میانگین‌گیری، به یک انتخاب کسب‌وکاری صریح برای هر ردهٔ محصول تبدیل می‌شود. محصولات با کمتر از ۲۴ مشاهده به یک خط پایهٔ سادهٔ فصلی-ساده برمی‌گردند، چون مدل پیچیده روی دادهٔ کم از یک مدل سادهٔ صادق بدتر است.'),
   development=('Backtesting initially looked excellent because promotional flags were being read from the final record, which included whether a promotion had actually run — information unavailable at forecast time. Rebuilding the backtest to use only data available at each historical decision point cut apparent accuracy substantially and made it trustworthy.',
                'آزمون پس‌نگر در ابتدا عالی به‌نظر می‌رسید چون پرچم‌های تبلیغاتی از رکورد نهایی خوانده می‌شدند که شامل این بود که آیا تبلیغ واقعاً اجرا شده — اطلاعاتی که در زمان پیش‌بینی در دسترس نیست. بازسازی آزمون پس‌نگر برای استفاده فقط از دادهٔ در دسترس در هر نقطهٔ تصمیم تاریخی، دقت ظاهری را به‌شدت کم کرد و قابل اعتمادش ساخت.'),
   learned=('Ask what decision the forecast feeds before choosing what to predict. Three previous attempts optimised MAE and changed nothing because inventory needs a distribution, not a mean. And every backtest leaks until proven otherwise — reconstructing the exact information state at each historical decision point is tedious and non-negotiable.',
            'پیش از انتخاب اینکه چه چیزی پیش‌بینی شود، بپرسید پیش‌بینی چه تصمیمی را تغذیه می‌کند. سه تلاش قبلی MAE را بهینه کردند و هیچ تغییری ندادند چون موجودی به توزیع نیاز دارد نه میانگین. و هر آزمون پس‌نگری تا خلافش ثابت نشود نشت دارد — بازسازی وضعیت اطلاعاتی دقیق در هر نقطهٔ تصمیم تاریخی خسته‌کننده و غیرقابل مذاکره است.')),

 'voicecmd': dict(
   role=('Speech and embedded engineer', 'مهندس گفتار و نهفته'),
   arch="""microphone array         on-device ASR            action
────────────────         ─────────────            ──────
4-mic ──┐
beam-   │  ┌──────────────────────┐
forming ├─►│ noise suppression    │  90 dB ambient
        │  │ + AEC                │
VAD ────┘  └──────────┬───────────┘
                      ▼
           ┌──────────────────────┐
           │ Whisper-small INT8   │  fixed 40-phrase
           │ constrained grammar  │  grammar, not
           └──────────┬───────────┘  free dictation
                      ▼
           ┌──────────────────────┐
           │ confirm on screen    │  read-only
           │ + verbal readback    │  queries execute;
           └──────────┬───────────┘  writes confirm
                      ▼
                 MES / andon""",
   challenge=('Operators wearing gloves and holding parts could not use a touchscreen, so production data was recorded on paper and typed in later — introducing a delay and a transcription error rate of about 3%. Ambient noise on the line measured 85–90 dBA, and the plant would not permit cloud speech services.',
              'اپراتورهایی که دستکش داشتند و قطعه در دست بودند نمی‌توانستند از صفحهٔ لمسی استفاده کنند، پس دادهٔ تولید روی کاغذ ثبت و بعداً تایپ می‌شد — که تأخیر و نرخ خطای رونویسی حدود ۳ درصد ایجاد می‌کرد. نویز محیط روی خط ۸۵ تا ۹۰ دسی‌بل اندازه‌گیری شد و کارخانه اجازهٔ سرویس‌های گفتار ابری را نمی‌داد.'),
   research=('General-purpose speech recognition was tested at line noise and produced a word error rate above 30%, unusable. Constraining recognition to a fixed 40-phrase grammar rather than open dictation dropped it below 4%, because the decoder can reject anything outside the grammar. The trade-off is inflexibility, accepted because the actual task vocabulary genuinely is 40 phrases.',
             'تشخیص گفتار عمومی در نویز خط آزمایش شد و نرخ خطای واژه بالای ۳۰ درصد تولید کرد، غیرقابل استفاده. محدودکردن تشخیص به یک گرامر ثابت ۴۰ عبارتی به‌جای دیکتهٔ باز آن را زیر ۴ درصد آورد، چون رمزگشا می‌تواند هرچه بیرون گرامر است را رد کند. مصالحه‌اش انعطاف‌ناپذیری است که پذیرفته شد چون واژگان واقعی این کار حقیقتاً ۴۰ عبارت است.'),
   design=('A four-microphone beamforming array points at the operator and rejects machine noise from other directions, which contributed more improvement than any model change. Read-only queries execute immediately; anything that writes to the MES requires either an on-screen confirmation or a verbal readback the operator accepts. Push-to-talk rather than a wake word, because wake words fail at 90 dB.',
           'یک آرایهٔ چهارمیکروفونهٔ شکل‌دهندهٔ پرتو به اپراتور نشانه می‌رود و نویز ماشین از جهات دیگر را رد می‌کند، که بیش از هر تغییر مدلی بهبود داد. پرس‌وجوهای فقط-خواندنی فوراً اجرا می‌شوند؛ هرچه در MES می‌نویسد یا تأیید روی صفحه می‌خواهد یا بازخوانی شفاهی که اپراتور بپذیرد. فشار-برای-صحبت به‌جای واژهٔ بیدارباش، چون واژه‌های بیدارباش در ۹۰ دسی‌بل شکست می‌خورند.'),
   development=('Accuracy varied significantly between operators, and the pattern was accent and pitch rather than anything technical. Rather than ask people to change how they speak, per-operator acoustic adaptation was added using 30 seconds of enrolment audio, which closed most of the gap. The system is used by people, and people do not have a standard voice.',
                'دقت بین اپراتورها به‌طور معناداری فرق می‌کرد و الگویش لهجه و زیروبمی صدا بود نه چیزی فنی. به‌جای درخواست از افراد برای تغییر نحوهٔ صحبت، تطبیق آکوستیک برای هر اپراتور با ۳۰ ثانیه صدای ثبت‌نام اضافه شد که بیشتر شکاف را بست. سامانه را آدم‌ها استفاده می‌کنند و آدم‌ها صدای استاندارد ندارند.'),
   learned=('The microphone array improved recognition more than any model work, which is the general shape of speech problems: fix the signal before the model. Constraining the grammar to the real task vocabulary was the other big win — the instinct to support free-form input would have made the system unusable in this environment.',
            'آرایهٔ میکروفون بیش از هر کار مدلی تشخیص را بهتر کرد، که شکل عمومی مسائل گفتار همین است: پیش از مدل، سیگنال را درست کنید. محدودکردن گرامر به واژگان واقعی کار، برد بزرگ دیگر بود — غریزهٔ پشتیبانی از ورودی آزاد، سامانه را در این محیط غیرقابل استفاده می‌کرد.')),

 'qcagent': dict(
   role=('AI systems engineer', 'مهندس سامانه‌های هوش مصنوعی'),
   arch="""evidence                 agent                    output
────────                 ─────                    ──────
test reports ─┐
              │  ┌────────────────────┐
SBOM ─────────┼─►│ retrieval over     │
              │  │ regulation text +  │
CVE feed ─────┤  │ project evidence   │
              │  └─────────┬──────────┘
design docs ──┘            ▼
                 ┌────────────────────┐
                 │ per-clause check   │  cites the
                 │ CRA / IEC 62443    │  clause and
                 └─────────┬──────────┘  the evidence
                           ▼
                 ┌────────────────────┐   ┌───────────┐
                 │ gap list + draft   │──►│ compliance│
                 │ (never signs off)  │   │ engineer  │
                 └────────────────────┘   └───────────┘""",
   challenge=('Preparing a Cyber Resilience Act technical file meant a compliance engineer manually cross-referencing 80 clauses against scattered evidence — test reports, SBOMs, design documents — taking about six weeks per product. With eleven products to certify before the September 2026 milestone, the timeline did not work.',
              'آماده‌سازی پروندهٔ فنی قانون تاب‌آوری سایبری یعنی یک مهندس انطباق که ۸۰ بند را دستی با شواهد پراکنده — گزارش‌های تست، SBOMها، اسناد طراحی — تطبیق می‌داد و برای هر محصول حدود شش هفته طول می‌کشید. با یازده محصول برای گواهی پیش از نقطهٔ عطف سپتامبر ۲۰۲۶، زمان‌بندی جواب نمی‌داد.'),
   research=('A single large prompt containing the regulation and all evidence was tried and failed: it produced confident, unciteable summaries and missed clauses entirely. Decomposing into one retrieval-and-check task per clause was slower and far more reliable, because each check has a bounded context and a verifiable citation. Structure beat context-window size.',
             'یک پرامپت بزرگ واحد حاوی مقررات و همهٔ شواهد امتحان شد و شکست خورد: خلاصه‌های مطمئن و غیرقابل ارجاع تولید می‌کرد و بندهایی را کاملاً از قلم می‌انداخت. تجزیه به یک وظیفهٔ بازیابی-و-بررسی برای هر بند کندتر و بسیار قابل‌اتکاتر بود، چون هر بررسی زمینهٔ محدود و ارجاع قابل راستی‌آزمایی دارد. ساختار بر اندازهٔ پنجرهٔ زمینه چربید.'),
   design=('The agent produces a gap list and a draft, and explicitly cannot mark anything as compliant — sign-off stays with a named human, which is both a regulatory requirement and the right allocation of responsibility. Every assertion links to the clause text and the specific evidence document and page. Where evidence is missing the output says so rather than inferring compliance from adjacent material.',
           'عامل یک فهرست شکاف و یک پیش‌نویس تولید می‌کند و صریحاً نمی‌تواند چیزی را منطبق علامت بزند — تأیید نهایی نزد یک انسانِ نام‌برده می‌ماند، که هم الزام مقرراتی است و هم تخصیص درست مسئولیت. هر ادعا به متن بند و سند و صفحهٔ شواهد مشخص لینک می‌شود. جایی که شواهد نیست خروجی همان را می‌گوید نه اینکه انطباق را از مطالب مجاور استنتاج کند.'),
   development=('Early runs marked clauses satisfied on the basis of a document that merely mentioned the topic. Requiring the model to quote the specific sentence supporting each finding, and rejecting findings where the quote did not actually appear in the cited document, removed most false positives. Verification of the citation, not the claim, was the effective control.',
                'اجراهای اولیه بندهایی را بر اساس سندی که صرفاً موضوع را ذکر کرده بود برآورده‌شده علامت می‌زدند. الزام مدل به نقل جملهٔ مشخص پشتیبان هر یافته و رد یافته‌هایی که نقل‌قولشان واقعاً در سند ارجاع‌شده وجود نداشت، بیشتر مثبت‌های کاذب را حذف کرد. راستی‌آزمایی ارجاع، نه ادعا، کنترل مؤثر بود.'),
   learned=('Verifying that a quoted sentence exists in the cited source is a cheap, mechanical check that catches most confident nonsense — far more effective than prompting for care. For regulated work the boundary matters more than the capability: a tool that drafts and a human who signs is a defensible arrangement, and any design where the tool signs is not.',
            'راستی‌آزمایی اینکه جملهٔ نقل‌شده در منبع ارجاع‌شده وجود دارد یک بررسی ارزان و مکانیکی است که بیشتر مزخرفات مطمئن را می‌گیرد — بسیار مؤثرتر از درخواست دقت در پرامپت. برای کار تحت مقررات، مرز از توانایی مهم‌تر است: ابزاری که پیش‌نویس می‌کند و انسانی که امضا می‌کند ترتیب قابل دفاعی است، و هر طراحی‌ای که ابزار در آن امضا کند نیست.')),

 # ══════════════════════════════════════════ DATA, OPS & PRACTICE
 'tsdb': dict(
   role=('Data platform engineer', 'مهندس پلتفرم داده'),
   arch="""writers                  storage                  readers
───────                  ───────                  ───────
1,800 tags ─┐
@ 1 Hz      │  ┌────────────────────┐
            ├─►│ TimescaleDB        │
batch ETL ──┘  │ hypertable, 1 d    │
               │ chunks             │
               │  ├ raw     7 d     │──► live dashboards
               │  ├ 1 min   90 d    │──► trend analysis
               │  ├ 1 hour  2 y     │──► reporting
               │  └ 1 day   10 y    │──► compliance
               └─────────┬──────────┘
                         │ continuous aggregates
                         ▼ refresh incrementally
               ┌────────────────────┐
               │ compression after  │  11:1 on
               │ 7 days             │  this data
               └────────────────────┘""",
   challenge=('A plant historian stored 1,800 tags at 1 Hz in a relational table that had reached 4.2 billion rows. A one-month trend query took over three minutes, so engineers had stopped using it. Retention policy required ten years, and the database was growing 340 GB a year with no compression.',
              'یک تاریخ‌نگار کارخانه ۱٬۸۰۰ تگ را با نرخ ۱ هرتز در یک جدول رابطه‌ای ذخیره می‌کرد که به ۴٫۲ میلیارد سطر رسیده بود. یک پرس‌وجوی روند یک‌ماهه بیش از سه دقیقه طول می‌کشید، پس مهندسان استفاده از آن را کنار گذاشته بودند. سیاست نگهداری ده سال را الزام می‌کرد و پایگاه داده سالانه ۳۴۰ گیگابایت بدون فشرده‌سازی رشد می‌کرد.'),
   research=('InfluxDB and TimescaleDB were both benchmarked on a copy of the real workload. Influx was faster on pure ingest, but the reporting layer, the ERP integration and the team\'s skills were all SQL. TimescaleDB\'s ingest was sufficient at this volume, and staying on PostgreSQL avoided rewriting every downstream consumer — a migration cost that dominated the comparison.',
             'هم InfluxDB و هم TimescaleDB روی کپی بار کاری واقعی بنچمارک شدند. Influx در دریافت خالص سریع‌تر بود، اما لایهٔ گزارش‌گیری، یکپارچگی با ERP و مهارت‌های تیم همه SQL بودند. دریافت TimescaleDB در این حجم کافی بود و ماندن روی PostgreSQL از بازنویسی همهٔ مصرف‌کنندگان پایین‌دست جلوگیری کرد — هزینهٔ مهاجرتی که بر کل مقایسه غالب بود.'),
   design=('Four retention tiers with continuous aggregates: raw for a week, then minute, hour and day rollups with progressively longer retention. Nearly every query anyone actually runs hits an aggregate rather than raw data, which is why the same question that took three minutes now takes 180 ms. Compression after seven days achieves about 11:1 on this data, making the ten-year requirement affordable.',
           'چهار لایهٔ نگهداری با تجمیع‌های پیوسته: خام برای یک هفته، سپس تجمیع دقیقه، ساعت و روز با نگهداری تدریجاً طولانی‌تر. تقریباً هر پرس‌وجویی که کسی واقعاً اجرا می‌کند به یک تجمیع می‌خورد نه دادهٔ خام، و به همین دلیل همان پرسشی که سه دقیقه طول می‌کشید حالا ۱۸۰ میلی‌ثانیه می‌برد. فشرده‌سازی پس از هفت روز روی این داده حدود ۱۱ به ۱ به دست می‌دهد و الزام ده‌ساله را مقرون‌به‌صرفه می‌کند.'),
   development=('Migrating 4.2 billion rows without downtime required dual-writing to both systems for six weeks while backfilling history in chunks. A row-count and checksum comparison per day-chunk caught a timezone handling difference that would have silently shifted two months of data by an hour. Verify migrations per partition, not in aggregate.',
                'مهاجرت ۴٫۲ میلیارد سطر بدون توقف نیازمند نوشتن هم‌زمان در هر دو سامانه به‌مدت شش هفته و پرکردن تاریخچه به‌صورت تکه‌تکه بود. مقایسهٔ تعداد سطر و جمع کنترلی برای هر تکهٔ روزانه یک تفاوت در مدیریت منطقهٔ زمانی را گرفت که بی‌صدا دو ماه داده را یک ساعت جابه‌جا می‌کرد. مهاجرت‌ها را به‌ازای هر پارتیشن راستی‌آزمایی کنید نه به‌صورت تجمیعی.'),
   learned=('Choosing the slower database because it kept every downstream consumer working was correct, and the ingest headroom turned out to be ample. The timezone bug is the one that stays with me: an aggregate row count matched perfectly while the data was an hour out, so verification has to compare values within partitions, not totals.',
            'انتخاب پایگاه دادهٔ کندتر چون همهٔ مصرف‌کنندگان پایین‌دست را کارآمد نگه می‌داشت درست بود و حاشیهٔ دریافت هم فراوان از آب درآمد. باگ منطقهٔ زمانی همانی است که با من مانده: تعداد سطر تجمیعی کاملاً می‌خواند در حالی که داده یک ساعت جابه‌جا بود، پس راستی‌آزمایی باید مقادیر را داخل پارتیشن‌ها مقایسه کند نه جمع کل را.')),

 'k8sedge': dict(
   role=('Platform engineer', 'مهندس پلتفرم'),
   arch="""40 sites                 GitOps                   cluster
────────                 ──────                   ───────
┌──────────────┐
│ k3s, 3 nodes │◄────┐
│ site A       │     │
└──────────────┘     │  pull, never push
┌──────────────┐     │
│ k3s, 3 nodes │◄────┼──── ┌──────────────┐
│ site B       │     │     │ Git repo     │
└──────────────┘     │     │ desired state│
      ...            │     └──────────────┘
┌──────────────┐     │
│ site Z       │◄────┘  sites survive
│ OFFLINE 4 d  │        indefinite
└──────────────┘        disconnection""",
   challenge=('Forty production sites each ran applications deployed by hand over SSH, and no two sites were identically configured. Diagnosing an issue meant asking which version a site was running and often getting the wrong answer. Sites regularly lost connectivity for days, so anything requiring a live control plane was unusable.',
              'چهل سایت تولیدی هرکدام برنامه‌هایی را اجرا می‌کردند که دستی روی SSH مستقر شده بودند و هیچ دو سایتی پیکربندی یکسان نداشتند. تشخیص یک مشکل یعنی پرسیدن اینکه سایت چه نسخه‌ای اجرا می‌کند و اغلب گرفتن پاسخ اشتباه. سایت‌ها مرتباً روزها اتصالشان را از دست می‌دادند، پس هرچیزی که به یک صفحهٔ کنترل زنده نیاز داشت غیرقابل استفاده بود.'),
   research=('Full Kubernetes was rejected on resource grounds: the site hardware was two- and four-core industrial PCs, and the control plane alone would have consumed a third of it. k3s fits in a fraction of the footprint with the same API. A push-based deployment system was also rejected because it cannot work with sites that are offline when you deploy.',
             'کوبرنتیز کامل به دلایل منابع رد شد: سخت‌افزار سایت‌ها رایانه‌های صنعتی دو و چهار هسته‌ای بودند و صفحهٔ کنترل به‌تنهایی یک‌سومش را مصرف می‌کرد. k3s با کسری از ردپا و همان API جا می‌شود. یک سامانهٔ استقرار مبتنی بر ارسال هم رد شد چون با سایت‌هایی که هنگام استقرار آفلاین‌اند کار نمی‌کند.'),
   design=('GitOps with pull-based reconciliation: each site polls the repository and converges towards the declared state when it can reach it. A site offline for a week catches up on reconnection with no operator action and no queued-command replay. Site-specific configuration is expressed as overlays on a common base, so drift is visible as a diff rather than as tribal knowledge.',
           'GitOps با تطبیق مبتنی بر کشیدن: هر سایت مخزن را نظرسنجی می‌کند و هرگاه بتواند به آن برسد به‌سمت وضعیت اعلام‌شده همگرا می‌شود. سایتی که یک هفته آفلاین بوده هنگام اتصال مجدد بدون اقدام اپراتور و بدون بازپخش فرمان‌های صف‌شده خودش را می‌رساند. پیکربندی خاص هر سایت به‌صورت لایه‌های روی یک پایهٔ مشترک بیان می‌شود، پس انحراف به‌جای دانش شفاهی، به‌صورت یک تفاوت دیده می‌شود.'),
   development=('Certificate expiry took out three sites simultaneously after a year, because the initial bootstrap certificates had a 365-day life and nothing renewed them while a site was disconnected. Moving to longer-lived, automatically rotated certificates with an expiry alert at 60 days fixed it. Anniversary failures are invisible in testing by definition.',
                'انقضای گواهی پس از یک سال هم‌زمان سه سایت را از کار انداخت، چون گواهی‌های راه‌اندازی اولیه عمر ۳۶۵ روزه داشتند و تا وقتی سایتی قطع بود چیزی تمدیدشان نمی‌کرد. مهاجرت به گواهی‌های بلندعمرتر با چرخش خودکار و هشدار انقضا در ۶۰ روز حلش کرد. خرابی‌های سالگردی بنا به تعریف در تست نامرئی‌اند.'),
   learned=('Pull-based GitOps is the only model that works when sites are frequently offline, and choosing it early avoided an entire class of queued-command problems. The certificate incident taught me to inventory every expiring credential at design time and alert well before expiry, because time-triggered failures skip straight past every test suite.',
            'GitOps مبتنی بر کشیدن تنها مدلی است که وقتی سایت‌ها مرتباً آفلاین‌اند کار می‌کند و انتخاب زودهنگامش یک دستهٔ کامل از مسائل فرمان‌های صف‌شده را دور زد. حادثهٔ گواهی یادم داد در زمان طراحی از هر اعتبارنامهٔ منقضی‌شونده فهرست بردارم و خیلی پیش از انقضا هشدار بدهم، چون خرابی‌های زمان‌محور مستقیماً از کنار هر مجموعهٔ تستی رد می‌شوند.')),

 'otapipe': dict(
   role=('Release engineer', 'مهندس انتشار'),
   arch="""build                    rollout                  device
─────                    ───────                  ──────
signed image ─┐
+ provenance  │  ┌────────────────────┐
              ├─►│ canary 1%          │  24 h soak
              │  └─────────┬──────────┘
              │            ▼ health gate
              │  ┌────────────────────┐
              │  │ 10%                │  24 h
              │  └─────────┬──────────┘
              │            ▼
              │  ┌────────────────────┐
              └─►│ 100%               │
                 └─────────┬──────────┘
                           ▼
                 ┌────────────────────┐
                 │ A/B partition      │  auto-rollback
                 │ + watchdog confirm │  if no confirm
                 └────────────────────┘  within 3 boots""",
   challenge=('Firmware updates were shipped on USB sticks by field engineers, costing about €400 per site visit across 9,000 devices. A bad release had previously bricked 40 units because there was no rollback path. From 2026 the Cyber Resilience Act also requires a demonstrable secure update mechanism, so the manual process was not merely expensive but non-compliant.',
              'به‌روزرسانی فرم‌ویر با فلش USB توسط مهندسان میدانی ارسال می‌شد و در ۹٬۰۰۰ دستگاه حدود ۴۰۰ یورو به‌ازای هر مراجعه هزینه داشت. یک انتشار بد پیش‌تر ۴۰ واحد را آجر کرده بود چون مسیر بازگشتی وجود نداشت. از ۲۰۲۶ قانون تاب‌آوری سایبری هم مکانیزم به‌روزرسانی امن قابل اثبات را الزام می‌کند، پس فرایند دستی نه‌تنها گران بلکه نامنطبق بود.'),
   research=('Building a bespoke updater was rejected in favour of an A/B partition scheme with an established bootloader, because a home-grown updater is the component you least want to debug remotely. Sigstore was chosen over a private PKI for artefact signing: transparency-log-backed signatures are verifiable by a third party, which matters when a regulator asks how you know what shipped.',
             'ساختن به‌روزرسان اختصاصی به‌نفع طرح پارتیشن A/B با یک بوت‌لودر جاافتاده رد شد، چون به‌روزرسان دست‌ساز آخرین جزئی است که می‌خواهید از راه دور اشکال‌زدایی کنید. Sigstore بر PKI خصوصی برای امضای خروجی ترجیح داده شد: امضاهای پشتیبانی‌شده با لاگ شفافیت توسط شخص ثالث قابل راستی‌آزمایی‌اند، که وقتی یک نهاد نظارتی می‌پرسد از کجا می‌دانید چه چیزی منتشر شده اهمیت دارد.'),
   design=('Devices boot the new partition, and a watchdog reverts to the previous one unless the application explicitly confirms health within three boots. Rollout is staged 1% → 10% → 100% with a 24-hour soak and automatic halt on any health regression. The device decides its own fate: a unit that cannot reach the server still rolls back correctly, because the confirmation is local.',
           'دستگاه‌ها پارتیشن جدید را بوت می‌کنند و یک نگهبان تا وقتی برنامه ظرف سه بوت سلامتش را صریحاً تأیید نکند به پارتیشن قبلی برمی‌گردد. انتشار مرحله‌ای ۱ به ۱۰ به ۱۰۰ درصد با ۲۴ ساعت خیساندن و توقف خودکار در هر پس‌رفت سلامت است. دستگاه سرنوشت خودش را تعیین می‌کند: واحدی که نمی‌تواند به سرور برسد باز هم درست بازمی‌گردد، چون تأیید محلی است.'),
   development=('The first canary revealed that 6% of the fleet had insufficient free flash for a second partition — older hardware revisions nobody had inventoried. Those units needed a compressed single-partition path with a recovery image instead. Discovering this at 1% rather than at 100% is exactly what the canary is for.',
                'اولین کاناری نشان داد ۶ درصد ناوگان فلش آزاد کافی برای پارتیشن دوم ندارند — بازنگری‌های سخت‌افزاری قدیمی‌تری که کسی فهرستشان نکرده بود. آن واحدها به‌جایش نیازمند مسیر تک‌پارتیشنی فشرده با ایمیج بازیابی بودند. کشف این موضوع در ۱ درصد به‌جای ۱۰۰ درصد دقیقاً همان کاری است که کاناری برایش هست.'),
   learned=('Rollback must be a device-local decision, because the failure mode you most need it for is the one where the device cannot talk to you. Staged rollout paid for itself on the very first release by exposing an undocumented hardware variant, and I now treat any fleet inventory as unreliable until a canary has confirmed it.',
            'بازگشت باید تصمیمی محلی روی دستگاه باشد، چون حالت خرابی‌ای که بیش از همه به آن نیاز دارید همانی است که دستگاه نمی‌تواند با شما حرف بزند. انتشار مرحله‌ای همان انتشار اول خرجش را درآورد با آشکارکردن یک گونهٔ سخت‌افزاری مستندنشده، و حالا هر فهرست ناوگانی را تا وقتی کاناری تأییدش نکرده غیرقابل‌اتکا می‌دانم.')),

 'observ': dict(
   role=('Observability engineer', 'مهندس رصدپذیری'),
   arch="""hosts                    collection               correlation
─────                    ──────────               ───────────
┌─────────────┐
│ eBPF probes │  no code changes,
│ kernel      │  no redeploy
└──────┬──────┘
       │ syscalls, net, latency
       ▼
┌─────────────┐   OTLP   ┌──────────────┐
│ otel        │ ────────►│ collector    │
│ collector   │          │ + tail sample│
└─────────────┘          └──────┬───────┘
                                ▼
       ┌────────────────────────────────────┐
       │ trace_id joins:                    │
       │  firmware event ↔ service span ↔   │
       │  machine state                     │
       └────────────────┬───────────────────┘
                        ▼
              ┌──────────────────┐
              │ alert names the  │
              │ cause, not the   │
              │ symptom          │
              └──────────────────┘""",
   challenge=('An incident meant three teams — firmware, backend and controls — each looking at their own dashboard and concluding the problem was elsewhere. Mean time to identify a cause was 90 minutes. Instrumenting the legacy services properly would have required redeploying applications the business would not allow to be touched.',
              'یک حادثه یعنی سه تیم — فرم‌ویر، بک‌اند و کنترل — هرکدام به داشبورد خودشان نگاه می‌کردند و نتیجه می‌گرفتند مشکل جای دیگری است. میانگین زمان شناسایی علت ۹۰ دقیقه بود. ابزارگذاری درست سرویس‌های قدیمی نیازمند استقرار مجدد برنامه‌هایی بود که کسب‌وکار اجازهٔ دست‌زدن به آن‌ها را نمی‌داد.'),
   research=('Traditional APM agents needed code changes and a restart per service, which was the blocker rather than the cost. eBPF collects syscall, network and latency data from the kernel with no application modification at all, which made instrumenting the untouchable legacy services possible. The gap is application-level semantics, so eBPF was combined with OpenTelemetry where code could be changed.',
             'عامل‌های سنتی APM به تغییر کد و ری‌استارت هر سرویس نیاز داشتند، که مانع اصلی بود نه هزینه. eBPF دادهٔ فراخوان سیستمی، شبکه و تأخیر را از کرنل بدون هیچ تغییری در برنامه جمع می‌کند، که ابزارگذاری سرویس‌های قدیمی دست‌نزدنی را ممکن کرد. شکافش معناشناسی سطح برنامه است، پس eBPF با OpenTelemetry ترکیب شد جایی که کد قابل تغییر بود.'),
   design=('A single trace id propagates from the firmware event through the services to the machine state record, which is what turns three separate dashboards into one causal chain. Tail-based sampling keeps every trace that errored or exceeded a latency threshold and discards most successful ones, holding storage cost flat while never dropping the traces anyone actually looks at.',
           'یک شناسهٔ ردیابی واحد از رویداد فرم‌ویر تا سرویس‌ها و رکورد وضعیت ماشین منتشر می‌شود، و همین است که سه داشبورد جدا را به یک زنجیرهٔ علّی تبدیل می‌کند. نمونه‌گیری مبتنی بر دُم هر ردیابی را که خطا داده یا از آستانهٔ تأخیر گذشته نگه می‌دارد و بیشتر موفق‌ها را دور می‌ریزد، و هزینهٔ ذخیره‌سازی را ثابت نگه می‌دارد بدون اینکه هرگز ردیابی‌هایی را که کسی واقعاً نگاه می‌کند از دست بدهد.'),
   development=('The eBPF probes cost 11% CPU on the busiest node, well above the 2% budget. Most of it was one probe attached to a very high-frequency syscall that turned out to contribute nothing to the traces anyone used. Removing it and sampling two others brought overhead to 1.4%. Probe selection matters more than probe efficiency.',
                'کاوشگرهای eBPF روی پرکارترین نود ۱۱ درصد پردازنده هزینه داشتند، بسیار بالاتر از بودجهٔ ۲ درصدی. بیشترش از یک کاوشگر متصل به یک فراخوان سیستمی بسیار پرتکرار بود که معلوم شد هیچ سهمی در ردیابی‌هایی که کسی استفاده می‌کرد ندارد. حذفش و نمونه‌گیری از دو تای دیگر سربار را به ۱٫۴ درصد رساند. انتخاب کاوشگر از کارایی کاوشگر مهم‌تر است.'),
   learned=('Zero-instrumentation collection is what made this possible at all — the political cost of asking teams to redeploy would have killed the project before the technical work started. On overhead: measure per-probe contribution rather than tuning globally, because it is nearly always one probe on a hot path doing the damage.',
            'جمع‌آوری بدون ابزارگذاری چیزی بود که این پروژه را اصلاً ممکن کرد — هزینهٔ سیاسیِ درخواست استقرار مجدد از تیم‌ها پیش از شروع کار فنی پروژه را می‌کشت. دربارهٔ سربار: سهم هر کاوشگر را جداگانه اندازه بگیرید نه اینکه سراسری تنظیم کنید، چون تقریباً همیشه یک کاوشگر روی مسیر داغ است که آسیب می‌زند.')),

 'iotsec': dict(
   role=('Security engineer', 'مهندس امنیت'),
   arch="""factory                  device                   fleet
───────                  ──────                   ─────
┌──────────────┐
│ provisioning │  key generated
│ station      │  on-device, never
│ (offline)    │  leaves it
└──────┬───────┘
       │ CSR
       ▼
┌──────────────┐        ┌────────────────┐
│ private CA   │───────►│ device cert    │
│ ML-DSA       │        │ + secure elem  │
└──────────────┘        └───────┬────────┘
                                │ mTLS
                                ▼
                        ┌────────────────┐
                        │ fleet service  │
                        │ verifies chain │
                        │ + revocation   │
                        └────────────────┘""",
   challenge=('A connected product line shipped with a shared symmetric key baked into firmware, so extracting it from one device compromised the entire fleet. A penetration test had done exactly that in under a day. The product has a 15-year service life, which puts it beyond the horizon where classical asymmetric cryptography is considered safe.',
              'یک خط محصول متصل با یک کلید متقارن مشترک پخته‌شده در فرم‌ویر عرضه می‌شد، پس استخراجش از یک دستگاه کل ناوگان را به خطر می‌انداخت. یک تست نفوذ دقیقاً همین کار را زیر یک روز انجام داده بود. محصول عمر خدمت ۱۵ ساله دارد، که آن را فراتر از افقی می‌برد که رمزنگاری نامتقارن کلاسیک ایمن در نظر گرفته می‌شود.'),
   research=('A hybrid classical-plus-post-quantum certificate was considered and rejected as unnecessary complexity for a greenfield fleet with no legacy verifier to satisfy. Going directly to ML-DSA with ML-KEM for key agreement was simpler. The cost is larger certificates and handshakes, measured at 340 ms additional connection time, which was acceptable for a device that connects a few times a day.',
             'گواهی ترکیبی کلاسیک به‌علاوهٔ پساکوانتومی بررسی و به‌عنوان پیچیدگی غیرضروری برای ناوگانی نوپا که راستی‌آزمای قدیمی‌ای برای راضی‌کردن ندارد رد شد. رفتن مستقیم به ML-DSA با ML-KEM برای توافق کلید ساده‌تر بود. هزینه‌اش گواهی‌ها و دست‌دادن‌های بزرگ‌تر است، که ۳۴۰ میلی‌ثانیه زمان اتصال اضافی اندازه‌گیری شد و برای دستگاهی که روزی چند بار وصل می‌شود قابل قبول بود.'),
   design=('Each device generates its own key pair inside a secure element during factory provisioning and emits only a certificate signing request; the private key has no export path and no one, including the manufacturer, can extract it. Provisioning runs on an air-gapped station because the CA private key is the single point whose compromise would undo everything. Revocation is checked on every connection, not cached.',
           'هر دستگاه هنگام آماده‌سازی در کارخانه جفت‌کلید خودش را داخل یک المان امن تولید می‌کند و فقط یک درخواست امضای گواهی صادر می‌کند؛ کلید خصوصی مسیر خروجی ندارد و هیچ‌کس، از جمله سازنده، نمی‌تواند استخراجش کند. آماده‌سازی روی ایستگاه جدا از شبکه اجرا می‌شود چون کلید خصوصی مرجع صدور، تنها نقطه‌ای است که مصالحه‌اش همه‌چیز را باطل می‌کند. ابطال در هر اتصال بررسی می‌شود، نه کش.'),
   development=('The larger post-quantum handshake exceeded the MTU on one cellular carrier and fragmented, and that carrier dropped the fragments. Enabling certificate compression and tuning the record size resolved it. Testing across three carriers rather than one would have caught it before field trials, which is now standard practice.',
                'دست‌دادن بزرگ‌تر پساکوانتومی روی یک اپراتور سلولی از MTU گذشت و تکه‌تکه شد و آن اپراتور تکه‌ها را دور می‌ریخت. فعال‌کردن فشرده‌سازی گواهی و تنظیم اندازهٔ رکورد حلش کرد. تست روی سه اپراتور به‌جای یکی، پیش از آزمایش میدانی می‌گرفتش، که حالا رویهٔ استاندارد است.'),
   learned=('Per-device keys generated in hardware are not much harder than a shared key and remove an entire class of catastrophic failure — there was no good reason the original design shipped as it did. The MTU incident is the practical lesson: post-quantum artefacts are bigger, and bigger breaks assumptions buried in transport layers you did not write.',
            'کلیدهای هر دستگاه که در سخت‌افزار تولید می‌شوند خیلی سخت‌تر از کلید مشترک نیستند و یک دستهٔ کامل از خرابی فاجعه‌بار را حذف می‌کنند — هیچ دلیل خوبی نبود که طراحی اولیه آن‌طور منتشر شود. حادثهٔ MTU درس عملی است: خروجی‌های پساکوانتومی بزرگ‌ترند، و بزرگ‌تر فرض‌هایی را می‌شکند که در لایه‌های انتقالی دفن شده‌اند که شما ننوشته‌اید.')),

 'hiltest': dict(
   role=('Test automation engineer', 'مهندس اتوماسیون تست'),
   arch="""CI trigger               HIL rig                  evidence
──────────               ───────                  ────────
git push ──┐
           │  ┌────────────────────┐
           └─►│ flash DUT          │
              └─────────┬──────────┘
                        ▼
              ┌────────────────────┐
              │ stimulus:          │
              │  CAN injector      │
              │  programmable PSU  │
              │  fault relays      │
              └─────────┬──────────┘
                        ▼
              ┌────────────────────┐
              │ 340 test cases     │  incl. brownout,
              │ measured, not      │  bus flood,
              │ simulated          │  sensor open
              └─────────┬──────────┘
                        ▼
              ┌────────────────────┐
              │ signed test report │──► CRA technical
              │ per commit         │    file
              └────────────────────┘""",
   challenge=('Firmware was tested by hand before each release, which meant roughly 30 of 340 possible cases were actually exercised and always the same 30. Two field failures in a year traced to conditions — a brownout during flash write, a flooded CAN bus — that nobody tested because reproducing them manually was tedious. CRA conformity would also require documented test evidence per release.',
              'فرم‌ویر پیش از هر انتشار دستی تست می‌شد، یعنی تقریباً ۳۰ مورد از ۳۴۰ حالت ممکن واقعاً اجرا می‌شدند و همیشه همان ۳۰ تا. دو خرابی میدانی در یک سال به شرایطی برمی‌گشت — افت ولتاژ حین نوشتن فلش، باس CAN اشباع‌شده — که کسی تستشان نمی‌کرد چون بازتولید دستی‌شان خسته‌کننده بود. انطباق CRA هم شواهد تست مستندشده به‌ازای هر انتشار را الزام می‌کرد.'),
   research=('A pure simulation approach using QEMU was prototyped and covered logic well but could not reproduce the failures that actually occurred, all of which involved analogue and timing behaviour. Hardware-in-the-loop costs more to build and maintain but tests the real silicon, and for a product whose field failures were electrical rather than logical that was the deciding factor.',
             'یک رویکرد شبیه‌سازی خالص با QEMU نمونه‌سازی شد و منطق را خوب پوشش داد اما نمی‌توانست خرابی‌هایی را که واقعاً رخ داده بودند بازتولید کند، که همه‌شان رفتار آنالوگ و زمان‌بندی داشتند. سخت‌افزار در حلقه ساخت و نگهداری‌اش گران‌تر است اما سیلیکون واقعی را تست می‌کند، و برای محصولی که خرابی‌های میدانی‌اش الکتریکی بود نه منطقی، همین عامل تعیین‌کننده بود.'),
   design=('The rig can inject the conditions that caused real failures: a programmable supply produces brownouts at controlled points during a flash write, relays open sensor lines mid-operation, and a CAN injector floods the bus. Every commit runs the full suite and produces a signed report, so the CRA technical file is a build artefact rather than a document someone assembles under deadline pressure.',
           'بستر می‌تواند شرایطی را تزریق کند که خرابی‌های واقعی را ساختند: یک منبع تغذیهٔ قابل برنامه‌ریزی در نقاط کنترل‌شده حین نوشتن فلش افت ولتاژ تولید می‌کند، رله‌ها خطوط سنسور را وسط کار باز می‌کنند و یک تزریق‌کنندهٔ CAN باس را اشباع می‌کند. هر کامیت مجموعهٔ کامل را اجرا می‌کند و گزارش امضاشده تولید می‌کند، پس پروندهٔ فنی CRA یک خروجی بیلد است نه سندی که کسی زیر فشار ضرب‌الاجل سرهم می‌کند.'),
   development=('The rig itself became a source of false failures: a relay contact degraded after about 40,000 cycles and produced intermittent test errors that looked like firmware bugs. Adding self-test of the rig before each run, and tracking relay cycle counts as a maintenance item, restored trust. A flaky test rig is worse than no rig because it trains people to ignore red builds.',
                'خود بستر به منبع خرابی‌های کاذب تبدیل شد: یک کنتاکت رله پس از حدود ۴۰ هزار سیکل افت کرد و خطاهای تست متناوبی تولید کرد که شبیه باگ فرم‌ویر بودند. افزودن خودآزمایی بستر پیش از هر اجرا و ردیابی شمارش سیکل رله به‌عنوان یک قلم نگهداری، اعتماد را بازگرداند. بستر تست ناپایدار از نبود بستر بدتر است چون به آدم‌ها یاد می‌دهد بیلد قرمز را نادیده بگیرند.'),
   learned=('Test infrastructure needs its own maintenance schedule and its own self-test, which I had not budgeted for. The broader point is that we tested what was easy to test and shipped bugs in what was not; the two field failures were both in the 310 cases nobody exercised. Automating the tedious cases is where the defects actually were.',
            'زیرساخت تست به برنامهٔ نگهداری و خودآزمایی خودش نیاز دارد، که برایش بودجه نگرفته بودم. نکتهٔ گسترده‌تر این است که ما آنچه تستش آسان بود را تست می‌کردیم و در آنچه نبود باگ منتشر می‌کردیم؛ هر دو خرابی میدانی در همان ۳۱۰ موردی بودند که کسی اجرایشان نمی‌کرد. خودکارسازی موارد خسته‌کننده، جایی است که عیب‌ها واقعاً آنجا بودند.')),

 'modbuslib': dict(
   role=('Open source maintainer', 'نگهدارندهٔ متن‌باز'),
   arch="""application                library                  transport
───────────                ───────                  ─────────
        ┌──────────────────────────────┐
        │ modbus_read_holding(...)      │
        │ no malloc, no globals         │
        └───────────────┬──────────────┘
                        ▼
        ┌──────────────────────────────┐
        │ protocol state machine        │
        │ pure, testable, no I/O        │
        └───────────────┬──────────────┘
                        ▼
        ┌──────────────────────────────┐
        │ transport callbacks (user)    │──► UART / TCP
        │ read() write() now()          │    / RS-485
        └──────────────────────────────┘

        fuzzed against 40 M malformed frames
        MISRA-checked · SBOM published per release""",
   challenge=('Every embedded project reimplemented Modbus badly, and two shipped products had exploitable buffer handling in their frame parsers. Existing libraries either allocated dynamically — unacceptable on the target MCUs — or came with licences the legal team would not approve for a commercial product.',
              'هر پروژهٔ نهفته‌ای Modbus را بد از نو پیاده می‌کرد و دو محصول منتشرشده در تجزیه‌کنندهٔ فریمشان مدیریت بافر قابل بهره‌برداری داشتند. کتابخانه‌های موجود یا پویا تخصیص حافظه می‌دادند — که روی میکروکنترلرهای هدف غیرقابل قبول است — یا مجوزهایی داشتند که تیم حقوقی برای محصول تجاری تأییدشان نمی‌کرد.'),
   research=('Three existing libraries were audited before deciding to write another one, which is the right order and is usually skipped. Two allocated; the third was clean but GPL, which for a linked firmware component meant a licence conversation nobody wanted. Writing a permissively licensed, allocation-free implementation was justified on that basis rather than on not-invented-here.',
             'سه کتابخانهٔ موجود پیش از تصمیم به نوشتن یکی دیگر ممیزی شدند، که ترتیب درستی است و معمولاً از قلم می‌افتد. دو تا تخصیص حافظه می‌دادند؛ سومی تمیز بود اما GPL، که برای یک جزء فرم‌ویرِ لینک‌شده یعنی گفتگوی مجوزی که کسی نمی‌خواست. نوشتن پیاده‌سازی بدون‌تخصیص با مجوز آزادانه بر همین اساس توجیه شد نه بر اساس اینکه اینجا اختراع نشده.'),
   design=('The protocol state machine is pure and does no I/O; the user supplies read, write and clock callbacks. That makes the entire library testable on a host with no hardware and fuzzable at high throughput. All buffers are caller-provided with explicit lengths, so the library cannot overflow anything it was not given. The API is deliberately small — fourteen functions — because a Modbus library that also does device discovery is two libraries.',
           'ماشین وضعیت پروتکل خالص است و هیچ ورودی/خروجی انجام نمی‌دهد؛ کاربر فراخوان‌های خواندن، نوشتن و ساعت را تأمین می‌کند. این کار کل کتابخانه را روی میزبان بدون سخت‌افزار قابل تست و با توان بالا قابل فاز کردن می‌سازد. همهٔ بافرها با طول صریح از سوی فراخوان‌کننده تأمین می‌شوند، پس کتابخانه نمی‌تواند چیزی را که به آن داده نشده سرریز کند. API عمداً کوچک است — چهارده تابع — چون کتابخانهٔ Modbusی که کشف دستگاه هم بکند دو کتابخانه است.'),
   development=('Fuzzing found seven parsing bugs in the first week, three of which existed in the reference implementation the code had been checked against. Continuous fuzzing in CI has since caught two regressions. Publishing an SBOM and a security policy per release was added when the CRA drafts made it clear downstream users would need it for their own conformity.',
                'فازینگ در هفتهٔ اول هفت باگ تجزیه پیدا کرد که سه‌تایشان در پیاده‌سازی مرجعی وجود داشتند که کد در برابرش بررسی شده بود. فازینگ پیوسته در CI از آن زمان دو پس‌رفت را گرفته. انتشار SBOM و سیاست امنیتی به‌ازای هر نسخه وقتی اضافه شد که پیش‌نویس‌های CRA روشن کردند کاربران پایین‌دست برای انطباق خودشان به آن نیاز دارند.'),
   learned=('Auditing the alternatives before writing a replacement kept the decision honest, and I would still recommend that discipline even though the outcome here was to build. Fuzzing a protocol parser is the highest-return testing I know of — seven real bugs in a week, including some in code widely trusted. Keeping the API small is what has kept maintenance sustainable.',
            'ممیزی گزینه‌های موجود پیش از نوشتن جایگزین، تصمیم را صادق نگه داشت و همچنان همان انضباط را توصیه می‌کنم حتی با اینکه نتیجه اینجا ساختن بود. فاز کردن تجزیه‌کنندهٔ پروتکل پربازده‌ترین تستی است که می‌شناسم — هفت باگ واقعی در یک هفته، از جمله برخی در کدی که به‌طور گسترده به آن اعتماد می‌شود. کوچک نگه‌داشتن API چیزی است که نگهداری را پایدار نگه داشته.')),

 'docsascode': dict(
   role=('Documentation and tooling engineer', 'مهندس مستندسازی و ابزار'),
   arch="""source of truth          generation               output
───────────────          ──────────               ──────
code + comments ─┐
                 │  ┌────────────────────┐
OpenAPI spec ────┼─►│ CI docs build      │
                 │  │ (fails on drift)   │
Mermaid .mmd ────┤  └─────────┬──────────┘
                 │            ▼
LaTeX sources ───┘  ┌────────────────────┐
                    │ rendered diagrams  │──► web docs
                    │ API reference      │──► PDF datasheet
                    │ datasheet PDF      │──► release notes
                    └────────────────────┘
                    docs versioned with the
                    commit they describe""",
   challenge=('Hardware datasheets were maintained in Word and were, on inspection, wrong for three of eight products — pin assignments had changed in firmware and nobody updated the document. API documentation was written by hand and drifted from the implementation within weeks of each release. Support was fielding questions caused by their own documentation.',
              'دیتاشیت‌های سخت‌افزار در Word نگهداری می‌شدند و پس از بررسی، برای سه محصول از هشت محصول غلط بودند — تخصیص پین‌ها در فرم‌ویر عوض شده بود و کسی سند را به‌روز نکرده بود. مستندات API دستی نوشته می‌شد و ظرف چند هفته پس از هر انتشار از پیاده‌سازی فاصله می‌گرفت. پشتیبانی به پرسش‌هایی پاسخ می‌داد که مستندات خودشان ایجاد کرده بود.'),
   research=('A documentation platform with a WYSIWYG editor would have been easier to adopt and was what stakeholders asked for. It was rejected because it does not solve drift: the problem was never authoring friction, it was that documents and code live in different places and diverge. Docs-as-code with a CI gate makes divergence a build failure, which is the only mechanism that has ever worked in my experience.',
             'یک پلتفرم مستندسازی با ویرایشگر دیداری پذیرشش آسان‌تر بود و همانی بود که ذی‌نفعان می‌خواستند. رد شد چون انحراف را حل نمی‌کند: مسئله هرگز اصطکاک نوشتن نبود، این بود که سند و کد در جاهای متفاوتی زندگی می‌کنند و واگرا می‌شوند. مستندات-به‌عنوان-کد با یک دروازهٔ CI انحراف را به شکست بیلد تبدیل می‌کند، که تنها مکانیزمی است که در تجربهٔ من تا به حال کار کرده.'),
   design=('Pin tables and register maps are generated from the same headers the firmware compiles against, so they cannot disagree. Architecture diagrams are Mermaid files in the repository, reviewed in pull requests like code. Datasheets are LaTeX, built in CI, and the build fails if a generated table differs from the committed one — which is what actually prevents drift rather than merely detecting it.',
           'جدول‌های پین و نقشهٔ رجیستر از همان هدرهایی تولید می‌شوند که فرم‌ویر با آن‌ها کامپایل می‌شود، پس نمی‌توانند اختلاف داشته باشند. نمودارهای معماری فایل‌های Mermaid در مخزن‌اند و مثل کد در پول‌ریکوئست‌ها بازبینی می‌شوند. دیتاشیت‌ها LaTeX هستند، در CI ساخته می‌شوند و اگر یک جدول تولیدشده با نسخهٔ کامیت‌شده فرق کند بیلد شکست می‌خورد — و همین است که واقعاً از انحراف جلوگیری می‌کند نه صرفاً تشخیصش.'),
   development=('Adoption stalled because hardware engineers were not comfortable with Git. Rather than mandate it, a browser-based editing path that opens a pull request behind the scenes was added, and adoption went from two contributors to eleven. The workflow purity was worth less than the participation.',
                'پذیرش متوقف شد چون مهندسان سخت‌افزار با Git راحت نبودند. به‌جای اجبار، یک مسیر ویرایش مبتنی بر مرورگر اضافه شد که پشت‌صحنه یک پول‌ریکوئست باز می‌کند، و مشارکت از دو نفر به یازده نفر رسید. خلوص گردش‌کار کمتر از مشارکت ارزش داشت.'),
   learned=('Generating documentation from the source of truth is the only way I have seen that keeps it correct; review discipline alone always decays. The adoption lesson was more useful though: a workflow that excludes the people who hold the knowledge produces accurate documentation about the wrong things.',
            'تولید مستندات از منبع حقیقت تنها راهی است که دیده‌ام درستش نگه می‌دارد؛ انضباط بازبینی به‌تنهایی همیشه می‌پوسد. اما درس پذیرش مفیدتر بود: گردش‌کاری که آدم‌های دارندهٔ دانش را کنار می‌گذارد، مستندات دقیقی دربارهٔ چیزهای اشتباه تولید می‌کند.')),

 'costcut': dict(
   role=('Platform and FinOps engineer', 'مهندس پلتفرم و FinOps'),
   arch="""provision time           runtime                  review
──────────────           ───────                  ──────
terraform plan ─┐
                │  ┌────────────────────┐
                └─►│ policy as code     │  cost estimate
                   │ (OPA)              │  in the PR
                   └─────────┬──────────┘
                             │ blocks if
                             │ > threshold
                             ▼
                   ┌────────────────────┐
                   │ deployed resources │
                   │ tagged: team, env, │
                   │ service            │
                   └─────────┬──────────┘
                             ▼
                   ┌────────────────────┐   ┌──────────┐
                   │ per-team showback  │──►│ monthly  │
                   │ + idle detection   │   │ review   │
                   └────────────────────┘   └──────────┘""",
   challenge=('Cloud spend had grown 40% year on year with no corresponding growth in usage, and nobody could attribute cost to a team or a feature. Two previous cost-reduction efforts had cut spend for a quarter, after which it climbed back. The finance team wanted a headcount-style budget; engineering wanted no constraints at all.',
              'هزینهٔ ابری سالانه ۴۰ درصد رشد کرده بود بدون رشد متناظر در استفاده، و کسی نمی‌توانست هزینه را به یک تیم یا یک قابلیت نسبت دهد. دو تلاش قبلی کاهش هزینه یک فصل هزینه را کم کرده بودند و بعد دوباره بالا رفته بود. تیم مالی بودجهٔ سبک-نیروی-انسانی می‌خواست؛ مهندسی اصلاً محدودیتی نمی‌خواست.'),
   research=('The previous efforts had both been one-off audits: find waste, delete it, declare victory. They failed because nothing changed the behaviour that created the waste. Moving the cost signal to provisioning time — an estimate in the pull request, before the resource exists — was the structural change, based on the observation that engineers respond to feedback at the moment of the decision and ignore a monthly report.',
             'هر دو تلاش قبلی ممیزی یک‌باره بودند: اتلاف را پیدا کن، حذفش کن، اعلام پیروزی. شکست خوردند چون هیچ‌چیز رفتاری را که اتلاف را می‌ساخت تغییر نداد. انتقال سیگنال هزینه به زمان تخصیص منابع — یک برآورد در پول‌ریکوئست، پیش از وجود منبع — تغییر ساختاری بود، بر پایهٔ این مشاهده که مهندسان به بازخورد در لحظهٔ تصمیم پاسخ می‌دهند و گزارش ماهانه را نادیده می‌گیرند.'),
   design=('Every Terraform plan produces a cost delta in the pull request, and changes above a threshold need explicit approval rather than being blocked outright — a hard block would have been routed around within a month. Mandatory tagging is enforced at provisioning, because untagged resources are exactly the ones that become unattributable and immortal. Showback per team, not chargeback, to avoid the gaming that internal billing produces.',
           'هر برنامهٔ Terraform یک دلتای هزینه در پول‌ریکوئست تولید می‌کند و تغییرات بالای آستانه به‌جای مسدودشدن کامل، تأیید صریح می‌خواهند — یک مسدودسازی سخت ظرف یک ماه دور زده می‌شد. برچسب‌گذاری اجباری هنگام تخصیص اعمال می‌شود، چون منابع بدون برچسب دقیقاً همان‌هایی هستند که غیرقابل انتساب و جاودانه می‌شوند. نمایش هزینه به‌ازای هر تیم، نه شارژ داخلی، برای اجتناب از بازی‌ای که صورت‌حساب داخلی می‌سازد.'),
   development=('The largest single saving was not an optimisation at all: a development environment cloned from production had been running at full scale for fourteen months, costing about €9,000 a month, because the engineer who created it had left and it had no owner tag. Idle detection now flags any resource with no traffic for 14 days.',
                'بزرگ‌ترین صرفه‌جویی واحد اصلاً یک بهینه‌سازی نبود: یک محیط توسعه که از تولید کلون شده بود چهارده ماه در مقیاس کامل کار می‌کرد و ماهانه حدود ۹ هزار یورو هزینه داشت، چون مهندسی که ساخته بودش رفته بود و برچسب مالک نداشت. تشخیص بیکاری حالا هر منبعی را که ۱۴ روز ترافیک نداشته علامت می‌زند.'),
   learned=('Cost is a design-time property, not an operations problem — the two previous audit-based attempts failed for exactly the reason this one worked. Showback rather than chargeback avoided the political fight I expected. And the biggest waste is almost always an orphaned resource rather than an inefficient one, which is a tagging problem, not an engineering one.',
            'هزینه یک ویژگی زمان-طراحی است نه مسئلهٔ عملیات — دو تلاش قبلی مبتنی بر ممیزی دقیقاً به همان دلیلی شکست خوردند که این یکی موفق شد. نمایش هزینه به‌جای شارژ داخلی از دعوای سیاسی‌ای که انتظارش را داشتم اجتناب کرد. و بزرگ‌ترین اتلاف تقریباً همیشه یک منبع بی‌صاحب است نه یک منبع ناکارآمد، که مسئلهٔ برچسب‌گذاری است نه مهندسی.')),

 'compliance': dict(
   role=('Compliance and systems engineer', 'مهندس انطباق و سامانه'),
   arch="""product evidence         assessment               outcome
────────────────         ──────────               ───────
threat model ─┐
              │  ┌────────────────────┐
SBOM ─────────┼─►│ gap analysis vs    │
              │  │ CRA Annex I        │
test reports ─┤  └─────────┬──────────┘
              │            ▼
vuln process ─┘  ┌────────────────────┐
                 │ remediation plan   │
                 │ owner + date each  │
                 └─────────┬──────────┘
                           ▼
                 ┌────────────────────┐
                 │ technical file     │──► notified body
                 │ + DoC              │──► CE marking
                 └─────────┬──────────┘
                           ▼
                 ┌────────────────────┐
                 │ 24 h CVE reporting │  ongoing
                 │ rota + runbook     │  obligation
                 └────────────────────┘""",
   challenge=('A hardware product had to reach Cyber Resilience Act conformity before the September 2026 reporting milestone, with no prior cybersecurity documentation and a team that had only done CE and EMC before. A failed first assessment would have meant a second notified-body cycle and roughly four months of delay against a committed launch.',
              'یک محصول سخت‌افزاری باید پیش از نقطهٔ عطف گزارش‌دهی سپتامبر ۲۰۲۶ به انطباق قانون تاب‌آوری سایبری می‌رسید، بدون هیچ مستندات امنیت سایبری قبلی و با تیمی که تا آن زمان فقط CE و EMC انجام داده بود. رد شدن در ارزیابی اول یعنی یک چرخهٔ دوم نهاد اعلام‌شده و حدود چهار ماه تأخیر نسبت به عرضهٔ تعهدشده.'),
   research=('Consultants quoted the work as a documentation exercise to be done at the end. Reading Annex I made it clear that several requirements — secure update, no known exploitable vulnerabilities at release, attack surface minimisation — are product properties that cannot be documented into existence afterwards. The plan was restructured to treat conformity as a design constraint from the start, which was unpopular and correct.',
             'مشاوران کار را به‌عنوان یک تمرین مستندسازی برای انجام در پایان قیمت‌گذاری کردند. خواندن پیوست یک روشن کرد که چند الزام — به‌روزرسانی امن، نبود آسیب‌پذیری بهره‌برداری‌شدنی شناخته‌شده هنگام انتشار، کمینه‌سازی سطح حمله — ویژگی‌های محصول‌اند که نمی‌توان بعداً با مستندسازی به وجودشان آورد. برنامه بازساختاردهی شد تا انطباق از ابتدا یک محدودیت طراحی باشد، که نامحبوب و درست بود.'),
   design=('Each Annex I requirement was mapped to a specific piece of evidence with a named owner and a date, and anything without evidence was treated as an open engineering task rather than a writing task. The vulnerability-handling process was designed as an operational rota with a runbook, because the 24-hour reporting obligation is a commitment about people being available, not a feature that can be built.',
           'هر الزام پیوست یک به قطعهٔ مشخصی از شواهد با مالک نام‌برده و تاریخ نگاشت شد، و هرچه شواهد نداشت به‌جای یک وظیفهٔ نوشتاری، یک کار مهندسی باز تلقی شد. فرایند رسیدگی به آسیب‌پذیری به‌صورت یک شیفت عملیاتی با دستورالعمل اجرایی طراحی شد، چون تعهد گزارش‌دهی ۲۴ساعته تعهدی دربارهٔ در دسترس بودن آدم‌هاست، نه قابلیتی که ساخته شود.'),
   development=('The gap analysis found that the product shipped with a debug UART enabled and a documented default password, both of which are outright disqualifying. Neither was a surprise to the firmware team; both had been on a backlog for two years. Conformity work is often less about discovering unknown problems than about finally forcing known ones to be fixed.',
                'تحلیل شکاف نشان داد محصول با یک UART اشکال‌زدایی فعال و یک رمز عبور پیش‌فرض مستندشده عرضه می‌شود، که هر دو مستقیماً ردکننده‌اند. هیچ‌کدام برای تیم فرم‌ویر غافلگیرکننده نبود؛ هر دو دو سال در بک‌لاگ بودند. کار انطباق اغلب کمتر دربارهٔ کشف مسائل ناشناخته است و بیشتر دربارهٔ وادار کردن نهایی به رفع مسائل شناخته‌شده.'),
   learned=('Treating conformity as a design constraint rather than a documentation phase is what produced a first-time pass; the consultants\' framing would have failed the assessment. The other honest observation is that most of what we fixed was already known and deprioritised — a regulatory deadline turned out to be the most effective backlog-grooming tool the team had ever had.',
            'برخورد با انطباق به‌عنوان محدودیت طراحی به‌جای فاز مستندسازی، همان چیزی بود که قبولی بار اول را ساخت؛ قاب‌بندی مشاوران در ارزیابی رد می‌شد. مشاهدهٔ صادقانهٔ دیگر این است که بیشتر آنچه رفع کردیم از قبل شناخته‌شده و کم‌اولویت شده بود — یک ضرب‌الاجل مقرراتی مؤثرترین ابزار مرتب‌سازی بک‌لاگی از آب درآمد که تیم تا آن زمان داشت.')),
}
