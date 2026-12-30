# -*- coding: utf-8 -*-
"""
Generate the 50-project catalogue (10 per domain, five domains) in both languages.

Every project is a REALISTIC TEMPLATE, not a claim: the shapes, metrics and
case-study beats are drawn from what Salar's six technical documents say he
can do. Replace the numbers with real ones before publishing.

Run:  python3 scripts/gen_projects.py
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Each project owns a bespoke SVG cover keyed 'cover-<id>' — see gen_covers.py.
# (An earlier version rotated six stock renders here; unrelated projects then
# looked identical, which is worse than no image at all.)

# ─────────────────────────────────────────────────────────── the catalogue
# (id, cover_idx, year, category_key, EN..., FA...)
P = [
    # ══════════════════════ HARDWARE & CONTROL (10)
    dict(id='kiln', y='2026', cat='hw', img=0,
         en=('RISC-V Thermal Controller',
             'An eight-zone kiln controller built on an RVA23 RISC-V core — royalty-free silicon, ±0.4 °C hold, and a certifiable safety path.',
             [('±0.4°C', 'Zone accuracy'), ('RVA23', 'RISC-V profile'), ('−31%', 'Energy per firing')],
             ['RISC-V', 'RVA23', 'Zephyr', 'PID', 'Modbus', 'Altium']),
         fa=('کنترلر حرارتی RISC-V',
             'کنترلر کورهٔ هشت‌ناحیه‌ای روی هستهٔ RISC-V با پروفایل RVA23 — سیلیکون بدون حق‌امتیاز، دقت ±۰٫۴ درجه و مسیر ایمنی قابل گواهی.',
             [('±۰٫۴°C', 'دقت ناحیه'), ('RVA23', 'پروفایل RISC-V'), ('−۳۱٪', 'انرژی هر پخت')],
             ['RISC-V', 'RVA23', 'Zephyr', 'PID', 'Modbus', 'Altium'])),
    dict(id='vibe', y='2026', cat='hw', img=1,
         en=('Energy-Harvesting Vibration Node',
             'A batteryless condition-monitoring sensor powered entirely by the machine it watches, running TinyML on harvested microwatts.',
             [('0', 'Batteries'), ('180 µW', 'Harvested budget'), ('340', 'Nodes deployed')],
             ['Energy Harvesting', 'TinyML', 'MSP430', 'LoRa', 'FFT']),
         fa=('نود ارتعاش با برداشت انرژی',
             'سنسور پایش وضعیت بدون باتری که کاملاً از انرژی همان ماشینی که پایش می‌کند تغذیه می‌شود و TinyML را روی میکرووات‌های برداشت‌شده اجرا می‌کند.',
             [('۰', 'باتری'), ('۱۸۰ µW', 'بودجهٔ برداشت'), ('۳۴۰', 'نود مستقر')],
             ['برداشت انرژی', 'TinyML', 'MSP430', 'LoRa', 'FFT'])),
    dict(id='bottling', y='2026', cat='hw', img=2,
         en=('TSN Line Retrofit',
             'A 1990s bottling line migrated to Time-Sensitive Networking — deterministic Ethernet replacing four incompatible fieldbuses.',
             [('<1 ms', 'Cycle jitter'), ('4→1', 'Fieldbuses unified'), ('+22%', 'Throughput')],
             ['TSN', 'IEEE 802.1', 'Siemens S7', 'PROFINET', 'OPC UA']),
         fa=('بازسازی خط با TSN',
             'خط بطری‌پرکنی دههٔ ۹۰ به شبکهٔ حساس به زمان (TSN) مهاجرت کرد — اترنت قطعی جایگزین چهار فیلدباس ناسازگار شد.',
             [('<۱ms', 'جیتر سیکل'), ('۴ به ۱', 'یکپارچگی فیلدباس'), ('+۲۲٪', 'ظرفیت تولید')],
             ['TSN', 'IEEE 802.1', 'Siemens S7', 'PROFINET', 'OPC UA'])),
    dict(id='safeguard', y='2026', cat='hw', img=3,
         en=('SIL-2 Press Interlock',
             'A redundant emergency-stop chain for a hydraulic press, documented to survive both functional-safety and Cyber Resilience Act audits.',
             [('SIL 2', 'Safety level'), ('<18 ms', 'Stop response'), ('CRA', 'Audit ready')],
             ['Safety PLC', 'IEC 61508', 'IEC 62443', 'Redundancy', 'CRA']),
         fa=('اینترلاک ایمنی پرس SIL-2',
             'زنجیرهٔ توقف اضطراری افزونه برای پرس هیدرولیک، مستندشده برای عبور هم‌زمان از ممیزی ایمنی عملکردی و قانون تاب‌آوری سایبری اروپا.',
             [('SIL 2', 'سطح ایمنی'), ('<۱۸ms', 'زمان توقف'), ('CRA', 'آمادهٔ ممیزی')],
             ['Safety PLC', 'IEC 61508', 'IEC 62443', 'افزونگی', 'CRA'])),
    dict(id='gateway', y='2026', cat='hw', img=4,
         en=('CRA-Compliant Edge Gateway',
             'A Linux gateway bridging legacy Modbus and CAN to MQTT, shipped with secure boot, a signed SBOM and 24-hour vulnerability reporting.',
             [('SBOM', 'SPDX signed'), ('40k', 'Tags/second'), ('24 hr', 'CVE reporting')],
             ['Embedded Linux', 'Secure Boot', 'SBOM/SPDX', 'MQTT', 'Modbus', 'CAN']),
         fa=('گیت‌وی لبه منطبق بر CRA',
             'گیت‌وی لینوکسی که Modbus و CAN قدیمی را به MQTT پل می‌زند، با راه‌اندازی امن، SBOM امضاشده و گزارش‌دهی ۲۴ساعتهٔ آسیب‌پذیری.',
             [('SBOM', 'امضاشده SPDX'), ('۴۰ هزار', 'تگ در ثانیه'), ('۲۴ ساعت', 'گزارش CVE')],
             ['لینوکس نهفته', 'راه‌اندازی امن', 'SBOM/SPDX', 'MQTT', 'Modbus', 'CAN'])),
    dict(id='smartmeter', y='2026', cat='hw', img=5,
         en=('Post-Quantum Smart Meter',
             'A revenue-grade three-phase meter whose identity is anchored in an OpenTitan secure element running lattice-based cryptography.',
             [('ML-DSA', 'Post-quantum'), ('±0.5%', 'Class accuracy'), ('OpenTitan', 'Root of trust')],
             ['Post-Quantum', 'OpenTitan', 'RISC-V', 'ML-KEM', 'Metrology']),
         fa=('کنتور هوشمند پساکوانتومی',
             'کنتور سه‌فاز با کلاس اندازه‌گیری تجاری که هویتش در المان امن مبتنی بر OpenTitan با رمزنگاری مشبکه‌ای لنگر انداخته است.',
             [('ML-DSA', 'پساکوانتومی'), ('±۰٫۵٪', 'کلاس دقت'), ('OpenTitan', 'ریشهٔ اعتماد')],
             ['پساکوانتومی', 'OpenTitan', 'RISC-V', 'ML-KEM', 'اندازه‌شناسی'])),
    dict(id='agrimesh', y='2026', cat='hw', img=0,
         en=('Direct-to-Satellite Sensor Mesh',
             'A LoRa mesh across 400 hectares that falls back to direct-to-satellite NTN uplink where no terrestrial gateway can reach.',
             [('400 ha', 'Coverage'), ('NTN', 'Satellite fallback'), ('−38%', 'Water usage')],
             ['LoRaWAN', 'NTN Satellite', 'ESP32', 'Mesh Routing', 'Solar']),
         fa=('شبکهٔ مش سنسور با اتصال ماهواره‌ای',
             'شبکهٔ مش LoRa روی ۴۰۰ هکتار که هرجا گیت‌وی زمینی نرسد، به آپلینک مستقیم ماهواره‌ای NTN سوییچ می‌کند.',
             [('۴۰۰ هکتار', 'پوشش'), ('NTN', 'پشتیبان ماهواره‌ای'), ('−۳۸٪', 'مصرف آب')],
             ['LoRaWAN', 'ماهوارهٔ NTN', 'ESP32', 'مسیریابی مش', 'خورشیدی'])),
    dict(id='motorctl', y='2026', cat='hw', img=1,
         en=('Physical-AI Motor Controller',
             'A field-oriented drive that learns each motor\'s signature on-device, adapting its control loop instead of shipping data to a server.',
             [('20 kHz', 'PWM frequency'), ('96%', 'Peak efficiency'), ('On-device', 'Adaptation')],
             ['Physical AI', 'FOC', 'RISC-V', 'TinyML', 'CAN FD']),
         fa=('کنترلر موتور با هوش فیزیکی',
             'درایو کنترل میدان‌گرا که امضای هر موتور را روی خودِ دستگاه یاد می‌گیرد و حلقهٔ کنترلش را تطبیق می‌دهد، بدون فرستادن داده به سرور.',
             [('۲۰ kHz', 'فرکانس PWM'), ('۹۶٪', 'راندمان اوج'), ('روی دستگاه', 'تطبیق')],
             ['هوش فیزیکی', 'FOC', 'RISC-V', 'TinyML', 'CAN FD'])),
    dict(id='coldchain', y='2026', cat='hw', img=2,
         en=('Digital Product Passport Logger',
             'A pharmaceutical transport logger that writes an immutable custody record straight into the EU Digital Product Passport.',
             [('DPP', 'EU compliant'), ('90 days', 'Log capacity'), ('GxP', 'Validated')],
             ['Digital Product Passport', 'Secure Storage', 'NFC', 'GxP', 'Ultra-Low Power']),
         fa=('دیتالاگر گذرنامهٔ دیجیتال محصول',
             'لاگر حمل دارو که سابقهٔ زنجیرهٔ نگهداری را به‌صورت تغییرناپذیر مستقیماً در گذرنامهٔ دیجیتال محصول اتحادیهٔ اروپا ثبت می‌کند.',
             [('DPP', 'منطبق با اروپا'), ('۹۰ روز', 'ظرفیت ثبت'), ('GxP', 'اعتبارسنجی‌شده')],
             ['گذرنامهٔ دیجیتال', 'ذخیرهٔ امن', 'NFC', 'GxP', 'کم‌مصرف'])),
    dict(id='hmipanel', y='2026', cat='hw', img=3,
         en=('VLM-Assisted Operator Panel',
             'A touch HMI where the operator can simply ask what is wrong — a small vision-language model reads the machine state and answers on-panel.',
             [('On-panel', 'No cloud'), ('−54%', 'Operator errors'), ('12', 'Machines covered')],
             ['Edge VLM', 'HMI Design', 'Jetson', 'PROFINET', 'UX Research']),
         fa=('پنل اپراتور با کمک مدل زبانی-بینایی',
             'پنل لمسی که اپراتور می‌تواند صرفاً بپرسد «مشکل چیست» — یک مدل کوچک زبانی-بینایی وضعیت ماشین را می‌خواند و روی همان پنل پاسخ می‌دهد.',
             [('روی پنل', 'بدون ابر'), ('−۵۴٪', 'خطای اپراتور'), ('۱۲', 'ماشین تحت پوشش')],
             ['VLM لبه', 'طراحی HMI', 'Jetson', 'PROFINET', 'پژوهش کاربر'])),

    # ══════════════════════ SOFTWARE & PLATFORMS (10)
    dict(id='fleetops', y='2026', cat='sw', img=4, wide=True,
         en=('Physical-AI Fleet Platform',
             'A real-time platform for 12,000 industrial devices that decide locally and report intent — the octopus model, not a central brain.',
             [('12k', 'Autonomous devices'), ('<90 ms', 'End-to-end latency'), ('99.98%', 'Uptime')],
             ['Next.js', 'WebGPU', 'WebSockets', 'Go', 'TimescaleDB', 'Kubernetes']),
         fa=('پلتفرم ناوگان هوش فیزیکی',
             'پلتفرم بلادرنگ برای ۱۲٬۰۰۰ دستگاه صنعتی که محلی تصمیم می‌گیرند و قصدشان را گزارش می‌کنند — مدل اختاپوسی، نه مغز مرکزی.',
             [('۱۲ هزار', 'دستگاه خودمختار'), ('<۹۰ms', 'تأخیر سرتاسری'), ('۹۹٫۹۸٪', 'پایداری')],
             ['Next.js', 'WebGPU', 'WebSocket', 'Go', 'TimescaleDB', 'Kubernetes'])),
    dict(id='calibrator', y='2026', cat='sw', img=5,
         en=('Rust Calibration Suite',
             'A Tauri desktop tool that walks a technician through board calibration over serial and signs each result into the compliance record.',
             [('40→6 min', 'Per board'), ('4.2 MB', 'Installer size'), ('Signed', 'Audit trail')],
             ['Tauri', 'Rust', 'Serial/RS-232', 'Code Signing', 'React']),
         fa=('مجموعهٔ کالیبراسیون Rust',
             'ابزار دسکتاپ Tauri که تکنسین را گام‌به‌گام در کالیبراسیون برد از طریق سریال می‌برد و هر نتیجه را امضاشده در سابقهٔ انطباق ثبت می‌کند.',
             [('۴۰ به ۶ دقیقه', 'هر برد'), ('۴٫۲ مگابایت', 'حجم نصاب'), ('امضاشده', 'ردِ ممیزی')],
             ['Tauri', 'Rust', 'سریال RS-232', 'امضای کد', 'React'])),
    dict(id='fieldapp', y='2026', cat='sw', img=0,
         en=('Matter Commissioning App',
             'An offline-first mobile app that commissions devices over Matter and Thread in the field, then reconciles when signal returns.',
             [('Matter 1.4', 'Certified'), ('Thread', 'Mesh onboarding'), ('8k', 'Field installs')],
             ['Flutter', 'Matter', 'Thread', 'BLE', 'SQLite']),
         fa=('اپلیکیشن راه‌اندازی Matter',
             'اپ موبایل آفلاین‌محور که دستگاه‌ها را در میدان روی Matter و Thread راه‌اندازی می‌کند و با بازگشت آنتن هماهنگ می‌شود.',
             [('Matter 1.4', 'گواهی‌شده'), ('Thread', 'راه‌اندازی مش'), ('۸ هزار', 'نصب میدانی')],
             ['Flutter', 'Matter', 'Thread', 'BLE', 'SQLite'])),
    dict(id='twin', y='2026', cat='sw', img=1,
         en=('Vision-Language-Action Twin',
             'A digital twin an engineer can instruct in plain language — the VLA model translates intent into a rehearsed, verifiable robot programme.',
             [('Plain language', 'Programming'), ('60 fps', 'With live data'), ('−70%', 'Changeover time')],
             ['VLA Models', 'Unity', 'OPC UA', 'Digital Twin', 'Jetson Thor']),
         fa=('همزاد دیجیتال بینایی-زبان-کنش',
             'همزاد دیجیتالی که مهندس می‌تواند با زبان طبیعی به آن دستور بدهد — مدل VLA قصد را به برنامهٔ رباتیک تمرین‌شده و قابل تأیید ترجمه می‌کند.',
             [('زبان طبیعی', 'برنامه‌نویسی'), ('۶۰ فریم', 'با دادهٔ زنده'), ('−۷۰٪', 'زمان تعویض خط')],
             ['مدل VLA', 'Unity', 'OPC UA', 'همزاد دیجیتال', 'Jetson Thor'])),
    dict(id='mescore', y='2026', cat='sw', img=2,
         en=('MES Core Services',
             'The service layer behind a manufacturing execution system, with per-batch traceability that feeds directly into product passports.',
             [('2.1M', 'Events/day'), ('9', 'Bounded services'), ('45×', 'Deploy frequency')],
             ['NestJS', 'TypeScript', 'Kafka', 'PostgreSQL', 'gRPC', 'DPP']),
         fa=('سرویس‌های هستهٔ MES',
             'لایهٔ سرویس پشت سیستم اجرای تولید، با ردیابی هر بچ که مستقیماً به گذرنامهٔ دیجیتال محصول خوراک می‌دهد.',
             [('۲٫۱ میلیون', 'رویداد در روز'), ('۹', 'سرویس مرزبندی‌شده'), ('۴۵×', 'تناوب استقرار')],
             ['NestJS', 'TypeScript', 'Kafka', 'PostgreSQL', 'gRPC', 'DPP'])),
    dict(id='cliforge', y='2026', cat='sw', img=3,
         en=('CRA Release Pipeline',
             'A Go CLI that builds, signs, generates an SPDX bill of materials and publishes firmware — everything the Cyber Resilience Act asks for, in one command.',
             [('1 cmd', 'Full release'), ('SPDX', 'SBOM generated'), ('12 s', 'Sign & publish')],
             ['Go', 'SBOM/SPDX', 'Sigstore', 'OTA', 'GitHub Actions']),
         fa=('خط لولهٔ انتشار منطبق بر CRA',
             'ابزار خط فرمان Go که فرم‌ویر را می‌سازد، امضا می‌کند، فهرست اجزای SPDX تولید می‌کند و منتشر می‌کند — هرچه قانون CRA می‌خواهد، در یک دستور.',
             [('۱ دستور', 'انتشار کامل'), ('SPDX', 'تولید SBOM'), ('۱۲ ثانیه', 'امضا و انتشار')],
             ['Go', 'SBOM/SPDX', 'Sigstore', 'OTA', 'GitHub Actions'])),
    dict(id='arservice', y='2026', cat='sw', img=4,
         en=('VLM Service Assistant',
             'An AR app where the technician points a phone at a machine and asks a question — the model reads the panel and overlays the answer.',
             [('−43%', 'Repair time'), ('On-device', 'VLM inference'), ('60', 'Machine models')],
             ['Edge VLM', 'ARCore', 'Qwen2.5-VL', 'Unity', 'Mobile']),
         fa=('دستیار سرویس با مدل زبانی-بینایی',
             'اپ واقعیت افزوده که تکنسین گوشی را به ماشین می‌گیرد و سؤال می‌پرسد — مدل پنل را می‌خواند و پاسخ را روی تصویر می‌اندازد.',
             [('−۴۳٪', 'زمان تعمیر'), ('روی دستگاه', 'استنتاج VLM'), ('۶۰', 'مدل ماشین')],
             ['VLM لبه', 'ARCore', 'Qwen2.5-VL', 'Unity', 'موبایل'])),
    dict(id='shopfloor', y='2026', cat='sw', img=5,
         en=('WebGPU Shop Floor Wall',
             'A wall display rendering a live plant in WebGPU: readable at six metres, understandable in two seconds, 60 fps on integrated graphics.',
             [('6 m', 'Readable distance'), ('WebGPU', 'GPU rendering'), ('24/7', 'Always on')],
             ['WebGPU', 'React', 'WebSockets', 'Design System', 'Accessibility']),
         fa=('دیوار کف کارگاه با WebGPU',
             'نمایشگر دیواری که کارخانهٔ زنده را با WebGPU رندر می‌کند: از شش متری خوانا، در دو ثانیه قابل‌فهم، ۶۰ فریم روی گرافیک مجتمع.',
             [('۶ متر', 'فاصلهٔ خوانایی'), ('WebGPU', 'رندر GPU'), ('۲۴/۷', 'همیشه روشن')],
             ['WebGPU', 'React', 'WebSocket', 'سیستم طراحی', 'دسترس‌پذیری'])),
    dict(id='simgame', y='2026', cat='sw', img=0,
         en=('Operator Training Simulator',
             'A WebGPU simulator that teaches machine operation safely — including the failure modes you cannot rehearse on a live line.',
             [('14', 'Failure scenarios'), ('WebGPU', 'No install'), ('−60%', 'Training time')],
             ['WebGPU', 'WGSL', 'Three.js', 'Physics', 'TypeScript']),
         fa=('شبیه‌ساز آموزش اپراتور',
             'شبیه‌ساز WebGPU که کار با ماشین را ایمن آموزش می‌دهد — از جمله حالت‌های خرابی که روی خط زنده نمی‌شود تمرین کرد.',
             [('۱۴', 'سناریوی خرابی'), ('WebGPU', 'بدون نصب'), ('−۶۰٪', 'زمان آموزش')],
             ['WebGPU', 'WGSL', 'Three.js', 'فیزیک', 'TypeScript'])),
    dict(id='partsdb', y='2026', cat='sw', img=1,
         en=('Supply Chain Passport Portal',
             'A portal tracking 40,000 components with live lifecycle warnings and a per-part digital passport for downstream compliance.',
             [('40k', 'Components'), ('DPP', 'Per-part passport'), ('−80%', 'Sourcing time')],
             ['Laravel', 'PostgreSQL', 'Elasticsearch', 'DPP', 'API Integration']),
         fa=('پرتال گذرنامهٔ زنجیرهٔ تأمین',
             'پرتالی که ۴۰٬۰۰۰ قطعه را با هشدار زندهٔ پایان چرخهٔ عمر و گذرنامهٔ دیجیتال هر قطعه برای انطباق پایین‌دستی ردیابی می‌کند.',
             [('۴۰ هزار', 'قطعه'), ('DPP', 'گذرنامهٔ هر قطعه'), ('−۸۰٪', 'زمان تأمین')],
             ['Laravel', 'PostgreSQL', 'Elasticsearch', 'DPP', 'یکپارچه‌سازی API'])),

    # ══════════════════════ INTELLIGENCE (10)
    dict(id='defectvision', y='2026', cat='ai', img=2, wide=True,
         en=('VLM Defect Inspection',
             'Quality criteria written in plain sentences instead of code: a vision-language model judges each part against the spec, on the camera itself.',
             [('99.2%', 'Detection rate'), ('<100 ms', 'On-device'), ('0', 'Rules hand-coded')],
             ['Qwen2.5-VL', 'Edge VLM', 'Jetson', 'PyTorch', 'Quantisation']),
         fa=('بازرسی عیب با مدل زبانی-بینایی',
             'معیار کیفیت به‌جای کد، با جملهٔ ساده نوشته می‌شود: مدل زبانی-بینایی هر قطعه را روی خودِ دوربین با مشخصات می‌سنجد.',
             [('۹۹٫۲٪', 'نرخ تشخیص'), ('<۱۰۰ms', 'روی دستگاه'), ('۰', 'قاعدهٔ دست‌نویس')],
             ['Qwen2.5-VL', 'VLM لبه', 'Jetson', 'PyTorch', 'کوانتیزاسیون'])),
    dict(id='predmaint', y='2026', cat='ai', img=3,
         en=('Predictive Maintenance Engine',
             'A model forecasting bearing failure from vibration signatures, giving the maintenance team a fortnight of warning instead of a phone call at 3am.',
             [('14 days', 'Median warning'), ('91%', 'Precision'), ('−52%', 'Unplanned stops')],
             ['XGBoost', 'Feature Engineering', 'TimescaleDB', 'MLOps', 'Python']),
         fa=('موتور نگهداری پیش‌بینانه',
             'مدلی که خرابی بلبرینگ را از امضای ارتعاش پیش‌بینی می‌کند و به‌جای تماس تلفنی ساعت سه بامداد، دو هفته به تیم تعمیرات فرصت می‌دهد.',
             [('۱۴ روز', 'میانهٔ هشدار'), ('۹۱٪', 'دقت'), ('−۵۲٪', 'توقف ناگهانی')],
             ['XGBoost', 'مهندسی ویژگی', 'TimescaleDB', 'MLOps', 'Python'])),
    dict(id='tinyanomaly', y='2026', cat='ai', img=4,
         en=('Sub-Watt Anomaly Detection',
             'A quantised model running inside the microcontroller itself, flagging abnormal machine behaviour without a single packet leaving the device.',
             [('62 KB', 'Model size'), ('8 ms', 'Inference'), ('0', 'Cloud calls')],
             ['TinyML', 'LiteRT', 'RISC-V', 'Quantisation', 'Sensor Fusion']),
         fa=('تشخیص ناهنجاری زیر یک وات',
             'مدل کوانتیزه‌شده داخل خودِ میکروکنترلر که رفتار غیرعادی ماشین را علامت می‌زند، بدون آنکه حتی یک بسته از دستگاه خارج شود.',
             [('۶۲ کیلوبایت', 'حجم مدل'), ('۸ms', 'استنتاج'), ('۰', 'تماس ابری')],
             ['TinyML', 'LiteRT', 'RISC-V', 'کوانتیزاسیون', 'ترکیب سنسور'])),
    dict(id='docsassist', y='2026', cat='ai', img=5,
         en=('Multimodal Docs Assistant',
             'Retrieval over 9,000 pages of scanned manuals and wiring diagrams — ColPali finds the right page image, the model reads it and cites it.',
             [('9k', 'Pages indexed'), ('0.4%', 'Hallucination rate'), ('−58%', 'Support load')],
             ['ColPali', 'Multimodal RAG', 'pgvector', 'FastAPI', 'Grounding']),
         fa=('دستیار مستندات چندوجهی',
             'بازیابی روی ۹٬۰۰۰ صفحه دفترچه و نقشهٔ سیم‌کشی اسکن‌شده — ColPali تصویر صفحهٔ درست را پیدا می‌کند، مدل می‌خواندش و به آن ارجاع می‌دهد.',
             [('۹ هزار', 'صفحهٔ نمایه‌شده'), ('۰٫۴٪', 'نرخ توهم'), ('−۵۸٪', 'بار پشتیبانی')],
             ['ColPali', 'RAG چندوجهی', 'pgvector', 'FastAPI', 'زمینه‌مندی'])),
    dict(id='yieldopt', y='2026', cat='ai', img=0,
         en=('Process Yield Optimiser',
             'A model recommending process parameters from historical batch data, lifting yield without buying a single piece of new equipment.',
             [('+8.4%', 'Yield gain'), ('340', 'Batches analysed'), ('€1.1M', 'Annual value')],
             ['PyTorch', 'Bayesian Optimisation', 'Time Series', 'MLflow', 'Grafana']),
         fa=('بهینه‌ساز راندمان فرآیند',
             'مدلی که پارامترهای فرآیند را از دادهٔ تاریخی بچ‌ها پیشنهاد می‌دهد و راندمان را بدون خرید حتی یک قطعه تجهیزات جدید بالا می‌برد.',
             [('+۸٫۴٪', 'افزایش راندمان'), ('۳۴۰', 'بچ تحلیل‌شده'), ('۱٫۱ م یورو', 'ارزش سالانه')],
             ['PyTorch', 'بهینه‌سازی بیزی', 'سری زمانی', 'MLflow', 'Grafana'])),
    dict(id='countvision', y='2026', cat='ai', img=1,
         en=('Zero-Shot Parts Counting',
             'A camera that counts and classifies parts it was never trained on, because the operator can simply describe them in a sentence.',
             [('99.7%', 'Count accuracy'), ('Zero-shot', 'New parts'), ('0.8 s', 'Per bin')],
             ['Edge VLM', 'Zero-Shot', 'OpenCV', 'Segmentation', 'Python']),
         fa=('شمارش قطعات بدون آموزش قبلی',
             'دوربینی که قطعاتی را می‌شمارد و دسته‌بندی می‌کند که هرگز رویشان آموزش ندیده، چون اپراتور می‌تواند آن‌ها را با یک جمله توصیف کند.',
             [('۹۹٫۷٪', 'دقت شمارش'), ('بدون آموزش', 'قطعات جدید'), ('۰٫۸ ثانیه', 'هر سبد')],
             ['VLM لبه', 'Zero-Shot', 'OpenCV', 'بخش‌بندی', 'Python'])),
    dict(id='n8nops', y='2026', cat='ai', img=2,
         en=('Agentic Ops Workflows',
             'An automation layer that triages alarms, drafts the incident report and escalates to a human only when it genuinely should.',
             [('71%', 'Auto-handled'), ('18', 'Workflows'), ('−6 hr', 'Weekly admin')],
             ['n8n', 'Agentic AI', 'MCP', 'Webhooks', 'Local LLM']),
         fa=('جریان‌های کاری عامل‌محور عملیات',
             'لایهٔ اتوماسیونی که آلارم‌ها را دسته‌بندی می‌کند، گزارش حادثه می‌نویسد و فقط وقتی واقعاً باید، به انسان ارجاع می‌دهد.',
             [('۷۱٪', 'مدیریت خودکار'), ('۱۸', 'جریان کاری'), ('−۶ ساعت', 'کار اداری هفتگی')],
             ['n8n', 'هوش عامل‌محور', 'MCP', 'وب‌هوک', 'مدل زبانی محلی'])),
    dict(id='forecast', y='2026', cat='ai', img=3,
         en=('Energy Demand Forecasting',
             'A forecasting model that shifts load away from peak tariff windows, paying for itself in under five months.',
             [('4.7%', 'MAPE'), ('−19%', 'Energy cost'), ('5 mo', 'Payback')],
             ['Temporal Fusion', 'PyTorch', 'Time Series', 'TimescaleDB', 'Python']),
         fa=('پیش‌بینی تقاضای انرژی',
             'مدل پیش‌بینی که بار را از پنجره‌های تعرفهٔ اوج جابه‌جا می‌کند و در کمتر از پنج ماه هزینه‌اش را برمی‌گرداند.',
             [('۴٫۷٪', 'خطای MAPE'), ('−۱۹٪', 'هزینهٔ انرژی'), ('۵ ماه', 'بازگشت سرمایه')],
             ['Temporal Fusion', 'PyTorch', 'سری زمانی', 'TimescaleDB', 'Python'])),
    dict(id='voicecmd', y='2026', cat='ai', img=4,
         en=('On-Device Voice Control',
             'A small language model running entirely on the panel, understanding free-form spoken commands in an 85 dB machine hall.',
             [('85 dB', 'Noise tolerance'), ('Free-form', 'Not fixed phrases'), ('96%', 'Accuracy')],
             ['Small LM', 'Edge AI', 'Whisper', 'Audio DSP', 'Embedded']),
         fa=('کنترل صوتی روی دستگاه',
             'مدل زبانی کوچکی که کاملاً روی پنل اجرا می‌شود و فرمان‌های گفتاری آزاد را در سالن ماشین‌آلات ۸۵ دسی‌بلی می‌فهمد.',
             [('۸۵ دسی‌بل', 'تحمل نویز'), ('آزاد', 'نه عبارت ثابت'), ('۹۶٪', 'دقت')],
             ['مدل زبانی کوچک', 'هوش لبه', 'Whisper', 'پردازش صوت', 'نهفته'])),
    dict(id='qcagent', y='2026', cat='ai', img=5,
         en=('CRA Compliance Agent',
             'An agent that assembles the conformity documentation the Cyber Resilience Act requires, from test data and SBOMs, in twenty minutes.',
             [('2d → 20min', 'Report time'), ('CRA', 'Conformity pack'), ('100%', 'Traceable')],
             ['Agentic AI', 'CRA', 'SBOM', 'LaTeX', 'Python']),
         fa=('عامل انطباق با CRA',
             'عاملی که مستندات انطباق موردنیاز قانون تاب‌آوری سایبری اروپا را از دادهٔ تست و SBOM، در بیست دقیقه سرهم می‌کند.',
             [('۲ روز به ۲۰ دقیقه', 'زمان گزارش'), ('CRA', 'بستهٔ انطباق'), ('۱۰۰٪', 'قابل ردیابی')],
             ['هوش عامل‌محور', 'CRA', 'SBOM', 'LaTeX', 'Python'])),

    # ══════════════════════ DATA, OPS & PRACTICE (10)
    dict(id='tsdb', y='2026', cat='ops', img=0,
         en=('Sensor Data Lake',
             'A time-series store absorbing four billion readings a month and answering arbitrary questions in under a second.',
             [('4B', 'Readings/month'), ('<800 ms', 'p95 query'), ('−73%', 'Storage cost')],
             ['TimescaleDB', 'Columnar', 'Partitioning', 'Compression', 'Grafana']),
         fa=('دریاچهٔ دادهٔ سنسور',
             'انبار سری زمانی که ماهانه چهار میلیارد قرائت را جذب می‌کند و به پرسش‌های دلخواه زیر یک ثانیه پاسخ می‌دهد.',
             [('۴ میلیارد', 'قرائت در ماه'), ('<۸۰۰ms', 'کوئری p95'), ('−۷۳٪', 'هزینهٔ ذخیره')],
             ['TimescaleDB', 'ستونی', 'پارتیشن‌بندی', 'فشرده‌سازی', 'Grafana'])),
    dict(id='k8sedge', y='2026', cat='ops', img=1,
         en=('Edge Kubernetes Fleet',
             'Kubernetes on factory-floor hardware, surviving the network partitions that would take a conventional cluster offline.',
             [('40', 'Edge sites'), ('Offline', 'Partition tolerant'), ('99.95%', 'Availability')],
             ['K3s', 'GitOps', 'ArgoCD', 'Terraform', 'Edge']),
         fa=('ناوگان Kubernetes لبه',
             'Kubernetes روی سخت‌افزار کف کارخانه، مقاوم در برابر پارتیشن‌های شبکه که کلاستر معمولی را از دسترس خارج می‌کند.',
             [('۴۰', 'سایت لبه'), ('آفلاین', 'مقاوم به پارتیشن'), ('۹۹٫۹۵٪', 'دسترس‌پذیری')],
             ['K3s', 'GitOps', 'ArgoCD', 'Terraform', 'لبه'])),
    dict(id='otapipe', y='2026', cat='ops', img=2,
         en=('Signed OTA Update Pipeline',
             'Staged firmware rollout with automatic rollback and a signed provenance chain — the update path the CRA now makes mandatory.',
             [('18k', 'Devices'), ('0', 'Bricked units'), ('Sigstore', 'Provenance')],
             ['Sigstore', 'SBOM', 'OTA', 'Canary Deploys', 'CI/CD']),
         fa=('خط لولهٔ به‌روزرسانی امضاشدهٔ OTA',
             'انتشار مرحله‌ای فرم‌ویر با بازگشت خودکار و زنجیرهٔ منشأ امضاشده — همان مسیر به‌روزرسانی که CRA حالا الزامی کرده است.',
             [('۱۸ هزار', 'دستگاه'), ('۰', 'دستگاه از کار افتاده'), ('Sigstore', 'اثبات منشأ')],
             ['Sigstore', 'SBOM', 'OTA', 'استقرار قناری', 'CI/CD'])),
    dict(id='observ', y='2026', cat='ops', img=3,
         en=('eBPF Observability Stack',
             'Kernel-level telemetry with no code instrumentation, correlating firmware, services and machines so an alarm names a cause.',
             [('eBPF', 'Zero instrumentation'), ('−71%', 'Alert noise'), ('4 min', 'Time to cause')],
             ['eBPF', 'OpenTelemetry', 'Grafana', 'SLOs', 'Prometheus']),
         fa=('پشتهٔ رصدپذیری با eBPF',
             'تله‌متری در سطح کرنل بدون هیچ ابزارگذاری در کد، با هم‌بسته‌کردن فرم‌ویر، سرویس‌ها و ماشین‌ها تا آلارم نام علت را بگوید.',
             [('eBPF', 'بدون ابزارگذاری'), ('−۷۱٪', 'نویز هشدار'), ('۴ دقیقه', 'زمان تا علت')],
             ['eBPF', 'OpenTelemetry', 'Grafana', 'SLO', 'Prometheus'])),
    dict(id='iotsec', y='2026', cat='ops', img=4,
         en=('Post-Quantum Device Identity',
             'Device identity anchored in silicon with lattice-based keys, so a fleet provisioned today survives the arrival of quantum attacks.',
             [('ML-KEM', 'Post-quantum'), ('0', 'Extractable keys'), ('Pen-tested', 'Verified')],
             ['Post-Quantum', 'OpenTitan', 'PKI', 'mTLS', 'Threat Modelling']),
         fa=('هویت پساکوانتومی دستگاه',
             'هویت دستگاه لنگرانداخته در سیلیکون با کلیدهای مشبکه‌ای، تا ناوگانی که امروز راه‌اندازی می‌شود از رسیدن حملات کوانتومی جان سالم به در ببرد.',
             [('ML-KEM', 'پساکوانتومی'), ('۰', 'کلید قابل استخراج'), ('تست نفوذ', 'تأییدشده')],
             ['پساکوانتومی', 'OpenTitan', 'PKI', 'mTLS', 'مدل‌سازی تهدید'])),
    dict(id='hiltest', y='2026', cat='ops', img=5,
         en=('Hardware-in-the-Loop Rig',
             'Every commit runs against real silicon in CI, producing the test evidence a conformity assessment will later ask for.',
             [('Every', 'Commit tested'), ('340', 'Test cases'), ('CRA', 'Evidence trail')],
             ['HIL Testing', 'CI/CD', 'Test Automation', 'Python', 'Embedded']),
         fa=('بستر تست سخت‌افزار در حلقه',
             'هر کامیت روی سیلیکون واقعی در CI اجرا می‌شود و شواهد تستی تولید می‌کند که ارزیابی انطباق بعداً می‌خواهد.',
             [('هر', 'کامیت تست‌شده'), ('۳۴۰', 'مورد تست'), ('CRA', 'ردِ شواهد')],
             ['تست HIL', 'CI/CD', 'اتوماسیون تست', 'Python', 'نهفته'])),
    dict(id='modbuslib', y='2026', cat='ops', img=0,
         en=('Open Source Modbus Library',
             'A small, well-documented Modbus stack for embedded targets — with the SBOM and security policy the ecosystem now expects.',
             [('1.4k', 'GitHub stars'), ('62', 'Contributors'), ('MIT', 'Licence')],
             ['Open Source', 'C', 'Modbus', 'SBOM', 'SemVer']),
         fa=('کتابخانهٔ متن‌باز Modbus',
             'پشتهٔ کوچک و خوب‌مستندشدهٔ Modbus برای اهداف نهفته — به‌همراه SBOM و سیاست امنیتی که اکوسیستم امروز انتظار دارد.',
             [('۱٫۴ هزار', 'ستارهٔ گیت‌هاب'), ('۶۲', 'مشارکت‌کننده'), ('MIT', 'مجوز')],
             ['متن‌باز', 'C', 'Modbus', 'SBOM', 'SemVer'])),
    dict(id='docsascode', y='2026', cat='ops', img=1,
         en=('Docs-as-Code System',
             'Documentation versioned with the code it describes — diagrams, API contracts and datasheets that cannot silently go stale.',
             [('0', 'Stale docs'), ('Auto', 'Diagram generation'), ('LaTeX', 'Datasheets')],
             ['Docs-as-Code', 'Mermaid', 'OpenAPI', 'LaTeX', 'CI']),
         fa=('سیستم مستندسازی به‌عنوان کد',
             'مستنداتی که کنار کدِ توصیف‌شده نسخه‌بندی می‌شوند — نمودار، قرارداد API و دیتاشیتی که نمی‌تواند بی‌صدا کهنه شود.',
             [('۰', 'سند کهنه'), ('خودکار', 'تولید نمودار'), ('LaTeX', 'دیتاشیت')],
             ['Docs-as-Code', 'Mermaid', 'OpenAPI', 'LaTeX', 'CI'])),
    dict(id='costcut', y='2026', cat='ops', img=2,
         en=('FinOps Cost Programme',
             'Cost guardrails moved to provisioning time — the bill is estimated before deploy, not explained after the invoice.',
             [('−61%', 'Annual spend'), ('€480k', 'Saved'), ('0', 'Features cut')],
             ['FinOps', 'Terraform', 'Cost Guardrails', 'AWS', 'Policy as Code']),
         fa=('برنامهٔ FinOps کاهش هزینه',
             'حفاظ‌های هزینه به زمان تخصیص منابع منتقل شد — صورت‌حساب پیش از استقرار برآورد می‌شود، نه اینکه بعد از فاکتور توجیه شود.',
             [('−۶۱٪', 'هزینهٔ سالانه'), ('۴۸۰ هزار یورو', 'صرفه‌جویی'), ('۰', 'قابلیت حذف‌شده')],
             ['FinOps', 'Terraform', 'حفاظ هزینه', 'AWS', 'سیاست به‌عنوان کد'])),
    dict(id='compliance', y='2026', cat='ops', img=3,
         en=('CRA Conformity Programme',
             'Taking a hardware product through Cyber Resilience Act conformity first time — SBOM, vulnerability handling and the full technical file.',
             [('1st time', 'Pass rate'), ('CRA + CE', 'Certified'), ('24 hr', 'CVE process')],
             ['CRA', 'CE/EMC', 'SBOM', 'Vulnerability Handling', 'ISO']),
         fa=('برنامهٔ انطباق با CRA',
             'عبور دادن یک محصول سخت‌افزاری از انطباق با قانون تاب‌آوری سایبری در همان بار اول — SBOM، فرآیند رسیدگی به آسیب‌پذیری و پروندهٔ فنی کامل.',
             [('بار اول', 'نرخ قبولی'), ('CRA + CE', 'گواهی‌شده'), ('۲۴ ساعت', 'فرآیند CVE')],
             ['CRA', 'CE/EMC', 'SBOM', 'رسیدگی به آسیب‌پذیری', 'ISO'])),
]

# the fifth domain lives in its own module so it can be pruned independently
from _web_projects import WEB          # noqa: E402
P = P + WEB

CAT_EN = {'hw': 'Hardware & Control', 'sw': 'Software & Platforms',
          'ai': 'Intelligence', 'ops': 'Data, Ops & Practice',
          'web': 'Web & Digital Product'}
CAT_FA = {'hw': 'سخت‌افزار و کنترل', 'sw': 'نرم‌افزار و پلتفرم',
          'ai': 'هوش مصنوعی', 'ops': 'داده، عملیات و متدولوژی',
          'web': 'وب و محصول دیجیتال'}


def esc(t):
    return t.replace('\\', '\\\\').replace("'", "\\'")


def emit(lang):
    cat_map = CAT_EN if lang == 'en' else CAT_FA
    ph = ('【Replace with the real story.】' if lang == 'en'
          else '【با روایت واقعی جایگزین شود.】')
    out = ['  projects: [']
    for p in P:
        title, desc, metrics, stack = p[lang]
        wide = ', wide: true' if p.get('wide') else ''
        out.append("    {")
        out.append(f"      id: '{p['id']}', cat: '{esc(cat_map[p['cat']])}', yr: '{p['y']}'{wide},")
        out.append(f"      title: '{esc(title)}',")
        out.append(f"      img: 'cover-{p['id']}',")
        out.append(f"      desc: '{esc(desc)}',")
        ms = ', '.join("{ v: '%s', l: '%s' }" % (esc(v), esc(l)) for v, l in metrics)
        out.append(f"      metrics: [{ms}],")
        out.append("      stack: [%s]," % ', '.join("'%s'" % esc(s) for s in stack))
        out.append(f"      github: 'https://github.com/salarhavizari/{p['id']}', live: '',")
        out.append("      cs: {")
        out.append(f"        sub: '{esc(desc)}',")
        out.append(f"        facts: [{{ k: '{'Role' if lang=='en' else 'نقش'}', v: '{ph}' }}],")
        for k in ('challenge', 'research', 'design', 'development', 'architecture', 'learned'):
            out.append(f"        {k}: '{ph}',")
        rs = ', '.join("{ v: '%s', k: '%s' }" % (esc(v), esc(l)) for v, l in metrics)
        out.append(f"        results: [{rs}],")
        out.append("      },")
        out.append("    },")
    out.append('  ],')
    return '\n'.join(out) + '\n'


for path, lang in (('site/parts/20-data.js', 'en'), ('site/parts/22-data-fa.js', 'fa')):
    full = os.path.join(ROOT, path)
    s = open(full, encoding='utf-8').read()
    start = s.index('  projects: [')
    end = s.index('\n  github: {', start)
    s = s[:start] + emit(lang) + s[end + 1:]
    open(full, 'w', encoding='utf-8').write(s)
    print(f'{path}: {len(P)} projects')

by = {}
for p in P:
    by[p['cat']] = by.get(p['cat'], 0) + 1
print('per domain:', by)
