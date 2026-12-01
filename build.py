#!/usr/bin/env python3
"""Writes the site's HTML from the content below. Run: python3 build.py  (needs Pillow, to read picture sizes)
The output (index.html, contact.html, 404.html, work/*.html, sitemap.xml, robots.txt) is committed and served
as is by GitHub Pages."""
from html import escape as e
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).parent
SITE = "https://royalenite.github.io"
EMAIL = "hello@waldre.co.za"
GITHUB = "https://github.com/RoyaleNite"
YEAR = 2026

# ---------------------------------------------------------------- projects
WORK = [
    dict(
        slug="shifties", name="Shifties", kind="Rostering & bookings", year="2026",
        lede="Staff rostering, clock-in, leave and bookings for restaurants, guest houses and schools, billed monthly in rand.",
        link=("shifties.co.za", "https://shifties.co.za"), source="Closed, a commercial product",
        shot=("shifties-roster.jpg", "A week's staff roster made by Shift Scatter, with shift times and days off"),
        card="The roster, clock-in and bookings in one place.",
        features=[
            ("Shift Scatter", "Builds the week's roster for you within a wage budget, and respects leave, days off, half days, overtime, minimum staff and rest between shifts."),
            ("Clock-in", "An installable clock-in app and a kiosk mode for a shared tablet: staff clock in with their ID, no login needed."),
            ("Leave and closures", "Leave requests with approval, public holidays and closures that the roster already knows about."),
            ("Bookings", "A public booking page and a bookings screen for the team."),
            ("Budget and forecast", "A turnover target, the wage cost so far and a forecast of where the period will end."),
            ("Schools", "A schools mode with timetables, teachers, subjects and relief cover."),
        ],
        prose=[
            "Shifties is a product I design, build, host and support. A business signs up, adds its people and shifts, and has a roster the same afternoon; there is a demo with a seeded restaurant to try first.",
            "The front end is React and TypeScript; the API is Django with Celery for the background work (roster generation, reminders, reports), PostgreSQL, and Docker, deployed from CI.",
        ],
        stack=["React 19", "TypeScript", "Vite", "Tailwind", "Django", "Django REST", "Celery", "Redis", "PostgreSQL", "Docker"],
        gallery=[("shifties-dashboard.jpg", "The dashboard: team size, shifts this period and hours per day"),
                 ("shifties-control.jpg", "Control panel: today's staff, and who's on shift right now"),
                 ("shifties-budget.jpg", "Budgeting: the turnover target and the projection for the period"),
                 ("shifties-attendance.jpg", "Time & attendance: every clock-in, with anything unusual flagged")],
    ),
    dict(
        slug="seqwence", name="Seqwence", kind="Desktop video editor", year="2026",
        lede="A video editor that runs on your own PC: a multi-track timeline, effects, motion tracking, captions and lossless exports.",
        link=None, source="Source-available (FSL-1.1-MIT)",
        shot=("seqwence-editor.jpg", "The Seqwence editor: library, monitor, timeline and effect controls"),
        card="Edit, track and export, all on your own PC.",
        features=[
            ("A multi-track editor", "Clips, transitions, resizable track lanes, guides with snapping, and a second monitor that shows the clips as they were shot."),
            ("Effects that export as previewed", "Colour and light, glow, green screen, camera shake, flash, RGB split, zoom punch, plus OpenFX, frei0r and LV2 plugins."),
            ("Motion tracking", "Draw a box and an AI tracker follows the object, checking every frame against your box; Track & follow keeps it centred."),
            ("Captions", "Speech to text, including Afrikaans and English mixed, with animated words and text presets."),
            ("Lossless exports", "Exports on the GPU (NVENC), checked frame by frame against the source."),
            ("A Windows installer", "Everything included, a first-run setup, and signed updates that always ask first."),
        ],
        prose=[
            "Seqwence started as a tool to trim and export game clips without losing any quality, and grew into a full editor. The editor runs in a browser window over a local Node server, so projects also open from a phone over your own network.",
            "Exports are built from the same description the live preview draws, so what you see is what is exported, and every lossless export is checked against its source.",
        ],
        stack=["Node.js", "JavaScript", "WebGL", "FFmpeg", "Electron", "ONNX Runtime", "C++ (OpenFX host)"],
        gallery=[("seqwence-tracking.jpg", "Track & follow: the tracked object's box and path on the monitor"),
                 ("seqwence-compare.jpg", "Compare: the edit beside the clips as they were shot")],
    ),
    dict(
        slug="fit", name="Fit", kind="Training log app", year="2026",
        lede="An installable training log: a gym timer, streaks, a year heatmap, weight, sleep and food, and training groups.",
        link=("fit.waldre.co.za", "https://fit.waldre.co.za"), source="Closed",
        shot=None, card="A year of training, one square a day.", colour="c2",
        features=[
            ("Workouts", "A live session screen with a timer and supersets, or just \"I went\"; plans you can share."),
            ("Streaks and a year heatmap", "Every training day on one grid, with progress charts per exercise, goals and challenges."),
            ("Food and water", "A food diary with macros, barcode scanning with an Open Food Facts lookup, kJ or kcal, and one-tap water."),
            ("An exercise catalogue", "About 250 exercises with pictures and demonstrations, and search by describing the movement."),
            ("Friends, groups and gyms", "Add friends by tag and train together, with reminders sent as push notifications."),
            ("An admin console", "Users, the catalogue, gyms, patch notes and email settings, all in the app."),
        ],
        prose=[
            "Fit is a progressive web app: it installs from the browser on Android and iPhone and works like a native app, with push reminders.",
            "It is a Next.js app with Prisma on SQLite, its own session login, and Web Push, hosted on my own server.",
        ],
        stack=["Next.js 16", "TypeScript", "Tailwind", "Prisma", "SQLite", "Web Push", "Recharts"],
        gallery=[],
    ),
    dict(
        slug="household", name="Household", kind="Home & money app", year="2026",
        lede="Shared shopping lists, a grocery price finder across South African retailers, a budget and a meal planner.",
        link=None, source="Private, made for one household",
        shot=None, card="One search, every shop's price.", colour="c3",
        features=[
            ("A grocery price finder", "Searches Checkers, Shoprite, Pick n Pay, Woolworths, SPAR, Clicks, Dis-Chem and Takealot at once, matches the same product across shops, and compares pack sizes."),
            ("Specials and leaflets", "This week's specials and the shops' leaflets, in the app."),
            ("Shared shopping lists", "Grouped by shop, with favourites and the best price next to each item."),
            ("A budget", "Expenses split per person and per period, with amounts that can be hidden."),
            ("A meal planner", "Meals and recipes scaled to the household, costed from live prices, and sent to the shopping list."),
            ("Deploys that roll themselves back", "Every release runs the tests and checks the live site; if anything fails, the old version is put back automatically."),
        ],
        prose=[
            "Household is a private app for one family, so there is nothing to sign up for. Its price finder is the interesting part: each shop has its own adapter, and the results are normalised so a 2 kg bag and two 1 kg bags compare fairly.",
            "It is a Next.js app on SQLite, with Playwright driving a headless browser for the shops that need one, tests in Vitest, and a deploy script that snapshots the database first.",
        ],
        stack=["Next.js 16", "React 19", "TypeScript", "Ant Design", "SQLite", "Playwright", "Vitest", "PM2", "nginx"],
        gallery=[],
    ),
    dict(
        slug="entroonce", name="Entroonce", kind="Discord bot", year="2026",
        lede="A Discord bot that plays each person's intro when they join a voice channel, set up from a page in the browser.",
        link=None, source="Source-available (FSL-1.1-MIT)",
        shot=("entroonce-setup.png", "Entroonce's setup page, finished and ready"),
        card="Everyone gets an intro.",
        features=[
            ("Intros and outros", "When someone joins the voice channel, one of their intros plays; when they leave, their outro."),
            ("Fair turns", "Intros take turns, least played first, so a new one is heard next."),
            ("A setup page, not config files", "It checks the bot token with Discord, makes the invite link and lists your servers, roles and channels to pick from."),
            ("Clips from Seqwence", "Seqwence sends a cut clip to the bot with one button, after a one-time link."),
            ("Runs anywhere", "A Windows installer, Docker for a server, or systemd on Linux; everything lives in one data folder."),
        ],
        prose=["Entroonce is written in Python. It runs without a token at first, serving its own setup page, and starts the Discord side once a token is saved."],
        stack=["Python", "discord.py", "aiohttp", "SQLite", "Docker"],
        gallery=[],
    ),
    dict(
        slug="clipstor", name="Clipstor", kind="Windows desktop tool", year="2022",
        lede="Batch-trim, compress, convert and sort game recordings on Windows, without opening an editor.",
        link=None, source="Closed",
        shot=None, card="A folder of clips, sorted by game and date.", colour="c1",
        features=[
            ("A clip sorter", "Reads the file names NVIDIA and AMD recording software write, and sorts a folder into one per game, with an undo."),
            ("Batch renaming", "Rename a whole folder of clips to one pattern."),
            ("A clip viewer", "A table of every clip's details with generated thumbnails."),
            ("A trimmer and render queue", "Set in and out points while watching, add the trim to a queue, and let it render in order."),
            ("Export presets", "H.265 quality, resolution, threads, audio bitrate and per-track names, saved as presets."),
        ],
        prose=["Clipstor is a Windows Forms app in C# on .NET Framework, with FFmpeg bundled for the encoding."],
        stack=["C#", ".NET Framework 4.8", "Windows Forms", "FFmpeg"],
        gallery=[],
    ),
    dict(
        slug="examprepper", name="ExamPrepper", kind="Study tool", year="2023",
        lede="Build practice exams from five question types, then sit them as practice tests.",
        link=("github.com/RoyaleNite/ExamPrepper", "https://github.com/RoyaleNite/ExamPrepper"), source="Open source",
        shot=None, card="Five kinds of question, one practice exam.", colour="c4",
        features=[
            ("Five question types", "Open questions, multiple choice, true or false, fill in the blank, and match the columns."),
            ("Subjects and collections", "Group questions by subject and put them together as an exam or a quick quiz."),
            ("Sit a test", "One question at a time, back and forth, with results at the end."),
            ("No database", "Everything is saved as JSON files next to the app."),
        ],
        prose=["A study project in C# and Windows Forms on .NET 7, written to turn notes into practice tests. It is unfinished, and the code is open on GitHub."],
        stack=["C#", ".NET 7", "Windows Forms", "JSON"],
        gallery=[],
    ),
]


# What the home page adds to each project: the frames of its sheet (file, what it shows, columns it spans),
# the one enlarged frame, the filters it answers to, and its state today.
SHEET = dict(
    shifties=dict(
        tags=["live", "web"], state="In use, and still growing",
        big=("video", "shifties-scatter.mp4", "shifties-scatter-poster.jpg",
             "Shift Scatter switching between the timeline, the roster and the printable preview"),
        frames=[("shifties-roster.jpg", "A week's staff roster made by Shift Scatter, with shift times and days off"),
                ("shifties-dashboard.jpg", "The dashboard: team size, shifts this period and hours per day"),
                ("shifties-control.jpg", "Control panel: today's staff, and who's on shift right now"),
                ("shifties-budget.jpg", "Budgeting: the turnover target and the projection for the period"),
                ("shifties-kiosk.jpg", "Kiosk mode on a shared tablet: the clock, rush hour and closing time"),
                ("shifties-attendance.jpg", "Time & attendance: every clock-in, with anything unusual flagged"),
                ("shifties-my-shifts.jpg", "My Shifts: one staff member's own week"),
                ("shifties-define-shift.jpg", "Define Shift: painting shifts onto the week"),
                ("shifties-permissions.jpg", "Permissions: who can do what, role by role"),
                ("shifties-setup.jpg", "First-run setup: the business, its roles, people and shifts"),
                ("shifties-school-grid.jpg", "Schools mode: the staffing grid, teachers by period"),
                ("shifties-school-cover.jpg", "Schools mode: the printable cover sheet for a teacher who is off")],
    ),
    seqwence=dict(
        tags=["live", "desktop", "source"], state="Public Beta since 30 November 2026",
        big=("img", "seqwence-editor.jpg", None, "The Seqwence editor: library, monitor, timeline and effect controls"),
        frames=[("seqwence-tracking.jpg", "Track & follow: the tracked object's box and path on the monitor"),
                ("seqwence-track-box.jpg", "The tracked object's box and its path, close up"),
                ("seqwence-effects.jpg", "Effect controls: tracked objects, smart light and camera shake"),
                ("seqwence-monitor.jpg", "The sequence monitor with its transport and guides"),
                ("seqwence-compare.jpg", "Compare: the edit beside the clips as they were shot", 2),
                ("seqwence-timeline.jpg", "The timeline: a video track, an audio track and three clips", 2)],
    ),
    fit=dict(
        tags=["live", "web"], state="In use",
        shot=("fit-stats.jpg", "Stats: a year of training days on one grid, and gym time by week"),
        big=("img", "fit-stats.jpg", None, "Stats: a year of training days on one grid, and gym time by week"),
        frames=[("fit-weight.jpg", "Weight: the trend line and every entry"),
                ("fit-log.jpg", "Log: start a session, or look back over recent visits"),
                ("fit-goals.jpg", "Goals built from what you already do, for the week and the month"),
                ("fit-catalogue.jpg", "The admin console's exercise catalogue, filed by muscle group")],
    ),
    household=dict(tags=["live", "web"], state="In use at home"),
    entroonce=dict(
        tags=["live", "source"], state="Published 26 November 2026", portrait=True,
        frames=[("entroonce-start.jpg", "Entroonce's setup page at the start: paste the bot token"),
                ("entroonce-done.jpg", "Entroonce's setup page, finished and ready")],
    ),
    clipstor=dict(tags=["desktop"], state="Finished"),
    examprepper=dict(tags=["desktop", "source"], state="Unfinished, code open"),
)
for p in WORK:
    p.update(SHEET[p["slug"]])
    p.setdefault("frames", []); p.setdefault("big", None)

FILTERS = [("all", "Everything"), ("live", "In use now"), ("web", "Web"), ("desktop", "Desktop"), ("source", "Source you can read")]

# What is being worked on, newest first. Each line comes from that project's own history.
NOW = [
    ("2026-12-01", "1 Dec 2026", "seqwence", "Seqwence", "Two PCs editing one sequence keep both their work"),
    ("2026-11-30", "30 Nov 2026", "seqwence", "Seqwence", "2.0.1-beta.2, the first public Beta"),
    ("2026-11-26", "26 Nov 2026", "entroonce", "Entroonce", "Published, with an installer and a setup page"),
    ("2026-11-12", "12 Nov 2026", "shifties", "Shifties", "Instant saves, and one Help button for every page"),
    ("2026-11-11", "11 Nov 2026", "fit", "Fit", "Add exercises to a past session"),
]

# What I work with, and which of the projects above use it.
TOOLS = [
    ("Front end", [("React and TypeScript", ["shifties", "fit", "household"]), ("Next.js", ["fit", "household"]),
                   ("Tailwind", ["shifties", "fit"]), ("WebGL", ["seqwence"])]),
    ("Back end", [("Django, Celery and Redis", ["shifties"]), ("Node.js", ["seqwence", "fit", "household"]),
                  ("Python", ["shifties", "entroonce"]), ("PostgreSQL", ["shifties"]),
                  ("SQLite", ["fit", "household", "entroonce"])]),
    ("Desktop and video", [("FFmpeg", ["seqwence", "clipstor"]), ("Electron", ["seqwence"]),
                           ("C# and Windows Forms", ["clipstor", "examprepper"]), ("C++, an OpenFX host", ["seqwence"])]),
    ("Running it", [("Docker", ["shifties", "entroonce"]), ("nginx on my own Linux servers", ["household"]),
                    ("Playwright and Vitest", ["household"])]),
]
BY_SLUG = {p["slug"]: p for p in WORK}

# ---------------------------------------------------------------- pictures
_sizes = {}
def size(name):
    if name not in _sizes:
        with Image.open(ROOT / "assets" / "img" / name) as im:
            _sizes[name] = im.size
    return _sizes[name]

def img(name, alt, lazy=True, cls=""):
    w, h = size(name)
    return (f'<img src="/assets/img/{name}" alt="{e(alt)}" width="{w}" height="{h}"'
            f'{" loading=" + chr(34) + "lazy" + chr(34) + " decoding=" + chr(34) + "async" + chr(34) if lazy else ""}'
            f'{" class=" + chr(34) + cls + chr(34) if cls else ""}>')

def lead_picture(p):
    """The picture that stands for a project when it is shared, or None."""
    if p["shot"]:
        return p["shot"][0]
    return None

# ---------------------------------------------------------------- shared parts
def head(title, desc, path, image=None):
    image = image or "/assets/social.png"
    return f"""<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:site_name" content="Waldre Roos">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b0c0f">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/geist.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
<script>document.documentElement.classList.add('js');setTimeout(function(){{document.documentElement.classList.add('shown')}},2500)</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

def top(current=""):
    def nav(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return f"""<header class="top">
  <a class="who" href="/">Waldre Roos</a>
  <nav aria-label="Main">
    {nav("/#work", "Work", "work")}
    {nav("/#now", "Now", "now")}
    {nav("/#about", "About", "about")}
    <a class="button" href="mailto:{EMAIL}">Email me</a>
  </nav>
</header>
"""

def foot():
    return f"""<footer class="board" id="contact" aria-label="Contact">
  <a class="tile act" href="mailto:{EMAIL}">
    <span class="big">Write to me</span>
    <span class="addr">{EMAIL}</span>
    <svg viewBox="0 0 48 48" width="48" height="48" aria-hidden="true"><path d="M8 40 40 8M14 8h26v26" fill="none" stroke="currentColor" stroke-width="4"/></svg>
  </a>
  <a class="tile" href="{GITHUB}">
    <span class="big">GitHub</span>
    <span class="addr">github.com/RoyaleNite</span>
  </a>
  <div class="tile">
    <span class="big">Mbombela, South Africa</span>
    <span class="addr" data-clock>South African Standard Time, UTC+2</span>
  </div>
  <nav class="tile" aria-label="Footer">
    <a href="/#work">Work</a>
    <a href="/#now">Now</a>
    <a href="/#about">About</a>
    <a href="https://shifties.co.za">shifties.co.za</a>
  </nav>
  <p class="legal">© {YEAR} Waldre Roos. Every screen on this site is the real product, showing made-up demo data.</p>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""

def links(p, case=True):
    out = []
    if case:
        out.append(f'<a href="/work/{p["slug"]}">How it is made</a>')
    if p["link"]:
        out.append(f'<a href="{p["link"][1]}">{e(p["link"][0])}</a>')
    return out

# ---------------------------------------------------------------- home
def tile(p):
    """A project with no pictures yet: what it is and what it does, in words, in a tile half the width."""
    href = f'/work/{p["slug"]}'
    feats = "\n".join(f'        <li><b>{e(t)}</b> {e(d)}</li>' for t, d in p["features"][:4])
    return f"""    <article class="proj plain" id="{p["slug"]}" data-tags="{" ".join(p["tags"])}" data-r>
      <h3><a href="{href}">{e(p["name"])}</a></h3>
      <p class="lede">{e(p["lede"])}</p>
      <ul class="does">
{feats}
      </ul>
      <p class="meta">{e(p["kind"])}, {p["year"]}. {e(p["state"])}.<br>{e(", ".join(p["stack"][:5]))}</p>
      <p class="go">{" ".join(links(p))}</p>
    </article>"""

def sheet(p, first):
    """One project on the home page: its caption at the left, its frames (or what it does, in words) at the right."""
    href = f'/work/{p["slug"]}'
    cap = f"""    <div class="cap" data-r>
      <h3><a href="{href}">{e(p["name"])}</a></h3>
      <p class="lede">{e(p["lede"])}</p>
      <p class="meta">{e(p["kind"])}, {p["year"]}<br>{e(p["state"])}</p>
      <p class="meta">{e(", ".join(p["stack"][:5]))}</p>
      <p class="go">{" ".join(links(p))}</p>
    </div>"""
    cells = []
    if p["big"]:
        kind, src, poster, alt = p["big"]
        if kind == "video":
            w, h = size(poster)
            media = (f'<video src="/assets/img/{src}" poster="/assets/img/{poster}" width="{w}" height="{h}" autoplay muted loop '
                     f'playsinline preload="metadata" aria-label="{e(alt)}"></video>')
        else:
            media = img(src, alt, lazy=not first)
        cells.append(f'      <a class="f big" href="{href}" data-r>{media}</a>')
    for i, fr in enumerate(p["frames"]):
        name, alt = fr[0], fr[1]
        span = f" w{fr[2]}" if len(fr) > 2 else ""
        late = " late" if i >= 4 else ""
        cells.append(f'      <a class="f{span}{late}" href="{href}" data-r style="--i:{i % 4 + 1}">{img(name, alt)}</a>')
    words = ""
    if not p["big"]:
        n = 4 if p.get("portrait") else 6
        feats = "\n".join(f'        <li><b>{e(t)}</b> {e(d)}</li>' for t, d in p["features"][:n])
        words = f'      <ul class="does" data-r>\n{feats}\n      </ul>'
    kind = "tall" if p.get("portrait") else "full"
    return f"""  <article class="proj {kind}" id="{p["slug"]}" data-tags="{" ".join(p["tags"])}">
{cap}
    <div class="frames">
{chr(10).join(cells)}
{words}
    </div>
  </article>"""

def home():
    now = "\n".join(
        f'      <li><a href="/work/{slug}"><span><b>{e(name)}</b> {e(what)}</span><time datetime="{iso}">{e(day)}</time></a></li>'
        for iso, day, slug, name, what in NOW)
    filters = "\n".join(
        f'      <button type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{e(label)}</button>'
        for k, label in FILTERS)
    shown = [p for p in WORK if p["frames"]]
    sheets = "\n".join(sheet(p, i == 0) for i, p in enumerate(shown))
    tiles = "\n".join(tile(p) for p in WORK if not p["frames"])
    tools = "\n".join(
        f'''      <div class="group" data-r>
        <h3>{e(g)}</h3>
        <ul>
{chr(10).join(f'          <li><span>{e(n)}</span><span class="val">{", ".join(f"""<a href="/work/{s}">{e(BY_SLUG[s]["name"])}</a>""" for s in used)}</span></li>' for n, used in rows)}
        </ul>
      </div>''' for g, rows in TOOLS)

    return head("Waldre Roos · Software developer",
                "Software developer in Mbombela, South Africa. Shifties, Seqwence and five more projects: what they do, how they are made, and what is being built now.",
                "/") + top() + f"""<main id="main">
<section class="band" aria-label="Introduction">
  <div class="say">
    <h1>Waldre Roos, software developer</h1>
    <p>I design, build and run software end to end: the interface, the API, the installer and the servers under it. Seven projects are below, each with its real screens.</p>
  </div>
  <div class="now" id="now">
    <h2>Now</h2>
    <ul>
{now}
    </ul>
  </div>
</section>

<section class="work" id="work" aria-labelledby="work-h">
  <div class="rail">
    <h2 id="work-h">Work</h2>
    <div class="filters" role="group" aria-label="Show">
{filters}
    </div>
  </div>
{sheets}
  <div class="rest">
{tiles}
  </div>
</section>

<section class="about" id="about" aria-label="About">
  <dl class="facts" data-r>
    <dt>Based in</dt><dd>Mbombela, South Africa</dd>
    <dt>Code</dt><dd><a href="{GITHUB}">github.com/RoyaleNite</a></dd>
    <dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
  </dl>
  <div class="story" data-r>
    <p><strong>I'm Waldre Roos, a software developer in Mbombela, South Africa.</strong> I build the whole of a product, from its screens to the servers it runs on. <a href="/work/shifties">Shifties</a>, my rostering product, is used by restaurants, guest houses and schools. <a href="/work/seqwence">Seqwence</a>, my video editor, went into public Beta in November 2026.</p>
    <p>Most of it is React and TypeScript in front of Django or Node, on Linux servers I run myself, with deploys that test themselves before they go live. On the desktop it is Electron, C# and a great deal of FFmpeg.</p>
  </div>
</section>

<section class="tools" aria-labelledby="tools-h">
  <div class="col">
    <h2 id="tools-h" data-r>What I work with</h2>
{tools}
  </div>
</section>
</main>
""" + foot()

# ---------------------------------------------------------------- project pages
def case(i, p):
    nxt = WORK[(i + 1) % len(WORK)]
    facts = [e(p["kind"]), p["year"], e(p["source"]), e(p["state"])]
    out = links(p, case=False)
    shots = []
    if p["big"] and p["big"][0] == "video":
        kind, src, poster, alt = p["big"]
        w, h = size(poster)
        shots.append(f'  <figure class="wide" data-r><video src="/assets/img/{src}" poster="/assets/img/{poster}" width="{w}" height="{h}" autoplay muted loop playsinline preload="metadata" aria-label="{e(alt)}"></video><figcaption>{e(alt)}</figcaption></figure>')
    elif p["shot"]:
        shots.append(f'  <figure class="wide" data-r>{img(p["shot"][0], p["shot"][1], lazy=False)}<figcaption>{e(p["shot"][1])}</figcaption></figure>')
    seen = {p["shot"][0]} if (p["shot"] and not (p["big"] and p["big"][0] == "video")) else set()
    if p.get("portrait"):
        shots = []
        seen = set()
    for fr in p["frames"]:
        if fr[0] in seen:
            continue
        shots.append(f'  <figure data-r>{img(fr[0], fr[1])}<figcaption>{e(fr[1])}</figcaption></figure>')
    tall = " tall" if p.get("portrait") else ""
    lead = ""
    if shots and not tall:
        lead = f'<section class="shots" aria-label="The main screen">\n{shots[0]}\n</section>\n'
        shots = shots[1:]
    gallery = f'<section class="shots more{tall}" id="shots" aria-label="More screens">\n{chr(10).join(shots)}\n</section>\n' if shots else ""
    feats = "\n".join(f'    <li data-r style="--i:{j % 3}"><b>{e(t)}</b><p>{e(d)}</p></li>' for j, (t, d) in enumerate(p["features"]))
    prose = "\n".join(f"    <p>{e(t)}</p>" for t in p["prose"])
    stack = "".join(f"<li>{e(s)}</li>" for s in p["stack"])
    pic = lead_picture(p)
    return head(f"{p['name']} · Waldre Roos", p["lede"], f"/work/{p['slug']}", f"/assets/img/{pic}" if pic and pic.endswith(".jpg") else None) + top("work") + f"""<main id="main">
<section class="case-head">
  <h1>{e(p["name"])}</h1>
  <p class="lede">{e(p["lede"])}</p>
  <p class="meta">{"<br>".join(facts)}</p>
  {f'<p class="go">{" ".join(out)}</p>' if out else ""}
</section>
{lead}<section class="case-body">
  <h2 data-r>What it does</h2>
  <ul class="feat">
{feats}
  </ul>
  <h2 data-r>How it is made</h2>
  <div class="prose" data-r>
{prose}
    <ul class="stack" aria-label="Built with">{stack}</ul>
  </div>
</section>
{gallery}<a class="next" href="/work/{nxt['slug']}"><span>Next</span><strong>{e(nxt['name'])}</strong><span>{e(nxt['kind'])}, {nxt['year']}</span></a>
</main>
""" + foot()

def contact_page():
    return f"""<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Contact · Waldre Roos</title>
<meta http-equiv="refresh" content="0; url=/#contact">
<link rel="canonical" href="{SITE}/">
<meta name="robots" content="noindex">
</head>
<body>
<p><a href="/#contact">Contact details are at the foot of the home page.</a></p>
</body>
</html>
"""

def lost():
    return head("Not found · Waldre Roos", "This page doesn't exist.", "/404") + top() + f"""<main id="main" class="lost">
  <h1>Nothing at this address</h1>
  <p>The page doesn't exist, or it moved. All seven projects are on the home page.</p>
  <p><a class="button" href="/">Go to the home page</a></p>
</main>
""" + foot()

if __name__ == "__main__":
    (ROOT / "work").mkdir(exist_ok=True)
    (ROOT / "index.html").write_text(home())
    (ROOT / "contact.html").write_text(contact_page())
    (ROOT / "404.html").write_text(lost())
    for i, p in enumerate(WORK):
        (ROOT / "work" / f"{p['slug']}.html").write_text(case(i, p))
    paths = ["/"] + [f"/work/{p['slug']}" for p in WORK]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in paths) + "</urlset>\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print("wrote", 3 + len(WORK), "pages, sitemap.xml and robots.txt")
