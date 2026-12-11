# Single source for the portfolio content. build.py turns this into index.html + data.js.
# Every figure below comes from Master CV / projects.json / project READMEs / CHANGELOG.

WB_URL = "https://github.com/moloyb301-eng/wreckbox-releases/tree/windows-native"

# QA work samples (pages live in qa-samples/); shown on the QA view only
QA_SAMPLES = [("Sample bug report", "qa-samples/bug-report.html"), ("Test plan", "qa-samples/test-plan.html"), ("Test cases", "qa-samples/test-cases.html")]
AVAIL = "Open to software roles · Ahmedabad · can join immediately"
AVAIL_QA = "Open to QA roles, manual and automation · Ahmedabad · can join immediately"
# Automated tests, counted 2026-10-28 from the real suites (list/collect modes; method in PROGRESS.md).
TESTS = dict(pm=354, unigen=653, focus=46, netrisk=44, ciba=31, khaata=24)
TEST_TOTAL = sum(TESTS.values())            # 1,152
TEST_FLOOR = f"{TEST_TOTAL // 100 * 100:,}+"  # "1,100+": a true lower bound for headlines

ROLES = {
    "all": dict(
        label="All", short="All",
        headline="Software engineer · QA · Systems · Web · AI/ML",
        tagline="I build software, test it hard, and make it run well on cheap PCs.",
        avail=AVAIL, cv="QA",
        summary="MCA graduate (2026) who tests software for a living, writes native C++ for weak Windows PCs, builds full-stack web apps and has trained CNN image-search models. Pick a role above and the route re-orders to what matters for it.",
        blocks=["experience", "projects"],
        jobs=["zentrax", "pheme", "technotask"],
        projects=["wreckbox", "pm", "dasvis", "dasidm", "unigen", "netrisk", "ciba", "focus", "khaata"],
        groups=["testing", "systems", "web", "ai", "delivery"],
        panels=["memory", "tests", "paint", "cpu"],
        primary=[],
    ),
    "qa": dict(
        label="QA", short="QA",
        headline="Software QA Engineer | Manual & Automated Testing — Web, Android & Windows Desktop Applications",
        tagline="I find the bugs before your users do.",
        avail=AVAIL_QA, cv="QA",
        summary=f"I'm a QA tester and MCA graduate (2026). At Zentrax Solutions I test an intercity cab-sharing platform, its Android app, web admin panel and APIs: I write test cases, log bugs in JIRA with clear steps to reproduce, and retest fixes before each release. In my own projects I've written {TEST_FLOOR} automated tests, mostly with Playwright and pytest, run in CI on every change.",
        blocks=["experience", "projects"],
        jobs=["zentrax", "technotask", "pheme"],
        projects=["pm", "dasidm", "unigen", "wreckbox", "dasvis", "focus", "netrisk", "ciba", "khaata"],
        groups=["testing", "delivery", "systems", "web", "ai"],
        panels=["tests", "paint", "cpu", "memory"],
        primary=["zentrax"],
    ),
    "systems": dict(
        label="Systems", short="Systems",
        headline="Software Engineer — C++20 · Windows · Direct3D 11 · Real-Time Audio & Graphics",
        tagline="I build fast, good-looking software that still runs well on old, cheap PCs.",
        avail=AVAIL, cv="Systems",
        summary="Software engineer (MCA, 2026) who builds native software that stays fast on weak hardware. I rewrote a DJ-library app as a single native C++20 / Win32 / Direct2D executable (first paint in about 0.1 s, 0% idle CPU, about 43 MB of RAM) and built DasVis, a Direct3D 11 music visualizer that analyses each song's structure and runs at about 5% of one CPU core on GPUs back to feature level 10_0. I'm most at home where software meets devices: low-latency audio over WASAPI, GPU timing, Windows device and radio APIs, and network protocols implemented byte for byte. Everything I ship has tests and CI.",
        blocks=["projects", "experience"],
        jobs=["zentrax", "pheme", "technotask"],
        projects=["wreckbox", "dasvis", "dasidm", "unigen", "pm", "netrisk", "focus", "ciba", "khaata"],
        groups=["systems", "testing", "delivery", "web", "ai"],
        panels=["memory", "paint", "cpu", "tests"],
        primary=[],
    ),
    "web": dict(
        label="Web", short="Web",
        headline="Full-Stack Developer — JavaScript/TypeScript, PHP, Python, PostgreSQL/Supabase",
        tagline="I build web apps end to end: data, backend, UI and tests.",
        avail=AVAIL, cv="Web",
        summary="I'm a full-stack developer who has worked in PHP/CodeIgniter, JavaScript/TypeScript (Next.js, React) and Python (FastAPI, Flask). I built and deployed an offline-first project manager on Supabase/PostgreSQL with a Windows desktop app (Tauri), and a Next.js recipe platform with a signature motion system. I'm comfortable owning a feature end to end: data model, backend, UI, motion and tests.",
        blocks=["experience", "projects"],
        jobs=["technotask", "zentrax", "pheme"],
        projects=["pm", "ciba", "focus", "khaata", "dasidm", "unigen", "wreckbox", "dasvis", "netrisk"],
        groups=["web", "delivery", "testing", "systems", "ai"],
        panels=["tests", "memory", "paint", "cpu"],
        primary=["technotask"],
    ),
    "ai": dict(
        label="AI/ML", short="AI/ML",
        headline="Python Developer — Computer Vision (CNN Image Search) and Network Risk Modelling",
        tagline="I train models and ship them as tested Python.",
        avail=AVAIL, cv="AI",
        summary="I'm an MCA graduate. In an IBM-partnered internship I built an AI visual search engine for e-commerce: CNN feature extraction and image similarity, with TensorFlow/Keras and OpenCV. I also built NetRisk AI, a home-network risk assessment tool whose per-device anomaly model learns how often each port is open, running unattended on a 4 GB laptop. I write tested Python (pytest, mocks) and ship with CI.",
        blocks=["experience", "projects"],
        jobs=["pheme", "zentrax", "technotask"],
        projects=["netrisk", "dasvis", "wreckbox", "dasidm", "unigen", "pm", "focus", "ciba", "khaata"],
        groups=["ai", "web", "systems", "testing", "delivery"],
        panels=["tests", "cpu", "memory", "paint"],
        primary=["pheme"],
    ),
}

NAMES = {
    "dasidm": "DasIDM",
    "wreckbox": "WreckBox for Windows", "dasvis": "DasVis", "pm": "Project Manager", "focus": "Focus",
    "ciba": "Ciba Library", "khaata": "Khaata", "unigen": "Unigen Manager", "netrisk": "NetRisk AI",
    "smartthings": "SmartThings A/C", "zentrax": "Zentrax Solutions", "pheme": "Pheme Software",
    "technotask": "Technotask", "numbers": "By the numbers", "releases": "Shipping log",
    "skills": "Skills", "summit": "Summit", "base": "Base",
}

SHORT = {"wreckbox": "WreckBox", "pm": "Project Manager", "unigen": "Unigen", "netrisk": "NetRisk AI",
         "zentrax": "Zentrax", "pheme": "Pheme", "technotask": "Technotask"}

# (from, to, why, quiet)  quiet = shown on hover/focus and in "Related", not drawn as a standing cable
LINKS = [
    ("pm", "dasidm", "Both Windows apps use Tauri to connect the desktop interface to Rust.", True),
    ("wreckbox", "dasvis", "DasVis was spun out of WreckBox's visualizer.", False),
    ("ciba", "focus", "Focus reuses Ciba's design tokens and motion.", False),
    ("pm", "rel:pm-0.2.1", "The Tauri desktop app shares the web UI. Release desktop-v0.2.1.", False),
    ("unigen", "netrisk", "Both work on devices and networks: Wi-Fi and Bluetooth adapters, and the devices on a home network.", False),
    ("netrisk", "smartthings", "Same ground: devices on a home network.", False),
    ("pheme", "netrisk", "Applied ML again: CNN image search at Pheme, an anomaly model here.", False),
    ("zentrax", "numbers", "The test counts behind the QA work.", False),
    ("technotask", "pm", "Technotask's PHP/CodeIgniter work is the stack of Project Manager v1.", True),
] + [("zentrax", p, "Testing habits from the QA job: this project ships with automated tests.", True)
     for p in ["wreckbox", "dasvis", "pm", "focus", "ciba", "khaata", "unigen", "netrisk"]]

# id, label, group, uses
SKILLS = [
    ("playwright", "Playwright", "testing", ["pm", "unigen", "ciba"]),
    ("pytest", "pytest", "testing", ["unigen", "focus", "netrisk"]),
    ("phpunit", "PHPUnit", "testing", ["pm"]),
    ("vitest", "Vitest", "testing", ["ciba"]),
    ("ctest", "CTest", "testing", ["wreckbox", "dasvis"]),
    ("manual", "Manual & exploratory testing", "testing", ["zentrax", "unigen"]),
    ("jira", "JIRA bug reports", "testing", ["zentrax"]),
    ("android", "Android testing (ADB)", "testing", ["zentrax"]),
    ("regression", "Regression & smoke testing", "testing", ["zentrax", "wreckbox", "pm", "dasidm"]),
    ("cpp", "C++20", "systems", ["wreckbox", "dasvis"]),
    ("win32", "Win32 · Direct2D", "systems", ["wreckbox"]),
    ("d3d", "Direct3D 11 · HLSL", "systems", ["dasvis"]),
    ("audio", "WASAPI · low-latency audio", "systems", ["wreckbox"]),
    ("dsp", "FFT · DSP · beat tracking", "systems", ["wreckbox", "dasvis"]),
    ("windev", "SetupAPI · WLAN · WinRT", "systems", ["unigen"]),
    ("cmake", "CMake · vcpkg", "systems", ["wreckbox", "dasvis"]),
    ("js", "JavaScript · TypeScript", "web", ["pm", "ciba", "technotask"]),
    ("react", "Next.js · React", "web", ["ciba"]),
    ("php", "PHP · CodeIgniter", "web", ["technotask", "pm"]),
    ("python", "Python", "web", ["unigen", "focus", "khaata", "netrisk", "pheme"]),
    ("fastapi", "FastAPI · Flask", "web", ["focus", "khaata"]),
    ("postgres", "PostgreSQL · Supabase", "web", ["pm", "ciba"]),
    ("sqlite", "SQLite · MySQL", "web", ["focus", "netrisk", "technotask"]),
    ("tauri", "Tauri · Rust", "web", ["pm", "dasidm"]),
    ("anime", "anime.js", "web", ["ciba", "focus", "unigen"]),
    ("three", "three.js", "web", ["ciba"]),
    ("cnn", "CNN · TensorFlow · Keras", "ai", ["pheme"]),
    ("opencv", "OpenCV · computer vision", "ai", ["pheme"]),
    ("anomaly", "Probabilistic anomaly detection", "ai", ["netrisk"]),
    ("nmap", "nmap · network scanning", "ai", ["netrisk"]),
    ("ci", "GitHub Actions CI/CD", "delivery", ["pm", "wreckbox", "focus"]),
    ("git", "Git · code review · Agile", "delivery", ["technotask"]),
]
GROUPS = {"testing": "Testing", "systems": "Systems & graphics", "web": "Web & data",
          "ai": "AI / ML", "delivery": "Delivery"}

RELEASES = [
    dict(id="pm-0.2.1", project="pm", tag="desktop-v0.2.1", date="2026-10-05", label="Oct 5",
         what="Project Manager desktop app (Tauri), signed auto-updates, browser sign-in.",
         url="https://github.com/ApurvDas/project-manager/releases/tag/desktop-v0.2.1"),
    dict(id="wb-0.1.0", project="wreckbox", tag="v0.1.0", date="2026-10-07", label="Oct 7",
         what="First build of the native C++ / Direct2D rewrite: library, BPM and key analysis, imports, player, visualizer.",
         url=WB_URL),
    dict(id="wb-0.7.0", project="wreckbox", tag="v0.7.0", date="2026-10-09", label="Oct 9",
         what="Roughly half the memory after scrolling a big library (about 92 to 50 MB).", url=WB_URL),
    dict(id="wb-0.7.6", project="wreckbox", tag="v0.7.6", date="2026-10-15", label="Oct 15",
         what="A web player, and two new DasVis scenes: Journey and Score.", url=WB_URL),
    dict(id="unigen-1.0.7", project="unigen", tag="v1.0.7", date="2026-10-18", label="Oct 18",
         what="Unigen Manager, one 33 MB .exe with no installer.",
         url="https://github.com/ApurvDas/unigen-manager/releases/tag/v1.0.7"),
]

# chart panels: only figures from the CV / READMEs
PANELS = {
    "tests": dict(title="Automated tests by project", unit="tests", total=f"{TEST_TOTAL:,} automated tests across six projects",
                  max=TESTS["unigen"], bars=[
        ("pm", "Project Manager", TESTS["pm"], f"{TESTS['pm']}", "v2: 60 Playwright E2E + 32 API permission; v1: 18 Playwright + 244 PHPUnit"),
        ("unigen", "Unigen Manager", TESTS["unigen"], f"{TESTS['unigen']}", "pytest: unit, API contract and Playwright UI tests; 20 more hardware checks run on demand"),
        ("focus", "Focus", 46, "46", "pytest"),
        ("netrisk", "NetRisk AI", 44, "44", "unit tests with mocks"),
        ("ciba", "Ciba Library", 31, "31", "27 Vitest + 4 Playwright E2E"),
        ("khaata", "Khaata", 24, "24", "including 8 security tests"),
    ], foot="Plus 12 CTest suites in WreckBox (690+ assertions) and GPU rendering, determinism and photosensitivity tests in DasVis."),
    "memory": dict(title="Memory", unit="MB", max=315, bars=[
        ("wreckbox", "WreckBox at rest", 43, "~43 MB", ""),
        ("dasvis", "DasVis at the low tier", 20, "+20 MB", ""),
        ("pm", "Project Manager desktop, idle", 170, "~170 MB", ""),
        (None, "Chrome, same task (reference)", 315, "~315 MB", ""),
    ], foot=""),
    "paint": dict(title="First paint", unit="ms", max=300, bars=[
        ("wreckbox", "WreckBox, measured 105–147 ms", 147, "≤147 ms", ""),
        (None, "Budget I set", 300, "300 ms", ""),
    ], foot="Searching 5,000 tracks takes 0.8 ms."),
    "cpu": dict(title="CPU", unit="% of one core", max=10, bars=[
        ("wreckbox", "WreckBox idle (no frame loop)", 0, "0%", ""),
        ("dasvis", "DasVis, low tier", 5, "~5%", ""),
    ], foot="Project Manager desktop: idle CPU time cut from ~320 ms to under 64 ms per 10 s."),
}

IMG = {}  # filled by build.py from the webp headers

STATIONS = {
 "dasidm": dict(
    kind="Systems · Windows desktop", name="DasIDM",
    lead="A Windows download manager for files, videos and torrents. Start a download in Firefox, pause it in DasIDM and pick up where you left off.",
    tags=["Rust", "Tauri 2", "Svelte 5", "Firefox WebExtension"],
    stats=[("32", "", "maximum connections per file", 0), ("2", "s", "between progress saves", 0)],
    links=[("Download for Windows", "https://github.com/ApurvDas/dasidm/releases/latest"),
           ("Firefox add-on", "https://addons.mozilla.org/firefox/addon/9c9e5ee628b94892b981/"),
           ("Source on GitHub", "https://github.com/ApurvDas/dasidm")],
    shots=["dasidm-main"],
    case=dict(
      problem="Long downloads can stall near the end or lose progress when a connection drops.",
      limits="Firefox needs to hand off a download even when the desktop app is closed. Completed torrent files must be ready to open immediately.",
      built=["Idle connections take over part of the largest remaining range.", "Pick individual files from a torrent or magnet link and watch their progress.", "The Firefox add-on waits for DasIDM to accept a download before releasing it."],
      numbers=["Each file can use 1 to 32 connections. Progress is saved every 2 seconds."],
      testing=["Verified that a Firefox download starts DasIDM from a fully closed state.", "Added regression coverage for repeated Firefox downloads and Windows file locks after torrent completion."]),
 ),
 "wreckbox": dict(
    kind="Systems · Native C++", name="WreckBox for Windows",
    lead="A native C++ rewrite of the WreckBox DJ-library app, built for weak Windows PCs.",
    tags=["C++20", "Win32", "Direct2D", "libVLC", "WASAPI", "projectM", "CMake / vcpkg"],
    stats=[("0.1", "s", "first paint (105–147 ms, 300 ms budget)", 1), ("43", "MB", "RAM at rest", 0), ("0", "%", "idle CPU, no frame loop", 0)],
    links=[("Download & notes", WB_URL)],
    shots=["wreckbox-library", "wreckbox-track-analysis", "wreckbox-visualizer"],
    case=dict(
      problem="WreckBox keeps a DJ's music in one library, works out BPM, key and energy for every track and tags the files. It is an app by another developer (moloyb301-eng); this is my native rewrite of it, aimed at old, cheap Windows PCs.",
      limits="Weak hardware, a 300 ms first-paint budget, and no frame loop, so nothing runs when nothing changes.",
      built=["One native executable (Win32, Direct2D).",
             "Ported the Rust audio-analysis engine (tempo, key, energy) to C++ with my own SSE2 FFT, computed frame by frame so a 5-minute track needs no spectrogram in memory. Results match the Rust engine on every file both can read.",
             "Low-latency playback: libVLC into a 0.25 s ring, miniaudio / WASAPI at 20 ms periods, and a sample-accurate \"heard\" clock that keeps visuals on the beat, with automatic Bluetooth latency compensation.",
             "The Soulseek peer-to-peer protocol, natively (server, peers, relayed transfers), with 28 messages verified byte for byte against a reference implementation."],
      numbers=["First paint in 105–147 ms against a 300 ms budget; search across 5,000 tracks in 0.8 ms.",
               "0% idle CPU and about 43 MB of RAM at rest.",
               "Memory after scrolling roughly halved (about 92 to 50 MB) by fixing GPU brush retention and moving to the Windows segment heap."],
      testing=["12 CTest suites (690+ assertions); CI builds, tests, smoke-tests and packages each release.",
               "Smoke testing caught a crash on every app exit (2 root causes fixed).",
               "Compatibility testing of 18 audio formats found 3 audio defects, each locked in with a regression test."]),
 ),
 "dasvis": dict(
    kind="Systems · Direct3D 11", name="DasVis",
    lead="A Direct3D 11 music visualizer that follows the song: build-ups, drops and cover colours. Spun out of WreckBox.",
    tags=["C++20", "Direct3D 11 (feature level 10_0)", "HLSL", "Media Foundation"],
    stats=[("5", "%", "of one CPU core", 0), ("20", "MB", "extra RAM at the low tier", 0), ("15", "", "GPU scenes", 0)],
    links=[("Source on GitHub", "https://github.com/ApurvDas/dasvis")],
    shots=["dasvis-trails", "dasvis-chrome", "dasvis-organic", "dasvis-tunnel"],
    case=dict(
      problem="Most visualizers only react to the sound that is playing. DasVis maps the song first, so the visuals can anticipate build-ups and drops.",
      limits="Runs on GPUs back to Direct3D 11 feature level 10_0 (about 2008 hardware), pixel shaders only. Big flashes are held to 3 a second.",
      built=["Streaming song analysis (STFT, harmonic-percussive separation, dynamic-programming beat tracking, novelty-based section detection) maps beats, build-ups and drops in about 4–6 s using about 6 MB.",
             "15 GPU scenes, including stable-fluids, reaction-diffusion and a one-million-star galaxy, all as pixel shaders on ping-pong textures.",
             "Quality tier and render scale chosen from GPU timestamp queries.",
             "Frame-exact H.264 video export through Media Foundation, Spout GPU texture sharing, and WLED LED-strip control over realtime UDP."],
      numbers=["About 5% of one CPU core and +20 MB of RAM at the low tier.", "Song map in about 4–6 s using about 6 MB."],
      testing=["Automated GPU rendering tests on a software renderer (WARP).",
               "Determinism tests: same input, bit-identical frames.",
               "A photosensitivity (accessibility) test for the flash limiter."]),
 ),
 "pm": dict(
    kind="Web · Full-stack", name="Project Manager",
    lead="A project manager that works offline: Kanban board, roles, comments, time tracking. Live on the web and as a Windows desktop app.",
    tags=["Supabase / PostgreSQL (RLS)", "JavaScript", "Tauri (Rust)", "Playwright", "PHPUnit", "GitHub Actions"],
    stats=[("354", "", "automated tests (v1 and v2)", 0), ("170", "MB", "desktop app idle (Chrome ~315 MB)", 0), ("64", "ms", "idle CPU per 10 s, down from ~320", 0, "<")],
    links=[("Live app", "https://apurvdas.github.io/project-manager/"), ("Desktop download", "https://github.com/ApurvDas/project-manager/releases/latest"), ("Source on GitHub", "https://github.com/ApurvDas/project-manager")],
    shots=["projectmanager-dashboard", "projectmanager-board", "projectmanager-board-dark", "projectmanager-task-detail", "projectmanager-analytics"],
    case=dict(
      problem="A PHP project manager (v1: PHP 8.3, CodeIgniter 4, MySQL) rebuilt as a live app on Supabase and GitHub Pages, plus a Windows desktop app.",
      limits="Free hosting and unreliable networks, so it has to work offline and merge edits safely.",
      built=["Projects, a role ladder (owner / manager / member / viewer), tasks with multiple assignees, a drag-and-drop Kanban board, tags, checklists, comments, notifications and an activity log.",
             "An offline-first sync engine: an IndexedDB copy plus an outbox replayed through server RPCs, with per-field conflict merging and data wiped on sign-out.",
             "A Tauri Windows desktop app with tray, notifications, browser sign-in and signed auto-updates, released through a GitHub Actions pipeline."],
      numbers=["About 170 MB idle for the desktop app against about 315 MB for Chrome.",
               "A fix cut idle CPU time from ~320 ms to under 64 ms per 10 s."],
      testing=["60 Playwright end-to-end tests covering offline editing, conflict merging, live sync and sign-out data wiping.",
               "32 role-based API permission tests across 6 user roles; a responsive sweep of 20 screen sizes × 5 pages; a performance regression test guarding the CPU fix.",
               "v1 had 244 PHPUnit tests covering authorization, output escaping, XSS, CSRF, IDOR and mass assignment."]),
 ),
 "focus": dict(
    kind="Web · Python", name="Focus",
    lead="A motion-first focus app: Pomodoro timer, reminders, focus tasks and streak stats.",
    tags=["Python", "FastAPI", "Jinja2", "SQLite", "anime.js", "pytest"],
    stats=[("46", "", "pytest tests, run in CI", 0), ("0", "", "build steps", 0)],
    links=[("Project page", "https://apurvdas.github.io/focus-timer/"), ("Source on GitHub", "https://github.com/ApurvDas/focus-timer")],
    shots=["focus-timer-light", "focus-timer-dark", "focus-tasks-light", "focus-reminders-light", "focus-stats-dark"],
    case=dict(
      problem="Grown from a small desktop reminder app into a focus web app.",
      limits="One process, a single user and no login. Notifications fire only while a Focus tab is open (a known ceiling).",
      built=["A Pomodoro timer with an animated countdown ring and tweened digits; finished sessions are logged and trigger a browser notification.",
             "Reminders with once / daily / weekly recurrence and snooze; focus tasks to log time against.",
             "Stats: today's focus, day streak, totals and a 7-day chart. Design tokens and motion are ported from Ciba Library."],
      numbers=["46 pytest tests."],
      testing=["The timer and reminder logic live in pure, tested modules; 46 pytest tests run in GitHub Actions CI."]),
 ),
 "ciba": dict(
    kind="Web · Next.js", name="Ciba Library",
    lead="A motion-first community recipe site, with animation at the centre of the design.",
    tags=["Next.js 16", "React 19", "TypeScript", "Prisma", "PostgreSQL", "Auth.js", "anime.js", "react-three-fiber"],
    stats=[("31", "", "tests: 27 Vitest + 4 Playwright E2E", 0), ("4", "", "signature animations", 0)],
    links=[("Source on GitHub", "https://github.com/ApurvDas/ciba-library")],
    shots=["ciba-home-light", "ciba-home-dark", "ciba-browse", "ciba-recipe-detail"],
    case=dict(
      problem="A recipe website where motion is a feature, not decoration.",
      limits="Every animation has to be motivated by feedback, hierarchy or reveal, and collapse gracefully under reduced motion.",
      built=["A full-stack Next.js (App Router) site over Prisma and PostgreSQL, with Auth.js (email + Google OAuth, JWT sessions, bcrypt).",
             "An anime.js motion system: a live servings scaler, FLIP grid re-layout, an add-to-cart flight and a react-three-fiber WebGL hero, with light/dark and reduced-motion support.",
             "Browse filtering, ratings and comments, a follows / activity feed and a per-user shopping list."],
      numbers=["27 Vitest unit tests and 4 Playwright E2E tests."],
      testing=["27 Vitest unit tests and 4 Playwright end-to-end tests."]),
 ),
 "khaata": dict(
    kind="Web · Python", name="Khaata",
    lead="An Indian expense tracker: income and spending by category, in ₹ with DD-MM-YYYY dates.",
    tags=["Python", "Flask", "Jinja", "Tailwind CSS", "Tkinter"],
    stats=[("24", "", "tests", 0), ("8", "", "of them security tests", 0), ("2", "", "front ends: web and desktop", 0)],
    links=[("Source on GitHub", "https://github.com/ApurvDas/BudgetApplication")],
    shots=["khaata-dashboard", "khaata-transactions", "khaata-budgets", "khaata-insights"],
    case=dict(
      problem="A multi-user expense tracker in rupees, with Indian date format.",
      limits="Each account's data stays in its own folder; an import that fails validation is rejected whole.",
      built=["A Flask web app and a Tkinter desktop app sharing UI-agnostic ledger logic through a common core module.",
             "Dashboards (net balance, spending donut, cash-flow charts), per-category budgets and insights.",
             "CSV / XLSX import and export with strict validation; hashed-password accounts with CSRF-protected forms; every flow works without JavaScript."],
      numbers=["24 tests, 8 of them security tests."],
      testing=["24 tests including 8 security tests."]),
 ),
 "unigen": dict(
    kind="Systems · Windows tools", name="Unigen Manager",
    lead="A Wi-Fi 6 and Bluetooth manager for the Unigen USB dongle and MediaTek cards: dark UI, live charts, always-on tray widget.",
    tags=["Python", "ctypes (SetupAPI, WLAN API)", "WinRT", "pywebview + WebView2", "anime.js", "pytest", "Playwright"],
    stats=[("33", "MB", "one .exe, no installer", 0), ("3", "s", "to move Wi-Fi between adapters", 0), ("653", "", "pytest tests", 0)],
    links=[("Download .exe", "https://github.com/ApurvDas/unigen-manager/releases/latest/download/UnigenManager.exe"), ("Source on GitHub", "https://github.com/ApurvDas/unigen-manager")],
    shots=["unigen-wifi", "unigen-bluetooth", "unigen-speed", "unigen-traffic", "unigen-widget"],
    case=dict(
      problem="Run a USB Wi-Fi 6 + Bluetooth dongle and a laptop's built-in card side by side, and move Wi-Fi and Bluetooth between them from one window. An unofficial, independent app.",
      limits="System-changing actions on real hardware, so it needs an unplug / replug watchdog and rollback on failure. Ships as one executable, no installer.",
      built=["Switches radios and devices through SetupAPI and the WLAN API; Wi-Fi moves in about 3 s with no driver restart.",
             "Reads device battery levels from Windows device properties.",
             "One dark-mode window with live charts and an always-on tray widget (pywebview + WebView2, anime.js)."],
      numbers=["One 33 MB executable; Wi-Fi moves between adapters in about 3 s."],
      testing=["653 pytest tests: unit, API contract and Playwright UI tests in Microsoft Edge, plus 20 read-only hardware checks that run on demand against the real adapters.",
               "A 24-case manual test checklist for system-changing actions.",
               "Releases diagnosed from the app's own log and the Windows event log."]),
 ),
 "netrisk": dict(
    kind="AI/ML · Python", name="NetRisk AI",
    lead="Course project: home-network risk assessment that runs unattended on a 4 GB laptop. No LLM, alerts only.",
    tags=["Python (standard library only)", "SQLite", "nmap", "Windows Task Scheduler"],
    stats=[("200", "", "TCP ports scanned per device", 0), ("6", "h", "between unattended scans", 0), ("44", "", "unit tests", 0)],
    links=[],
    shots=["netrisk-report-top", "netrisk-report-findings"],
    case=dict(
      problem="Course project for AI Powered Cybersecurity Network Architecture and Threat Mitigation (MCA): find how risky a home network is, and notice when it changes. The screenshots use sample data.",
      limits="A 4 GB laptop, unattended, standard library only. Alerts only: it never changes the network, pins the home network on first run and skips any other network.",
      built=["Finds every device on the subnet and scans the top 200 TCP ports with versions, plus a UDP probe for SNMP and UPnP, every 6 hours.",
             "Scores each finding by likelihood × impact into device and network risk (Low to Critical).",
             "An anomaly model learns how often each port is open on each device and flags scans far more surprising than that device's history (it starts after 20 scans).",
             "A SQLite history (new devices, newly opened ports), a self-contained HTML report with fix steps, and a Windows notification only for High / Critical or unusual findings."],
      numbers=["Top 200 TCP ports, every 6 hours, on a 4 GB laptop."],
      testing=["44 unit tests with mocks."]),
 ),
}

JOBS = {
 "zentrax": dict(kind="Apr 2026 – Present", name="Zentrax Solutions LLP", lead="QA Tester & Product Contributor (Part-Time)",
    links=QA_SAMPLES,
    stats=[("8", "", "backoffice defects in one test cycle (3 High)", 0)],
    bullets=["Perform manual functional, regression, exploratory and UI/UX testing of an intercity cab-sharing platform: the Android app, the web admin panel (backoffice) and its backend APIs.",
             "Reported 8 backoffice defects in one test cycle (3 High priority) covering navigation, CSV export data integrity and UI layout.",
             "Write test plans, test cases and test scenarios from feature requirements; retest fixes and verify bugs before each release.",
             "Log bug reports in JIRA with steps to reproduce, expected vs actual results, severity and priority, and track them through the bug life cycle.",
             "Test Android builds on devices and emulators with Android Studio and ADB across screen sizes.",
             "Contribute to requirements analysis and product brainstorming on features, flows and improvements, collaborating with developers and the product team."]),
 "pheme": dict(kind="Jan 2026 – May 2026 · Remote", name="Pheme Software Pvt. Ltd.", lead="AI / ML Intern (Remote Mentoring Program) · IBM Platinum Business Partner",
    stats=[],
    bullets=["Built \"AI Visual Search Engine for E-Commerce\", an image-based product search system using CNN feature extraction and image similarity matching in Python.",
             "Trained and fine-tuned Convolutional Neural Network (CNN) models to improve visual search relevance and retrieval accuracy.",
             "Applied deep learning and computer vision (TensorFlow/Keras, OpenCV) to a real-world e-commerce use case, mentored by Mr. Krishna K."]),
 "technotask": dict(kind="May 2023 – Jun 2024 · Bhopal", name="Technotask Business Solutions", lead="Web Developer Intern",
    stats=[],
    bullets=["Developed and maintained web applications using PHP, CodeIgniter (MVC), HTML5, CSS3, JavaScript and MySQL.",
             "Contributed to the company HRMS portal supporting employee records and management workflows.",
             "Improved system stability and sped up issue resolution with structured logging; worked in Agile sprints with Git and code reviews."]),
}

SHOT_PROJECT = {  # shots.json "project" -> station id (shots are matched by file name prefix in build.py)
}
