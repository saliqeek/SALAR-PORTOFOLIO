/* ============================================================================
   CONTENT LAYER — single source of truth
   In the Next.js build this is hydrated from PostgreSQL via Prisma;
   the shape below mirrors the schema exactly (see prisma/schema.prisma).

   HONESTY RULES FOR THIS FILE
   - Projects marked `placeholder: true` are reserved slots. Add real projects
     by replacing a slot (or appending one) with real name, image key, status
     ("Live" | "Published" | "In Review" | "Completed" | "Private Project" |
     "In Development"), stack tags and link. Remove `placeholder` and `status`.
   - Never add invented numbers: no fake stars, uptimes, client counts or
     awards. Leave a field empty rather than guessing.
   ========================================================================= */
const DATA = {
  identity: {
    name: 'Salar Havizari',
    initials: 'SH',
    roles: ['Technology Entrepreneur', 'Digital Product Builder', 'Software Engineer', 'Digital Systems Architect'],
    tagline: 'From idea to launch.',
    email: 'hello@salarhavizari.com',
    location: 'Remote · International',
    timezone: '',
    github: 'saliqeek',
    availability: 'Technology Entrepreneur & Digital Product Builder',
  },

  stats: [],

  marquee: [
    'React', 'Next.js', 'TypeScript', 'Node.js', 'Laravel', 'Python', 'Flutter',
    'Kotlin', 'Swift', 'Android', 'iOS', 'Windows', '.NET', 'PostgreSQL',
    'Docker', 'AI Agents', 'RAG', 'Automation', 'Figma', 'Tailwind CSS',
    'REST APIs', 'Cloudflare', 'Linux',
  ],

  story: {
    facts: [
      { i: 'sparkle', v: 'Age 8', l: 'Started with robotics', d: 'Line-following and firefighter robots, a robotic hand and awards in national competitions.' },
      { i: 'zap', v: 'Age 27', l: 'Moved into artificial intelligence', d: 'Assistants, intelligent agents, RAG systems and automated workflows.' },
      { i: 'globe', v: '10+ years', l: 'Living in different countries', d: 'Working with companies, factories and financial organisations across several countries.' },
      { i: 'layers', v: 'Today', l: 'Complete digital products', d: 'Websites, mobile applications, desktop software and business systems.' },
    ],
    tabs: [
      {
        id: 'story', idx: '01', t: 'Where it started', d: 'Robotics, at age eight',
        body: [
          'I started with robotics and programming at eight. My first projects were <b>line-following robots</b>; then came firefighter robots, a robotic hand and vision-based experiments. My main work was electronics design and programming, with some mechanical design beside it — that mix shaped how I see a complete product: board, sensor, code and user together.',
          'I took part in national robotics competitions and won first, second and third places across different events. The certificates and photos from that time still exist and will be added to this site as they are prepared.',
          'That early work taught me the habit that still drives everything I build: understand how the whole system works, not only the part you wrote.',
        ],
        pull: 'Understand the whole system, not only the part you wrote.',
      },
      {
        id: 'journey', idx: '02', t: 'The road so far', d: 'From code to complete products',
        body: [
          'At 12 I moved from electronics into computer programming, and at 17 I started Android development. At 18 I began building independent projects and products — that is where I learned to think about users, cost and delivery instead of code alone.',
          'At 23 I entered the cryptocurrency and NFT space, completed several NFT projects and worked on financial and cryptocurrency software. Some company projects in this area are confidential and are not shown here.',
          'From 24 to 25 I built automation and digital transformation systems for businesses and industrial environments, connecting software to processes that were already running.',
          'At 27 I started working with artificial intelligence: assistants, agents, automated workflows and AI-powered products. Today that layer is a real feature inside the product, not a demo beside it.',
          'I have lived in different countries for more than ten years. I have worked with companies, factories, businesses and financial organisations — mostly to help them enter the digital environment through websites, applications, software systems and automation.',
        ],
        pull: 'From one line of code to a complete product in real use.',
      },
      {
        id: 'method', idx: '03', t: 'How I work', d: 'From problem to product',
        body: [
          '<b>I start with the problem, not the technology.</b> Many projects begin with a conversation rather than a requirements document: what is slow, what is manual, what costs money, and what the people who decide cannot see.',
          'From there the path is usually the same: problem discovery, requirements analysis, solution design, product planning, UX/UI design, software architecture, development, testing, deployment, and improvement after launch.',
          'I usually do the whole process myself when the scope allows it. For larger projects I select qualified specialists, split the work and lead the technical direction. The client has one point of contact and one person who answers for the result.',
          'Throughout the work, communication stays clear and current: scope, priorities, risks and timing are stated plainly, and bad news arrives early — while there is still time to act on it.',
        ],
        pull: 'From Problem to Product.',
      },
      {
        id: 'values', idx: '04', t: 'What I hold to', d: 'What I will not compromise',
        body: ['These are the criteria I use to decide how a project is built — and whether to take it at all.'],
        values: [
          { i: 'shield', t: 'Honest claims', d: 'No inflated numbers, no invented clients and no promises the work cannot keep.' },
          { i: 'eye', t: 'Privacy and confidentiality', d: 'Client work, financial systems and infrastructure projects stay private unless the client allows otherwise.' },
          { i: 'users', t: 'Built to be used', d: 'Clear interfaces, real accessibility and performance that shows on a normal phone or a slow connection.' },
          { i: 'zap', t: 'Ownership after launch', d: 'The work is not finished at delivery. Maintenance, fixes and improvement are part of the product.' },
        ],
      },
    ],
    journey: [
      { yr: 'Age 8', i: 'sparkle', t: 'Robotics & engineering', d: 'I built line-following and firefighter robots, a robotic hand and vision projects. Electronics design and programming were my main work, and I won first, second and third places in national robotics competitions.', tags: ['Robotics', 'Electronics', 'Machine Vision'] },
      { yr: 'Age 12', i: 'code', t: 'Computer programming', d: 'I moved from electronics into software and started programming seriously — and learned to understand the problem before the code.', tags: ['Programming', 'Software'] },
      { yr: 'Age 17', i: 'layers', t: 'Android development', d: 'I built my first Android applications and learned the full mobile product cycle — from idea to release.', tags: ['Android', 'Mobile Apps'] },
      { yr: 'Age 18', i: 'briefcase', t: 'Independent products', d: 'I started independent projects and products: websites, web apps, mobile applications and management systems. That is where I learned to think about users, cost and delivery, not only code.', tags: ['Independent Products', 'Websites', 'Applications'] },
      { yr: 'Age 23', i: 'star', t: 'Crypto, NFT & trading software', d: 'I completed several NFT projects and worked on financial and cryptocurrency software. Some company work in this area is confidential.', tags: ['NFT', 'Crypto', 'Financial Software'] },
      { yr: 'Age 24–25', i: 'settings', t: 'Automation & digital transformation', d: 'I built automation and digital operations tools for businesses and industrial environments, connecting software to existing processes.', tags: ['Automation', 'Digital Transformation', 'Industry'] },
      { yr: 'Age 27', i: 'zap', t: 'Artificial intelligence', d: 'I started working with AI: intelligent assistants, agents, RAG systems and automated workflows — built for real work.', tags: ['AI', 'AI Agents', 'RAG'] },
      { yr: 'Today', i: 'globe', t: 'Complete digital products', d: 'Websites, Android and iOS apps, desktop software and business systems — from idea to launch, with teams and businesses in several countries.', tags: ['Web & Mobile', 'Business Software', 'Idea to Launch'] },
    ],
  },

  skills: {
    'Embedded': [
      { n: 'STM32 / ARM Cortex', k: 'ARM', logo: 'arm', lvl: 95, yrs: 7, note: 'M0–M7 in C/C++, CubeIDE & Keil, RAM and clock-tuned' },
      { n: 'FreeRTOS', k: 'RTOS', lvl: 90, yrs: 5, note: 'Task scheduling, semaphores, queues, jitter-free multitasking' },
      { n: 'Embedded Rust', k: 'RS', logo: 'rust', lvl: 82, yrs: 3, note: 'Compile-time memory safety on bare metal' },
      { n: 'ESP32 / ESP8266', k: 'ESP', logo: 'espressif', lvl: 93, yrs: 6, note: 'On-chip web servers, wireless stacks, deep-sleep power states' },
      { n: 'Ultra-Low Power', k: 'µA', lvl: 88, yrs: 4, note: 'MSP430 and STM32L battery designs down to microamp draw' },
      { n: 'AVR / Arduino', k: 'AVR', logo: 'arduino', lvl: 92, yrs: 8, note: 'ATmega, rapid prototyping and one-off instrumentation' },
      { n: 'Embedded Linux', k: 'RPi', logo: 'raspberrypi', lvl: 87, yrs: 5, note: 'Raspberry Pi edge compute, GPIO in Python, local inference' },
    ],
    'Industrial': [
      { n: 'Siemens PLC', k: 'S7', logo: 'siemens', lvl: 92, yrs: 6, note: 'S7-1200/1500 in TIA Portal, IEC 61131-3 control logic' },
      { n: 'Delta PLC', k: 'DVP', lvl: 85, yrs: 4, note: 'WPLSoft, compact machine control and retrofits' },
      { n: 'HMI / SCADA', k: 'HMI', lvl: 89, yrs: 5, note: 'Touch panels for motors, valves, temperature and pressure' },
      { n: 'Industrial Ethernet', k: 'NET', lvl: 86, yrs: 4, note: 'PROFINET, EtherCAT and EtherNet/IP commissioning' },
      { n: 'Motion & Drives', k: 'VFD', lvl: 87, yrs: 5, note: 'Inverter setup, hardware PID, thermal and motion loops' },
      { n: 'Functional Safety', k: 'SIL', lvl: 80, yrs: 3, note: 'Emergency stop logic to SIL-rated safety standards' },
    ],
    'Electronics': [
      { n: 'Altium Designer', k: 'PCB', logo: 'altiumdesigner', lvl: 91, yrs: 6, note: 'Multi-layer routing, signal integrity, EMC discipline' },
      { n: 'RF & Antenna', k: 'RF', lvl: 82, yrs: 4, note: 'Controlled impedance for Wi-Fi, BLE and cellular traces' },
      { n: 'Switching Supplies', k: 'SMPS', lvl: 85, yrs: 4, note: 'Buck, boost and flyback — high efficiency, low noise' },
      { n: 'DFM / DFA', k: 'MFG', lvl: 88, yrs: 5, note: 'Volume-ready boards, Gerber/BOM/Centroid packages' },
      { n: 'Proteus', k: 'SIM', logo: 'proteus', lvl: 89, yrs: 6, note: 'Analogue and digital circuit simulation before the fab run' },
      { n: 'MATLAB / Simulink', k: 'MAT', lvl: 84, yrs: 5, note: 'Linear and non-linear control system modelling' },
    ],
    'Protocols': [
      { n: 'Modbus RTU / TCP', k: 'MOD', lvl: 93, yrs: 6, note: 'Reliable links across electrically noisy plant floors' },
      { n: 'CAN Bus', k: 'CAN', lvl: 88, yrs: 5, note: 'Physical and logical layers for distributed nodes' },
      { n: 'SPI / I2C / UART', k: 'BUS', lvl: 95, yrs: 8, note: 'Sensor and module bring-up, bus arbitration, timing' },
      { n: 'LoRa / Zigbee', k: 'MESH', lvl: 86, yrs: 4, note: 'Multi-hop mesh for agriculture and urban IoT' },
      { n: 'Custom RF', k: 'NRF', lvl: 84, yrs: 4, note: 'Packet structures and CRC on NRF24L01-class radios' },
      { n: 'OPC UA', k: 'OPC', lvl: 83, yrs: 3, note: 'Secure client/server bridging plant data to the cloud' },
    ],
    'Backend': [
      { n: 'Python', k: 'PY', logo: 'python', lvl: 94, yrs: 7, note: 'FastAPI async services under heavy device traffic' },
      { n: 'Django / Flask', k: 'DJ', logo: 'django', lvl: 90, yrs: 6, note: 'Enterprise portals, admin panels, cloud systems' },
      { n: 'PHP / Laravel', k: 'PHP', logo: 'laravel', lvl: 89, yrs: 7, note: 'MVC, Eloquent ORM, queue jobs and notifications' },
      { n: 'WordPress', k: 'WP', logo: 'wordpress', lvl: 88, yrs: 6, note: 'Custom themes and plugins, headless via REST API' },
      { n: 'Go', k: 'GO', logo: 'go', lvl: 82, yrs: 3, note: 'Lean, fast microservices where latency matters' },
      { n: 'Node.js / NestJS', k: 'NEST', logo: 'nodedotjs', lvl: 87, yrs: 4, note: 'Modular TypeScript services, layered architecture' },
      { n: 'Java / Spring Boot', k: 'JV', logo: 'springboot', lvl: 80, yrs: 4, note: 'Large-scale enterprise web services' },
      { n: 'Kafka / RabbitMQ', k: 'MQ', logo: 'apachekafka', lvl: 85, yrs: 4, note: 'Pub/Sub event-driven coordination between services' },
      { n: 'GraphQL', k: 'GQL', logo: 'graphql', lvl: 84, yrs: 4, note: 'Filtered, client-shaped fetching alongside REST' },
    ],
    'Databases': [
      { n: 'PostgreSQL', k: 'PG', logo: 'postgresql', lvl: 92, yrs: 7, note: 'Schema design, indexing strategy, advanced query tuning' },
      { n: 'MySQL', k: 'SQL', logo: 'mysql', lvl: 88, yrs: 7, note: 'Relational modelling and query optimisation' },
      { n: 'InfluxDB / TimescaleDB', k: 'TS', logo: 'influxdb', lvl: 88, yrs: 4, note: 'Billions of sensor logs at millisecond resolution' },
      { n: 'MongoDB', k: 'MGO', logo: 'mongodb', lvl: 85, yrs: 5, note: 'Flexible schemas for heterogeneous device payloads' },
      { n: 'Redis', k: 'RDS', logo: 'redis', lvl: 90, yrs: 6, note: 'Caching layers and transient message queues' },
      { n: 'Elasticsearch', k: 'ELK', logo: 'elasticsearch', lvl: 83, yrs: 4, note: 'Distributed full-text search over logs and telemetry' },
      { n: 'Sharding & Replication', k: 'HA', lvl: 84, yrs: 4, note: 'Master-slave clusters, read/write split, high availability' },
    ],
    'DevOps & Cloud': [
      { n: 'Docker', k: 'DKR', logo: 'docker', lvl: 93, yrs: 6, note: 'Multi-stage builds, dev/prod parity, lean images' },
      { n: 'Kubernetes', k: 'K8S', logo: 'kubernetes', lvl: 84, yrs: 3, note: 'Auto-scaling, health checks, service orchestration' },
      { n: 'Linux Server', k: 'LNX', logo: 'linux', lvl: 92, yrs: 8, note: 'Ubuntu Server, Nginx and Apache tuning, firewalls' },
      { n: 'CI/CD Pipelines', k: 'CI', logo: 'githubactions', lvl: 90, yrs: 5, note: 'GitHub Actions and GitLab CI — test and deploy hands-free' },
      { n: 'Terraform', k: 'IaC', logo: 'terraform', lvl: 82, yrs: 3, note: 'Servers, firewalls and networks declared as code' },
      { n: 'Prometheus / Grafana', k: 'OBS', logo: 'prometheus', lvl: 86, yrs: 4, note: 'Metrics, dashboards and alerting on hardware fleets' },
      { n: 'Edge Platforms', k: 'EDG', logo: 'cloudflare', lvl: 91, yrs: 5, note: 'Vercel, Netlify and Cloudflare Pages deployments' },
    ],
    'Security': [
      { n: 'Web Hardening', k: 'OWSP', logo: 'owasp', lvl: 90, yrs: 6, note: 'SQL injection, XSS, CSRF and token theft defence' },
      { n: 'OAuth2 / OIDC', k: 'IAM', logo: 'auth0', lvl: 88, yrs: 5, note: 'Stateless JWT, 2FA and role-based access control' },
      { n: 'Transport Encryption', k: 'TLS', logo: 'letsencrypt', lvl: 89, yrs: 6, note: 'HTTPS/SSL and secure WebSockets, encrypted at rest' },
      { n: 'Hardware Security', k: 'SE', lvl: 84, yrs: 3, note: 'ATECC608 secure elements — keys that never leave the chip' },
      { n: 'Vulnerability Scanning', k: 'ZAP', lvl: 82, yrs: 4, note: 'OWASP ZAP sweeps of source and containers pre-release' },
      { n: 'Secrets Management', k: 'KEY', logo: 'hashicorp', lvl: 85, yrs: 4, note: 'Rotation, vaulting and least-privilege service accounts' },
    ],
    'Frontend & 3D': [
      { n: 'React / Next.js', k: 'RE', logo: 'react', lvl: 93, yrs: 6, note: 'SSR and SPA, SEO-tuned, App Router' },
      { n: 'Three.js / R3F', k: '3D', logo: 'threedotjs', lvl: 90, yrs: 4, note: 'Interactive 3D scenes running in the browser' },
      { n: 'GLSL Shaders', k: 'GL', logo: 'opengl', lvl: 85, yrs: 3, note: 'Custom GPU materials, lighting and particle systems' },
      { n: 'GSAP / Framer Motion', k: 'FM', logo: 'greensock', lvl: 91, yrs: 5, note: 'Scroll-linked transitions and motion orchestration' },
      { n: 'Design Systems', k: 'DS', logo: 'storybook', lvl: 89, yrs: 5, note: 'Tailwind tokens, dark/light theming, modular components' },
      { n: 'Accessibility (A11y)', k: 'A11Y', lvl: 87, yrs: 4, note: 'WAI-ARIA, screen readers, full keyboard navigation' },
      { n: 'Figma', k: 'FIG', logo: 'figma', lvl: 86, yrs: 5, note: 'Wireframes, prototypes, Bento layouts, dev handoff' },
    ],
    'Performance & SEO': [
      { n: 'Core Web Vitals', k: 'CWV', logo: 'pagespeedinsights', lvl: 93, yrs: 5, note: 'LCP, INP and CLS tuned to a perfect Lighthouse score' },
      { n: 'Technical SEO', k: 'SEO', lvl: 90, yrs: 6, note: 'Semantic HTML, sitemaps, meta and Schema markup' },
      { n: 'Edge Caching / CDN', k: 'CDN', logo: 'cloudflare', lvl: 87, yrs: 4, note: 'Dynamic and static caching on Cloudflare edges' },
      { n: 'Bundle Optimisation', k: 'BND', logo: 'webpack', lvl: 91, yrs: 5, note: 'Tree shaking, code splitting and lazy loading' },
      { n: 'i18n SEO', k: 'I18N', lvl: 88, yrs: 4, note: 'hreflang and multilingual URL strategy — as used on this site' },
    ],
    'Mobile & Desktop': [
      { n: 'Flutter', k: 'FLT', logo: 'flutter', lvl: 89, yrs: 4, note: 'Single codebase at 60–120fps, Bloc/Riverpod state' },
      { n: 'React Native', k: 'RN', logo: 'react', lvl: 87, yrs: 4, note: 'TypeScript apps, tuned native bridge traffic' },
      { n: 'Kotlin / Compose', k: 'KT', logo: 'kotlin', lvl: 84, yrs: 4, note: 'Native Android, sensors and background services' },
      { n: 'Swift / SwiftUI', k: 'SW', logo: 'swift', lvl: 76, yrs: 3, note: 'Custom iOS modules and platform integrations' },
      { n: 'Tauri (Rust)', k: 'TRI', logo: 'tauri', lvl: 85, yrs: 3, note: 'Lightweight secure desktop — the lean Electron answer' },
      { n: 'Electron', k: 'ELC', logo: 'electron', lvl: 86, yrs: 4, note: 'Cross-platform desktop on web technologies' },
      { n: 'BLE / NFC / Serial', k: 'BLE', logo: 'bluetooth', lvl: 92, yrs: 6, note: 'Phone-to-board links, RS-232 and USB for calibration' },
      { n: 'SQLite / Realm / Hive', k: 'LDB', logo: 'sqlite', lvl: 87, yrs: 5, note: 'Fast offline stores for field devices' },
    ],
    'Game & Graphics': [
      { n: 'Unity (C#)', k: 'U3D', logo: 'unity', lvl: 88, yrs: 5, note: 'Cross-platform builds, physics, particles, FPS budgets' },
      { n: 'Unreal (C++)', k: 'UE', logo: 'unrealengine', lvl: 78, yrs: 3, note: 'High-fidelity 3D scenes and heavy compute in C++' },
      { n: 'HLSL / Vulkan', k: 'GPU', logo: 'vulkan', lvl: 82, yrs: 3, note: 'Shader authoring and direct GPU pipeline work' },
      { n: 'Phaser / PixiJS', k: 'PX', lvl: 85, yrs: 4, note: 'Fast 2D games running in the browser' },
      { n: 'Blender', k: 'BLD', logo: 'blender', lvl: 80, yrs: 4, note: 'Modelling and cleanup of 3D assets' },
      { n: 'AR (ARCore/ARKit)', k: 'AR', logo: 'google', lvl: 79, yrs: 3, note: 'Overlaying hardware models onto real space' },
      { n: 'Multiplayer', k: 'NET', logo: 'socketdotio', lvl: 82, yrs: 3, note: 'Socket.io and Photon state synchronisation' },
    ],
    'Systems & Tooling': [
      { n: 'C++20', k: 'CPP', logo: 'cplusplus', lvl: 88, yrs: 7, note: 'Manual memory control where speed is the requirement' },
      { n: 'Rust', k: 'RST', logo: 'rust', lvl: 84, yrs: 3, note: 'Safe systems libraries and CLI tooling' },
      { n: 'Go CLI Tools', k: 'CLI', logo: 'go', lvl: 86, yrs: 4, note: 'Terminal utilities for engineering automation' },
      { n: 'gRPC / Protobuf', k: 'gRPC', lvl: 85, yrs: 4, note: 'Binary IPC between processes at speed' },
      { n: 'Bash / PowerShell', k: 'SH', logo: 'gnubash', lvl: 90, yrs: 8, note: 'OS automation and reproducible environment setup' },
    ],
    'Machine Learning': [
      { n: 'PyTorch', k: 'PT', logo: 'pytorch', lvl: 87, yrs: 4, note: 'Model design and GPU training pipelines' },
      { n: 'TensorFlow', k: 'TF', logo: 'tensorflow', lvl: 84, yrs: 4, note: 'Production training and serving' },
      { n: 'Scikit-learn', k: 'SKL', logo: 'scikitlearn', lvl: 89, yrs: 5, note: 'XGBoost, SVM, forests — the models that usually win' },
      { n: 'Feature Engineering', k: 'FE', lvl: 87, yrs: 5, note: 'Extraction, selection and normalisation for signal' },
      { n: 'Model Evaluation', k: 'EVL', lvl: 88, yrs: 5, note: 'Precision/recall, ROC-AUC, honest confusion matrices' },
      { n: 'CNN / Transformers', k: 'NN', logo: 'huggingface', lvl: 84, yrs: 4, note: 'RNN, LSTM, attention and autoencoder architectures' },
      { n: 'Predictive Maintenance', k: 'PDM', lvl: 86, yrs: 4, note: 'Failure forecasting from live equipment telemetry' },
    ],
    'Vision & NLP': [
      { n: 'OpenCV', k: 'CV', logo: 'opencv', lvl: 88, yrs: 5, note: 'Real-time image and video processing' },
      { n: 'YOLO / Detection', k: 'YOL', lvl: 85, yrs: 4, note: 'Object and face detection for inspection and robotics' },
      { n: 'Quality Inspection', k: 'QC', lvl: 84, yrs: 4, note: 'Counting, defect spotting and live line monitoring' },
      { n: 'Text Analysis', k: 'NLP', logo: 'spacy', lvl: 83, yrs: 4, note: 'Classification, NER, sentiment and clustering' },
      { n: 'Conversational AI', k: 'BOT', logo: 'openai', lvl: 85, yrs: 3, note: 'Assistants for support, guidance and internal tooling' },
    ],
    'LLM & Generative': [
      { n: 'LLM Integration', k: 'LLM', logo: 'openai', lvl: 89, yrs: 3, note: 'Models wired into products, panels and internal tools' },
      { n: 'RAG Systems', k: 'RAG', logo: 'langchain', lvl: 88, yrs: 3, note: 'Grounded answers over private knowledge, with refusal paths' },
      { n: 'LangChain', k: 'LC', logo: 'langchain', lvl: 85, yrs: 3, note: 'Chains, tools and orchestration' },
      { n: 'Agentic Workflows', k: 'AGT', lvl: 84, yrs: 2, note: 'Multi-step agents across APIs and data sources' },
      { n: 'Prompt Engineering', k: 'PRM', logo: 'anthropic', lvl: 90, yrs: 3, note: 'Role, constraint and format control; staged prompts' },
      { n: 'Local LLMs', k: 'LOC', logo: 'ollama', lvl: 82, yrs: 2, note: 'Self-hosted inference where data cannot leave' },
      { n: 'n8n Automation', k: 'n8n', logo: 'n8n', lvl: 86, yrs: 3, note: 'Triggers, decisions and AI steps wired into workflows' },
    ],
    'Edge AI': [
      { n: 'TinyML', k: 'TML', logo: 'tensorflow', lvl: 84, yrs: 3, note: 'Inference on microcontrollers, no cloud round-trip' },
      { n: 'TensorFlow Lite', k: 'TFL', logo: 'tensorflow', lvl: 85, yrs: 3, note: 'Quantised models sized for constrained hardware' },
      { n: 'Anomaly Detection', k: 'ANM', lvl: 86, yrs: 4, note: 'On-device fault spotting from raw sensor streams' },
      { n: 'Sensor Fusion', k: 'FUS', lvl: 83, yrs: 4, note: 'Combining noisy inputs into a usable signal' },
    ],
    'Engineering Practice': [
      { n: 'Agile / Scrum', k: 'AGL', logo: 'jira', lvl: 88, yrs: 6, note: 'Technical leadership in Jira and Azure DevOps' },
      { n: 'UML / ISO Docs', k: 'DOC', logo: 'mermaid', lvl: 85, yrs: 5, note: 'Engineering documentation to auditable standards' },
      { n: 'Open Source', k: 'OSS', logo: 'opensourceinitiative', lvl: 87, yrs: 6, note: 'Libraries published for the hardware community' },
      { n: 'LaTeX', k: 'TEX', logo: 'latex', lvl: 82, yrs: 5, note: 'Papers, datasheets and technical typesetting' },
      { n: 'Licensing', k: 'LIC', logo: 'opensourceinitiative', lvl: 84, yrs: 5, note: 'MIT, GPL and Apache in commercial contexts' },
      { n: 'OpenAPI / Swagger', k: 'API', logo: 'openapiinitiative', lvl: 88, yrs: 5, note: 'Contract-first API docs generated from the source' },
      { n: 'Docs-as-Code', k: 'MMD', logo: 'mermaid', lvl: 86, yrs: 4, note: 'Mermaid diagrams and READMEs versioned with the code' },
      { n: 'Semantic Versioning', k: 'VER', logo: 'semver', lvl: 89, yrs: 6, note: 'Release discipline, changelogs, breaking-change policy' },
      { n: 'Test Strategy', k: 'QA', logo: 'vitest', lvl: 88, yrs: 6, note: 'Unit, integration and E2E across firmware and web' },
    ],
  },


  /* The directory above is grouped into domains. Order tells the story:
     software and platforms first, then intelligence, data and operations,
     and the hardware background that started it all. */
  skillDomains: [
    { id: 'sw', t: 'Software & Platforms',
      cats: ['Backend', 'Frontend & 3D', 'Mobile & Desktop', 'Game & Graphics', 'Systems & Tooling'] },
    { id: 'ai', t: 'AI & Automation',
      cats: ['Machine Learning', 'Vision & NLP', 'LLM & Generative', 'Edge AI'] },
    { id: 'ops', t: 'Data, Ops & Practice',
      cats: ['Databases', 'DevOps & Cloud', 'Security', 'Performance & SEO', 'Engineering Practice'] },
    { id: 'hw', t: 'Hardware & Control',
      cats: ['Embedded', 'Industrial', 'Electronics', 'Protocols'] },
  ],

  /* Additional languages and tools — used occasionally or at working level.
     Kept apart from the main cards so the core stack stays readable. */
  toolDirectory: {
    groups: [
      { t: 'Additional languages', items: ['Ruby', 'Scala', 'R', 'MATLAB', 'Lua', 'Perl', 'Bash', 'PowerShell', 'Objective-C', 'Solidity', 'Assembly', 'Elixir', 'Erlang', 'Julia', 'Haskell', 'F#', 'OCaml', 'Clojure', 'Zig', 'V', 'Crystal', 'Fortran', 'COBOL', 'Groovy', 'Delphi', 'Object Pascal', 'Prolog'] },
      { t: 'Frameworks & libraries', items: ['Vue', 'Angular', 'Svelte', 'Astro', 'Express', 'NestJS', 'ASP.NET', 'GraphQL', 'React Native', 'Electron', 'Qt', 'TensorFlow', 'PyTorch'] },
      { t: 'Platforms & services', items: ['AWS', 'Firebase', 'Supabase', 'SQL Server', 'MariaDB', 'Kubernetes', 'GitHub Actions', 'Cloudflare'] },
    ],
  },

  leadUi: { flow: 'Six steps of technical leadership', out: 'What you get' },

  leadership: [
    { i: 'layers', n: '01', s: 'Architecture', t: 'Architecture & technical decisions',
      d: 'I own the decisions that are expensive to reverse: how a product is split into parts, what the data model looks like, and how the web, mobile and backend layers fit together.',
      q: 'A decision that is expensive to reverse should never be rushed.',
      out: ['Architecture document and component map', 'Data model and API contract', 'Decision log with the reason behind each choice'],
      tags: ['System Design', 'Architecture', 'Data Modelling', 'Code Review'] },
    { i: 'users', n: '02', s: 'Team', t: 'Selecting and leading specialists',
      d: 'For larger projects I choose the right developers and designers, give each one a clear part of the work and review what comes back. The client still talks to one person.',
      q: 'I hand work to people I know, not to whoever is available.',
      out: ['The right specialist for each part', 'Clear task briefs and split of work', 'Review of every output before delivery'],
      tags: ['Team Selection', 'Task Planning', 'Code Review', 'Delivery'] },
    { i: 'compass', n: '03', s: 'Delivery', t: 'Delivery management',
      d: 'Scope, priorities and risks are kept visible from the first week. Milestones are realistic, and bad news arrives early, while there is still time to act on it.',
      q: 'Bad news must arrive early, while there is still time to fix it.',
      out: ['Roadmap and delivery milestones', 'Risk list and mitigation plan', 'Plain progress report for the client'],
      tags: ['Planning', 'Risk Management', 'Milestones', 'Estimates'] },
    { i: 'pen', n: '04', s: 'Documentation', t: 'Technical documentation',
      d: 'Architecture notes, API descriptions and setup guides are written while the work happens, so the product can be maintained by someone else later.',
      q: 'Documentation not written with the work never gets written later.',
      out: ['API reference generated from the code', 'Setup and deployment guide', 'Architecture notes for the next team'],
      tags: ['API Docs', 'Architecture Notes', 'Setup Guides', 'Handover'] },
    { i: 'shield', n: '05', s: 'Quality', t: 'Quality & testing',
      d: 'Testing follows the risk: the payment flow and the login are checked harder than a static page. Releases are reviewed before they reach users.',
      q: 'Tests follow the risk, not the free time left over.',
      out: ['Risk-based test strategy', 'Release review before every launch', 'Error monitoring after launch'],
      tags: ['Test Strategy', 'QA', 'Release Checks', 'Monitoring'] },
    { i: 'sparkle', n: '06', s: 'Strategy', t: 'Technology strategy & consulting',
      d: 'Translating a business goal into a technical plan: which product to build first, what to build in-house, what to integrate, and what is simply not needed yet.',
      q: 'The real question is not what we can build; it is what the business needs now.',
      out: ['Short and long-term technology roadmap', 'MVP scope and priorities', 'Build, buy or integrate analysis'],
      tags: ['Tech Roadmap', 'MVP Scoping', 'Feasibility', 'Advisory'] },
  ],

  hybrid: [
    {
      i: 'layers', n: '01', k: 'Experience layer',
      t: 'Web, mobile and desktop — one product',
      d: 'A complete product is rarely one app. I build the public website, the Android and iOS application, the Windows desktop tool and the admin panel together, so they share one backend, one design language and one user account.',
      items: [
        'Public website, online store and landing pages',
        'Android and iOS apps built from one codebase',
        'Windows desktop software for heavy daily work',
        'Admin panel and customer portal',
        'One design system in dark and light themes',
      ],
      tags: ['Website', 'Android · iOS', 'Windows', 'Shared Design'],
    },
    {
      i: 'code', n: '02', k: 'Service layer',
      t: 'Backend, APIs and data',
      d: 'The part users never see but always feel: APIs, database design, authentication, payments, subscriptions, notifications and reporting — built so the product stays reliable when the number of users grows.',
      items: [
        'Contract-first APIs (REST and GraphQL)',
        'Authentication, roles and permissions',
        'Payments, subscriptions and notifications',
        'Database designed to grow with the product',
        'Queues, caching and scheduled jobs',
      ],
      tags: ['API', 'Database', 'Auth', 'Payments', 'Cloud'],
    },
    {
      i: 'sparkle', n: '03', k: 'Intelligence layer',
      t: 'AI and automation inside the product',
      d: 'AI is added where it does real work: an assistant that answers from company documents, an agent that runs a repeated workflow, or automation that moves data between systems. It stays a feature of the product, not a demo beside it.',
      items: [
        'An assistant that answers from company documents',
        'Multi-step agents for repeated tasks',
        'RAG over private data, with a clear "I do not know" path',
        'Document processing and data extraction',
        'Workflow automation between existing systems',
      ],
      tags: ['AI Assistants', 'Agents', 'RAG', 'Workflow Automation'],
    },
    {
      i: 'shield', n: '04', k: 'Operations layer',
      t: 'Launch, infrastructure and uptime',
      d: 'A product must stay alive after delivery. Containers, automated release pipelines, monitoring, backups and updates are planned from day one, so growth in users does not turn into downtime.',
      items: [
        'Docker and an automated CI/CD pipeline',
        'Linux servers and cloud (Cloudflare, AWS and others)',
        'Monitoring, alerts and error reporting',
        'Backups and a tested recovery plan',
        'Safe updates without downtime',
      ],
      tags: ['Docker', 'CI/CD', 'Monitoring', 'Backups', 'Security'],
    },
  ],

  core: {
    label: 'Shared core',
    title: 'One product, one core',
    p: 'All four layers sit on one shared core. Web, mobile, desktop and AI stay consistent because they use the same backend, the same account and the same data.',
    pills: ['One backend', 'One account', 'One design language', 'One database', 'One deployment'],
  },

  experience: [
    {
      co: 'Robotics & electronics', mark: 'R', role: 'Robotics & Electronics Developer',
      when: 'From age 8', place: 'Early technical work', type: 'Early technical experience',
      body: 'Before commercial software work, my training ground was robotics: electronics design, programming and some mechanical design, with awards in national competitions.',
      wins: [
        'Line-following and firefighter robots',
        'A robotic hand and vision-based projects',
        'First, second and third places in national robotics competitions',
        'Electronics design and embedded programming',
      ],
      tech: ['Electronics', 'Microcontrollers', 'C / C++', 'Sensors', 'Mechanical design'],
    },
    {
      co: 'Software & Android', mark: 'P', role: 'Programmer & Android Developer',
      when: 'Age 12–17', place: 'Self-taught · Personal projects', type: 'Learning & projects',
      body: 'At 12 I moved from electronics into computer programming and started building seriously. At 17 I built my first Android applications and learned the full mobile product cycle — from idea to release.',
      wins: [
        'First programs and Android applications',
        'The full app cycle: idea, design, code, release',
        'Solid ground in algorithms, data and real tooling',
        'A habit I still keep: understand the problem before the code',
      ],
      tech: ['Java', 'Android Studio', 'Kotlin', 'SQL', 'Git'],
    },
    {
      co: 'Independent products', mark: 'I', role: 'Independent Product Developer',
      when: 'From age 18', place: 'Remote · International', type: 'Independent',
      body: 'Since I was 18 I have built independent projects and products: websites, web applications, mobile apps and management systems. Most of this work starts from a real business problem rather than a written specification.',
      wins: [
        'Websites, web applications and admin panels for businesses and organisations',
        'Android applications — two are submitted to the app stores for review, and more will be published progressively',
        'A custom CRM platform under active development',
        'Business software that replaces manual steps and spreadsheets',
      ],
      tech: ['React', 'Next.js', 'Node.js', 'Laravel', 'Python', 'PostgreSQL', 'Flutter', 'Kotlin'],
    },
    {
      co: 'Crypto, NFT & financial software', mark: 'C', role: 'Blockchain & Financial Software Developer',
      when: 'Age 23', place: 'International', type: 'Project work',
      body: 'I entered the cryptocurrency and NFT ecosystem at 23, completed several NFT projects and worked on trading and financial software. Some company projects in this area are confidential and are not shown publicly.',
      wins: [
        'Several completed NFT projects',
        'Trading and market-data tooling',
        'Financial and cryptocurrency-related software',
        'Security-conscious handling of wallets, keys and transactions',
      ],
      tech: ['Solidity', 'Web3', 'Node.js', 'APIs', 'Databases'],
    },
    {
      co: 'Automation & digital transformation', mark: 'A', role: 'Automation & Digital Transformation Engineer',
      when: 'Age 24–25', place: 'International', type: 'Project work',
      body: 'I designed automation systems and digital operational tools for businesses and industrial environments, and connected software to processes that were already running.',
      wins: [
        'Business process automation and internal management systems',
        'Industrial automation integrated with existing production workflows',
        'Dashboards and reporting for daily operations',
        'Moving manual, paper-based steps into digital systems',
      ],
      tech: ['Python', 'Node.js', 'SQL', 'APIs', 'Dashboards', 'PLC', 'Modbus'],
    },
    {
      co: 'AI & intelligent automation', mark: 'AI', role: 'AI Product Developer',
      when: 'From age 27', place: 'Remote · International', type: 'Project work',
      body: 'I build AI-powered products: assistants that answer from a company\u2019s own documents, agents that run multi-step workflows, and automation that sits inside real business systems instead of in a demo.',
      wins: [
        'AI assistants and customer-support automation',
        'RAG systems over private company data',
        'Multi-agent workflows and document processing',
        'AI features integrated into existing web and mobile products',
      ],
      tech: ['LLM APIs', 'RAG', 'Vector databases', 'Python', 'Node.js', 'Automation'],
    },
    {
      co: 'International business experience', mark: 'G', role: 'Technology Consultant & Digital Transformation',
      when: 'More than ten years', place: 'Several countries', type: 'Consulting & project work',
      body: 'I have lived in different countries for more than ten years and worked with companies, factories, businesses and financial organisations. My role is usually to help them enter the digital environment: a website, an application, a management system or an automation layer.',
      wins: [
        'Digital entry for businesses: websites, stores and applications',
        'Custom systems shaped around existing operations',
        'Technical consulting for non-technical owners and managers',
        'Long-term maintenance and continuous improvement',
      ],
      tech: ['Web', 'Mobile', 'Business systems', 'Automation', 'Consulting'],
    },
    {
      co: 'Complete digital products', mark: 'D', role: 'Complete Product Builder',
      when: 'Today', place: 'Remote · International', type: 'Products & consulting',
      body: 'Today I build websites, Android and iOS applications, Windows desktop software and business systems from idea to launch, with the AI layer inside the product. On larger projects I select the specialists and lead the technical direction.',
      wins: [
        'Websites, online stores and web applications',
        'Android and iOS applications',
        'Windows desktop software',
        'Custom business systems and CRM platforms',
        'An AI assistant and automation inside the product',
      ],
      tech: ['React', 'Next.js', 'Node.js', 'Python', 'Flutter', 'Kotlin', 'Swift', 'PostgreSQL', 'Docker'],
    },
  ],

  /* Two domains for the initial showcase: 10 website slots and 10 Android
     application slots. The owner fills them in with real projects; until then
     every slot is marked as a placeholder and shows no invented data. */
  projectDomains: [
    { id: 'web', cat: 'Websites & Web Applications', n: '01',
      t: 'Websites & digital products',
      d: 'Real, published websites and web applications: a bilingual portfolio, the Tabriz Metro website and a CRM platform.',
      accent: '#4c8dff', icon: 'globe',
      tags: ['Websites', 'Web apps', 'CRM', 'Bilingual'] },
    { id: 'mobile', cat: 'Mobile Applications', n: '02',
      t: 'Mobile applications',
      d: 'Android and iOS applications for business and daily use — from the Tabriz Metro offline companion to a language-learning studio.',
      accent: '#22d3ee', icon: 'zap',
      tags: ['Android', 'Kotlin', 'Flutter', 'Offline'] },
    { id: 'robotics', cat: 'Robotics & Electronics', n: '03',
      t: 'Robotics & electronics',
      d: 'Where the work started: line-following and firefighter robots, a robotic hand and machine-vision experiments.',
      accent: '#8b5cf6', icon: 'settings',
      tags: ['Robotics', 'Electronics', 'Control', 'Machine vision'] },
  ],

  projects: [
    /* ── Websites & digital products ─────────────────────────────────── */
    { id: 'web-portfolio', cat: 'Websites & Web Applications', yr: '2026',
      title: 'Personal portfolio website (this site)', img: 'cover-p-portfolio',
      desc: 'A bilingual Persian and English website with no framework dependency, an admin panel, an answering assistant and a live GitHub view.',
      stack: ['HTML', 'CSS', 'JavaScript', 'RTL', 'SEO'],
      u: 'https://github.com/saliqeek/SALAR-PORTOFOLIO' },
    { id: 'web-tabriz', cat: 'Websites & Web Applications', yr: '2026',
      title: 'Tabriz Metro — bilingual website', img: 'cover-p-tabriz-web',
      desc: 'An independent website for Line 1 of Tabriz Metro: timetable, trip planner, station guide and a 3D map of all 18 stations. Built with Astro and Three.js; fully static, no backend and no tracking.',
      stack: ['Astro', 'Three.js', 'TypeScript', 'Static'],
      u: 'https://github.com/saliqeek/tabriz-metro-website' },
    { id: 'web-vasl', cat: 'Websites & Web Applications', yr: '2026',
      title: 'VASL — intelligent CRM platform', img: 'cover-p-vasl',
      desc: 'A customer relationship management platform focused on intelligent customer management; in development.',
      stack: ['CRM', 'Web', 'HTML'],
      u: 'https://github.com/saliqeek/vasl-crm-platform' },

    /* ── Mobile applications ─────────────────────────────────────────── */
    { id: 'mob-tabriz', cat: 'Mobile Applications', yr: '2026',
      title: 'Tabriz Metro — offline companion app', img: 'cover-p-tabriz-app',
      desc: 'An offline companion for Line 1 of Tabriz Metro: next trains, line and city maps, trip planner and reminders. Persian and English, open source (MIT).',
      stack: ['Flutter', 'Dart', 'Offline', 'MIT'],
      u: 'https://github.com/saliqeek/tabriz-metro' },
    { id: 'mob-tabriz-myket', cat: 'Mobile Applications', yr: '2026',
      title: 'Tabriz Metro — Myket release', img: 'cover-p-tabriz-myket',
      desc: 'The Myket store release of the Tabriz Metro app: APK, store assets and listing page.',
      stack: ['Android', 'Myket', 'APK', 'Dart'],
      u: 'https://github.com/saliqeek/tabriz-metro-myket' },
    { id: 'mob-dilbil', cat: 'Mobile Applications', yr: '2026',
      title: 'DILBIL — language learning studio', img: 'cover-p-dilbil',
      desc: 'A smart, fully offline English learning studio for Persian speakers; built with Kotlin, Jetpack Compose, Material 3 and Room; open source (MIT).',
      stack: ['Kotlin', 'Jetpack Compose', 'Material 3', 'Room'],
      u: 'https://github.com/saliqeek/DILBIL' },

    /* ── Robotics & electronics ──────────────────────────────────────── */
    { id: 'rob-line', cat: 'Robotics & Electronics',
      title: 'Line-following robot', img: 'cover-p-line',
      desc: 'One of the first robotics projects, from age eight: electronics design and programming for a robot that follows a track.',
      stack: ['Electronics', 'Programming', 'Sensors'] },
    { id: 'rob-fire', cat: 'Robotics & Electronics',
      title: 'Firefighter robot', img: 'cover-p-fire',
      desc: 'A firefighter robot with electronics design, programming and some mechanical design; part of the early robotics work.',
      stack: ['Electronics', 'Mechanics', 'Programming'] },
    { id: 'rob-hand', cat: 'Robotics & Electronics',
      title: 'Robotic hand', img: 'cover-p-hand',
      desc: 'A robotic hand project that followed the early robotics work: mechanical design, electronics and control together.',
      stack: ['Robotics', 'Control', 'Electronics'] },
    { id: 'rob-vision', cat: 'Robotics & Electronics',
      title: 'Machine-vision experiments', img: 'cover-p-vision',
      desc: 'Early machine-vision projects: image processing for control and detection.',
      stack: ['Machine vision', 'Image processing', 'Electronics'] },
  ],

  github: {
    user: 'saliqeek',
    /* Real public repositories only. This list is the cached fallback; the page
       reads live stats and repositories from the GitHub API when it opens. */
    repos: [
      { n: 'SALAR-PORTOFOLIO', d: 'This website: a bilingual portfolio with an admin panel and an answering assistant.', l: 'HTML', c: '#e34f26', shot: 'cover-p-portfolio', u: 'https://github.com/saliqeek/SALAR-PORTOFOLIO' },
      { n: 'vasl-crm-platform', d: 'VASL — an intelligent customer relationship management platform.', l: 'HTML', c: '#e34f26', u: 'https://github.com/saliqeek/vasl-crm-platform' },
      { n: 'tabriz-metro', d: 'Tabriz Metro — offline companion for Line 1: next trains, maps, trip planner and reminders. Persian and English, open source.', l: 'Dart', c: '#00b4ab', shot: 'cover-p-tabriz-app', u: 'https://github.com/saliqeek/tabriz-metro' },
      { n: 'tabriz-metro-myket', d: 'Myket release of Tabriz Metro — APK, store assets and listing.', l: 'Dart', c: '#00b4ab', shot: 'cover-p-tabriz-myket', u: 'https://github.com/saliqeek/tabriz-metro-myket' },
      { n: 'tabriz-metro-website', d: 'Bilingual Line 1 website for Tabriz Metro built with Astro and Three.js; static and tracking-free.', l: 'TypeScript', c: '#3178c6', shot: 'cover-p-tabriz-web', u: 'https://github.com/saliqeek/tabriz-metro-website' },
      { n: 'DILBIL', d: 'DILBIL — a smart, fully offline English learning studio for Persian speakers.', l: 'Kotlin', c: '#7f52ff', shot: 'cover-p-dilbil', u: 'https://github.com/saliqeek/DILBIL' },
    ],
  },

  posts: [
    {
      cat: 'Software Architecture', t: 'How to choose an architecture before writing code',
      d: 'A practical way to choose between a monolith, a modular monolith and services — and the questions to answer before the first commit.',
      rt: 4, dt: 'Technical note', tags: ['Architecture', 'Planning', 'Systems'],
      body: [
        'Most projects do not start with an architecture choice; they start with a problem. Before choosing between a monolith, a modular monolith or services, decide what you are optimising for: delivery speed, ease of maintenance, scalability or team independence.',
        { h: 'Three questions before choosing' },
        { l: [
          'Who will maintain this code? A small team usually moves faster and more simply with a modular monolith.',
          'Where are the business boundaries? If parts change independently, clear boundaries in code matter more than the number of services.',
          'How real is the scaling need? Early scaling usually adds cost and complexity rather than speed.',
        ] },
        'A modular monolith is a good starting point for most products: one deployment, one database and clear boundaries in code. If a part later needs independent scaling or a separate release, splitting it out then has an acceptable cost.',
        'What saves an architecture is documenting decisions: why we chose this structure, which options we rejected and which constraint we accepted. Six months later, that short note prevents hours of repeated debate.',
      ],
    },
    {
      cat: 'Web Development', t: 'What does a business website really need?',
      d: 'Speed, clear structure, correct metadata, mobile layout and accessibility — without jargon, for business owners, not only developers.',
      rt: 4, dt: 'Technical note', tags: ['Web', 'SEO', 'Performance'],
      body: [
        'A business website does not need to be complex. It needs to open fast, look right on mobile and say clearly what you offer and how to get in touch.',
        { h: 'Five things that really make a difference' },
        { l: [
          'Loading speed: optimised images and lean code; every second of delay loses visitors.',
          'Clear structure: one main message per page and one clear path to the next step.',
          'Mobile layout: most visits come from phones; menus and buttons must be comfortable with a thumb.',
          'Correct metadata: title, description and a sitemap so search engines understand the page.',
          'Accessibility: enough contrast, readable text and keyboard use.',
        ] },
        'All of this can be built correctly from day one. Adding it after launch is possible, but always costs more.',
        'My advice: before choosing a technology, write down what a customer must find in the first thirty seconds. Design and code should shorten that path.',
      ],
    },
    {
      cat: 'Mobile Applications', t: 'Native app, cross-platform or web app?',
      d: 'A decision guide for business owners: cost, user access, offline needs and maintenance across Android, iOS and cross-platform apps.',
      rt: 4, dt: 'Technical note', tags: ['Android', 'iOS', 'Flutter'],
      body: [
        'Choosing the kind of app is a business decision, not only a technical one. There are three common options: native, cross-platform and web app.',
        { h: 'Where do we start?' },
        { l: [
          'A web app when the user only needs a browser, you want fast updates and the budget is limited.',
          'Cross-platform when you want both Android and iOS, you have one team and you want one codebase and one cost.',
          'Native when you need phone hardware, heavy animation or the best performance.',
        ] },
        'Plan for offline work from day one. If a user may be somewhere without internet, decide what data stays on the phone and how it syncs later. That decision affects the database and the API.',
        'Remember that publishing to an app store takes time and review. The store account, screenshots, listing text and privacy policy are part of the work, not an extra.',
      ],
    },
    {
      cat: 'AI Engineering', t: 'An AI assistant that does not make things up',
      d: 'How connecting to a trusted source, information retrieval and clear limits make an assistant useful in a real business — and where it must say “I do not know”.',
      rt: 4, dt: 'Technical note', tags: ['AI', 'RAG', 'Agents'],
      body: [
        'The biggest complaint about AI assistants is that they state wrong things with confidence. For real business use, that problem must be solved before launch.',
        { h: 'Three pillars of a trustworthy assistant' },
        { l: [
          'A trusted source: instead of relying on the model memory, the assistant retrieves answers from the organisation’s own documents and data.',
          'Clear scope: the assistant knows what it is responsible for and for which question it must say “I do not know” or hand over to a person.',
          'A link to the source: next to every answer, show the document or section it came from so the user can check it.',
        ] },
        'Retrieval-augmented generation (RAG) means answers are built from your own data. It does not need a much larger model; it needs organised, well-labelled data.',
        'Before building, define how you will measure it: a set of real questions, source fidelity and the hand-over rate to humans. An assistant that answers well but is never measured cannot be improved later.',
      ],
    },
    {
      cat: 'Business Software', t: 'From spreadsheets to a custom management system',
      d: 'How a small business moves from manual processes to a CRM, inventory or booking system without stopping daily work.',
      rt: 4, dt: 'Technical note', tags: ['CRM', 'ERP', 'Automation'],
      body: [
        'Most businesses start with spreadsheets, and that is not a bad start. Problems appear when several people work on one file at the same time, versions drift apart and nobody knows which number is right.',
        { h: 'What a painless migration looks like' },
        { l: [
          'Write down the current process first: who does what, at which stage.',
          'Start the new system with one part, for example order entry or customer follow-up.',
          'Clean and migrate existing data, and run in parallel with the old method for a few weeks.',
          'Define access and roles from day one so each person sees only their own work.',
          'Build the main reports there, so managers do not go back to spreadsheets to see the result.',
        ] },
        'A custom internal system is worth it when your process does not fit an off-the-shelf tool. If a ready tool gets the job done, using it is faster and cheaper.',
      ],
    },
    {
      cat: 'Product Development', t: 'From idea to launch: a realistic product roadmap',
      d: 'The main steps from problem discovery to deployment, the decisions that matter at each one, and the mistakes that cost the most time.',
      rt: 5, dt: 'Technical note', tags: ['Product', 'MVP', 'Delivery'],
      body: [
        'A successful product does not start with a brilliant idea; it starts with a clear problem. Before writing a single line of code, know who does what task today, how, and where it hurts.',
        { h: 'The suggested path in four stages' },
        { l: [
          'Problem discovery: talk to real users, write one clear sentence about the problem and define success.',
          'Solution design: the main user path, the feature list for version one, and leaving out what is not needed.',
          'Build the small version: the smallest version that really solves the problem — neither a demo nor half-finished.',
          'Launch and improve: ship, listen to real feedback and decide the next step from data.',
        ] },
        'The most common mistake is building every feature in version one. Each extra feature needs design, code, tests and maintenance. A smaller version reaches a real user sooner.',
        'And most important: record decisions. Why we chose this path, what we deliberately left out of version one and what we must review later. Those notes guide the next stage.',
      ],
    },
  ],

  services: [
    {
      g: 'digital',
      p: '€5k – €15k',
      i: 'code', t: 'Website & Web Application Development', feature: true,
      d: 'Corporate and personal websites, online stores, web applications and custom platforms — designed, engineered and launched.',
      f: ['Corporate & personal websites', 'E-commerce & online stores', 'Custom web applications & SaaS', 'Admin panels & customer portals', 'Responsive, multilingual and SEO-ready'],
    },
    {
      g: 'digital',
      p: '€5k – €15k',
      i: 'zap', t: 'Android & iOS Application Development',
      d: 'Native and cross-platform mobile applications for businesses and their customers.',
      f: ['Android (Kotlin, Java)', 'iOS (Swift)', 'Flutter & cross-platform apps', 'API-connected and offline-capable apps', 'Support through app-store release'],
    },
    {
      g: 'digital',
      p: '€5k – €15k',
      i: 'grid', t: 'Windows & Desktop Software',
      d: 'Desktop applications for Windows, with macOS and Linux available when the project needs them.',
      f: ['Windows desktop applications', 'Business management software', 'Data processing tools', 'Utilities and background services'],
    },
    {
      g: 'product',
      p: '€15k – €50k',
      i: 'layers', t: 'Complete Digital Product Development',
      d: 'A real product is a website, an app, a backend, a database and an admin panel together. I design and build the whole set so it works as one system — from idea to launch.',
      f: ['Website + mobile app + desktop', 'Backend, APIs & database', 'Admin panel & customer panel', 'Authentication, payments & subscriptions', 'From first sketch to launch and maintenance'],
    },
    {
      g: 'product',
      p: '€15k – €50k',
      i: 'briefcase', t: 'Business & Management Systems',
      d: 'CRM, ERP, inventory, sales, finance, HR, booking and reporting systems shaped around how the business actually works.',
      f: ['CRM & ERP systems', 'Inventory & warehouse management', 'Sales, finance & HR systems', 'Booking & appointment systems', 'Dashboards and business reporting'],
    },
    {
      g: 'product',
      p: '€15k – €50k',
      i: 'compass', t: 'E-commerce & Digital Platforms',
      d: 'Online stores, marketplaces, multi-vendor platforms and customer-facing web platforms with payments and order management.',
      f: ['Online stores & marketplaces', 'Multi-vendor platforms', 'Payment and shipping integration', 'Customer accounts & order tracking'],
    },
    {
      g: 'engineering',
      p: '€5k – €15k',
      i: 'settings', t: 'Full-Stack Development, Backend & APIs',
      d: 'The server side a product relies on: services, REST and GraphQL APIs, real-time features, authentication and integrations.',
      f: ['Node.js, Python, PHP & Go backends', 'REST, GraphQL & WebSocket APIs', 'Authentication & user management', 'Third-party integrations'],
    },
    {
      g: 'engineering',
      p: '€5k – €15k',
      i: 'chart', t: 'Database Design & Integration',
      d: 'Reliable data models, migrations and integrations between systems that have to work together.',
      f: ['Database modelling & optimisation', 'PostgreSQL, MySQL, SQL Server & NoSQL', 'Data migration & system integration', 'Reporting and data processing'],
    },
    {
      g: 'engineering',
      p: '€5k – €15k',
      i: 'shield', t: 'Cloud & Infrastructure Engineering',
      d: 'Deployment, servers and automation that keep a product fast, secure and available.',
      f: ['Linux & Windows servers', 'Docker & CI/CD pipelines', 'Cloud deployment (Cloudflare, AWS and others)', 'Monitoring, backups and maintenance'],
    },
    {
      g: 'ai',
      p: '€15k – €50k',
      i: 'sparkle', t: 'AI Development & Integration',
      d: 'AI features inside real products: assistants, agents, RAG over private data and document processing.',
      f: ['AI assistants & customer support', 'AI agents & multi-agent workflows', 'RAG and private AI systems', 'LLM integration into existing apps'],
    },
    {
      g: 'ai',
      p: '€5k – €15k',
      i: 'zap', t: 'Automation & Digital Transformation',
      d: 'Turning manual, repeated work into reliable automated processes, and connecting software to the way the business already runs.',
      f: ['Business process automation', 'Workflow and notification automation', 'Integration with existing software', 'Operational dashboards & reporting'],
    },
    {
      g: 'consulting',
      p: '€5k – €15k',
      i: 'eye', t: 'Software Architecture, Consulting & Modernisation',
      d: 'Architecture reviews, technical decisions and improvement of existing systems — with honest estimates and clear documentation.',
      f: ['Software architecture & system design', 'Technical consulting for founders & teams', 'Modernising legacy systems', 'Maintenance & continuous improvement'],
    },
  ],

  serviceGroups: [
    { id: 'digital', t: 'Web, mobile & desktop' },
    { id: 'product', t: 'Products & business systems' },
    { id: 'engineering', t: 'Engineering & infrastructure' },
    { id: 'ai', t: 'AI & automation' },
    { id: 'consulting', t: 'Architecture & consulting' },
  ],

  /* Indicative cost bands — aligned with the budget options in the contact form.
     The final number is agreed after the scope is reviewed and before work starts. */
  pricing: [
    { v: '€5k – €15k', t: 'Quick start', d: 'A website, a simple app, a small automation or a short advisory', c: '#4c8dff' },
    { v: '€15k – €50k', t: 'Complete product', d: 'Web app + mobile app + backend, a business system or an AI feature', c: '#8b5cf6' },
    { v: '€50k – €150k', t: 'Large platform', d: 'A multi-part platform, several teams and wide integration', c: '#22d3ee' },
    { v: '€150k+', t: 'Enterprise', d: 'Large organisational projects with a long-term scope and timeline', c: '#d946ef' },
  ],

  svcUi: {
    all: 'All services',
    faq: 'Frequently asked questions',
    faqP: 'What people usually ask before a project starts.',
    pricingT: 'Indicative cost bands',
    pricingP: 'These bands follow the common budget ranges. The final number is agreed after the scope and needs are reviewed, before work starts.',
    priceLabel: 'Indicative cost band',
    priceNote: 'The final number is agreed after the scope is reviewed.',
  },

  tstUi: {
    kicker: 'Documented and with permission',
    title: 'Real references, with their permission',
    cta: 'Ask for a reference in the first call',
    steps: [
      { i: 'msg', t: 'Ask in the first call', d: 'Say in the first conversation that you want a reference. Names and roles are agreed together.' },
      { i: 'pen', t: 'The person approves the text', d: 'Every sentence is shown to the person it belongs to before it is published.' },
      { i: 'shield', t: 'Published with name and role', d: 'A reference is published with name, role and company — no nicknames and no exaggeration.' },
    ],
  },

  /* No invented testimonials. Real references are added only with permission. */
  testimonials: [],

  faq: [
    { q: 'How does a project usually start?', a: 'With a short conversation about the problem or idea. If it fits, I prepare a scope and a plan. Many small projects can start right after that call.' },
    { q: 'Do you work with existing teams?', a: 'Yes. I can work on my own, alongside an in-house team, or as the technical lead who selects and coordinates specialists for a larger project.' },
    { q: 'Which technologies do you use?', a: 'Mostly React, Next.js, TypeScript, Node.js, Laravel, Python, Flutter, Kotlin and Swift, with PostgreSQL or MySQL, deployed on Linux or cloud infrastructure. The stack is chosen to fit the project, not the other way round.' },
    { q: 'Do you sign NDAs and keep projects private?', a: 'Yes. Client projects, financial work and infrastructure projects remain confidential and are not listed publicly.' },
    { q: 'Where are you based, and which time zones do you work with?', a: 'I have lived and worked in several countries for more than ten years and work remotely with teams in different time zones. Call times are agreed per project.' },
  ],
};

const DATA_EN_SRC = JSON.parse(JSON.stringify(DATA));

/* command palette index (key-based; resolved per locale) */
const CMD_BASE = [
  { gKey: 'cmdk.nav', tKey: 'pal.home', sKey: 'pal.homeD', a: 'nav:#top', i: 'home' },
  { gKey: 'cmdk.nav', tKey: 'nav.about', sKey: 'pal.aboutD', a: 'nav:#about', i: 'user' },
  { gKey: 'cmdk.nav', tKey: 'nav.skills', sKey: 'pal.skillsD', a: 'nav:#skills', i: 'layers' },
  { gKey: 'cmdk.nav', tKey: 'nav.hybrid', sKey: 'pal.hybD', a: 'nav:#hybrid', i: 'layers' },
  { gKey: 'cmdk.nav', tKey: 'nav.experience', sKey: 'pal.expD', a: 'nav:#experience', i: 'briefcase' },
  { gKey: 'cmdk.nav', tKey: 'nav.leadership', sKey: 'pal.leadD', a: 'nav:#leadership', i: 'compass' },
  { gKey: 'cmdk.nav', tKey: 'nav.work', sKey: 'pal.workD', a: 'nav:#work', i: 'grid' },
  { gKey: 'cmdk.nav', tKey: 'nav.opensource', sKey: 'pal.ghD', a: 'nav:#github', i: 'github' },
  { gKey: 'cmdk.nav', tKey: 'nav.writing', sKey: 'pal.blogD', a: 'nav:#blog', i: 'pen' },
  { gKey: 'cmdk.nav', tKey: 'nav.services', sKey: 'pal.svcD', a: 'nav:#services', i: 'sparkle' },
  { gKey: 'cmdk.nav', tKey: 'sec.testimonials', sKey: 'pal.tstD', a: 'nav:#voices', i: 'quote' },
  { gKey: 'cmdk.nav', tKey: 'nav.contact', sKey: 'pal.ctD', a: 'nav:#contact', i: 'mail' },
  { gKey: 'cmdk.act', tKey: 'pal.theme', sKey: 'pal.themeD', a: 'act:theme', i: 'moon' },
  { gKey: 'cmdk.act', tKey: 'pal.lang', sKey: 'pal.langD', a: 'act:lang', i: 'globe' },
  { gKey: 'cmdk.act', tKey: 'pal.ai', sKey: 'pal.aiD', a: 'act:ai', i: 'sparkle' },
  { gKey: 'cmdk.act', tKey: 'pal.cv', sKey: 'pal.cvD', a: 'act:resume', i: 'download' },
  { gKey: 'cmdk.act', tKey: 'pal.copy', sKey: 'pal.copyD', a: 'act:email', i: 'mail' },
  { gKey: 'cmdk.act', tKey: 'pal.admin', sKey: 'pal.adminD', a: 'act:admin', i: 'shield' },
];
/* rebuilt whenever the locale changes so search matches what is on screen */
function buildCmdIndex(T) {
  const t = T || (k => k);
  const idx = CMD_BASE.map(c => ({ ...c, g: t(c.gKey), t: t(c.tKey), s: t(c.sKey) }));
  DATA.projects.forEach(p => idx.push({
    g: t('cmdk.cs'), t: p.title,
    s: (p.stack || []).slice(0, 3).join(' · '),
    a: p.cs ? 'case:' + p.id : 'nav:#work', i: 'grid',
  }));
  DATA.posts.forEach((p, i) => idx.push({
    g: t('cmdk.wr'), t: p.t, s: p.cat + ' · ' + p.rt + ' ' + t('blog.min'), a: 'post:' + i, i: 'pen',
  }));
  return idx;
}
let CMD_INDEX_LIVE = [];

