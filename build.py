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
        slug="shifties", name="Shifties", kind="Rostering & bookings",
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
        slug="seqwence", name="Seqwence", kind="Desktop video editor",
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
        slug="fit", name="Fit", kind="Training log app",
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
        slug="household", name="Household", kind="Home & money app",
        lede="Shared shopping lists, a grocery price finder across South African retailers, a budget, a meal planner and photo albums for one household.",
        link=None, source="Private, made for one household",
        shot=None, card="One search, every shop's price.", colour="c3",
        features=[
            ("A grocery price finder", "Searches Checkers, Shoprite, Pick n Pay, Woolworths, SPAR, Clicks, Dis-Chem and Takealot at once, matches the same product across shops, and compares pack sizes."),
            ("Specials and leaflets", "This week's specials and the shops' leaflets, in the app."),
            ("Shared shopping lists", "Grouped by shop, with favourites and the best price next to each item."),
            ("A budget", "Expenses split per person and per period, with amounts that can be hidden."),
            ("A meal planner", "Meals and recipes scaled to the household, costed from live prices, and sent to the shopping list."),
            ("Deploys that roll themselves back", "Every release runs the tests and checks the live site; if anything fails, the old version is put back automatically."),
            ("A shared calendar", "Events and meals on one calendar, with reminders per person and a morning summary sent as a push notification."),
            ("Photo albums", "Albums with duplicate checks by content and by look, and a public gallery for the pictures marked public."),
        ],
        prose=[
            "Household is a private app for one family, so there is nothing to sign up for. Its price finder is the interesting part: each shop has its own adapter, and the results are normalised so a 2 kg bag and two 1 kg bags compare fairly.",
            "It is a Next.js app on SQLite, with Playwright driving one shared headless browser for the shops that need one: a warm page and a queue per shop, so a shop never sees more than one request at a time. Results stream in shop by shop, so the fastest is drawn first.",
            "Tests are in Vitest against throwaway databases, and the deploy script snapshots the database first.",
        ],
        stack=["Next.js 16", "React 19", "TypeScript", "Ant Design", "SQLite", "Playwright", "Vitest", "PM2", "nginx"],
        gallery=[],
    ),
    dict(
        slug="entroonce", name="Entroonce", kind="Discord bot",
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
        slug="clipstor", name="Clipstor", kind="Windows desktop tool",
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
        slug="examprepper", name="ExamPrepper", kind="Study tool",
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
    dict(
        slug="wiscare", name="WisCare", kind="Pet care tracker",
        lede="A phone app for looking after a pet with a long illness: food, medicines, weight and symptoms, with charts, alerts and a daily diary.",
        link=None, source="Closed",
        shot=None, card="Every dose, meal and symptom, on one screen.",
        features=[
            ("Trackers you define", "Nine kinds, from a yes or no to a tap-along breathing timer, each on its own period with targets, due times and extra details."),
            ("A Today screen that builds itself", "What is overdue and still to do comes first, then quick-log cards, today's numbers and alerts; done items fold away."),
            ("Fast, safe logging", "One tap to log with Undo, the last details filled in, and a guard that warns when a medicine is logged too soon after the last dose."),
            ("Stats from blocks", "Charts are put together from blocks, such as \"B within six hours after A\", and shown as lines, bars, a calendar or a breakdown."),
            ("Alerts and reminders", "Rules for a threshold, a change, something overdue or gone quiet show on Today and can be pushed to the phone."),
            ("Carers and export", "A pet is shared by invite, every entry records who logged it, and one button exports everything with a PDF guide for the vet."),
        ],
        prose=[
            "WisCare started for one cat with a rare illness, but nothing about a sick cat is written into it. Trackers, charts and alert rules are all data, and one shared engine works out periods, what is due, chart blocks and the daily summary from whatever has been set up.",
            "One Node process runs it all: Express serves the API and hands every other request to Next.js, over a single SQLite file. Times are stored in UTC and days are worked out in the household's own timezone.",
        ],
        stack=["Next.js 16", "React 19", "TypeScript", "Express 5", "SQLite", "Drizzle", "Tailwind", "Recharts", "Web Push", "Vitest", "Playwright"],
        gallery=[],
    ),
    dict(
        slug="fortnight", name="Fortnight", kind="Minecraft community site",
        lede="A website for a Minecraft survival world for friends: a piece of the world in 3D, a live feed, chat with the game, stats, shared screenshots and a guide to joining.",
        link=None, source="Closed",
        shot=("fortnight-home.jpg", "The home page: a real piece of the world in 3D, the days so far, and whether the server is up"),
        card="Two weeks. Probably.",
        features=[
            ("A piece of the world in 3D", "The home page opens on a floating chunk you can drag, built from a 288-block slice of the server's own map, with a flat picture where 3D is not available."),
            ("A live feed", "One connection pushes the server's status, who is online, joins, deaths and advancements to every page, and falls back to polling if it drops."),
            ("Chat with the game", "Linked players read the in-game chat on the website and send messages that appear in the game."),
            ("Stats and leaderboards", "All-time rankings on nine measures, weekly and monthly boards from Sunday snapshots, and a page per player with what they mined, killed, crafted and used most."),
            ("Memories", "A shared gallery of screenshots, compressed in the browser, with likes and threaded comments."),
            ("Joining and linking", "A guide per operating system with every mod in one download, and a one-time code typed in the game that links a player to their website account."),
        ],
        prose=[
            "The 3D world is not a model. One picture holds the colour of a 144 by 144 grid in its top half and the height in its bottom half, cut from the server's own map, and every cell becomes one column of a single instanced mesh.",
            "A small process follows the Minecraft server's log and turns it into events, which go out over one WebSocket to three groups: everyone, linked players for chat, and staff. It is a React front end on Vite over a Django API, with Channels, Celery, logins with JWT and two-step codes, and Jenkins building both halves in Docker.",
        ],
        stack=["React 19", "Vite", "Tailwind", "three.js", "TanStack Query", "Django", "Django REST", "Channels", "Celery", "Redis", "PostgreSQL", "Docker", "Jenkins"],
        gallery=[],
    ),
    dict(
        slug="coffee-rewards", name="Coffee Rewards", kind="Loyalty app",
        lede="A loyalty app for a coffee shop: hold your till slip up to the phone, and the stamps add themselves. Buy five, the sixth is free.",
        link=None, source="Closed, made for one shop",
        shot=None, card="The till slip is the loyalty card.",
        features=[
            ("Scan a till slip", "The customer holds an ordinary slip up to the phone camera and the stamps are added, with a take-a-photo fallback."),
            ("A wallet of reward cards", "One card per reward, such as buy five coffees or buy three muffins, filling up as slips are scanned."),
            ("A single-use code to claim", "A full card shows one QR code; staff scan it at the counter and the customer's screen turns to \"Enjoy!\"."),
            ("Tools for the counter", "Staff find a customer by name, email or phone, redeem a reward, or scan a stack of slips for them."),
            ("Rewards the shop sets up", "Each card has its own items that count and look-alikes that never do; new item names seen on slips are added with one tap."),
            ("Slip rules and a log", "A slip must be a paid tax invoice from this shop, recent, with totals that add up. Every scan, refusal and redemption is logged."),
        ],
        prose=[
            "The slip is read on the phone itself: Tesseract runs against the live camera, and a value only counts once two frames agree. The server then checks the text against the slip rules and reads the photo a second time with a vision model.",
            "A slip is known by its order number and date under a unique index, and each claim is one atomic statement, so two phones cannot both win. Balances are never stored: they are stamps earned minus stamps spent. It all runs on Cloudflare Workers.",
        ],
        stack=["Next.js 16", "React 19", "TypeScript", "Tailwind", "Prisma", "PostgreSQL", "Tesseract.js", "Cloudflare Workers", "Workers AI", "Vitest"],
        gallery=[],
    ),
    dict(
        slug="budgie", name="Budgie", kind="Budgeting app",
        lede="A personal budget built from your own bank statements: where the money went, what leaks away, and when each savings goal is reached.",
        link=None, source="Private",
        shot=("budgie-overview.jpg", "Overview of three pay cycles: what is left over, money in and spent, and the money leaks"),
        card="From bank statement to budget.",
        features=[
            ("Bank statement import", "Drop in a bank's CSV export; it is read in the browser, checked row by row against the bank's running balance, and duplicates are skipped."),
            ("Automatic sorting", "Every transaction gets a flow and a category from the bank's wording, what it learned per merchant, your own rules, and transfers paired between your accounts."),
            ("Pay cycles and money leaks", "Reports run from salary to salary, with spending by category, a money-flow chart, and fees, subscriptions and small frequent buys shown at their cost per year."),
            ("A budget from history", "A monthly plan of income, fixed costs, allowances and saving; repeating payments are found and tracked as paid or not yet."),
            ("Goals, accounts and plans", "Goals sit in savings accounts with their own interest; plans split a monthly amount between them and show when each goal is reached, up to three side by side."),
            ("People and shared costs", "Tag a transaction as paid for someone, shared or paid back, and see who owes who."),
        ],
        prose=[
            "The money logic is plain TypeScript with no I/O: statement parsers, the classifier, repeating-payment detection, pay cycles and a month-by-month projection in cents, each with tests beside it. Server actions only load rows, run those functions and save what changed.",
            "It runs on Supabase. Every table carries its owner with a row-level rule, and foreign keys include the owner too, so a row cannot point at someone else's data even through a bug.",
        ],
        stack=["Next.js 16", "React 19", "TypeScript", "Supabase", "PostgreSQL", "Tailwind", "shadcn/ui", "Recharts", "Zod", "Vitest"],
        gallery=[],
    ),
]


# What the home page adds to each project: the frames of its sheet (file, what it shows, columns it spans),
# the one enlarged frame, the filters it answers to, and its state today.
SHEET = dict(
    shifties=dict(
        group="apps", years=(2025, None), logo="logo-shifties.png", thumb=["shifties-roster.jpg"],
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
        group="apps", years=(2026, None), logo="logo-seqwence.png", thumb=["seqwence-editor.jpg"],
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
        group="apps", years=(2026, None), logo="logo-fit.png", thumb=["fit-stats.jpg"],
        tags=["live", "web"], state="In use",
        shot=("fit-stats.jpg", "Stats: a year of training days on one grid, and gym time by week"),
        big=("img", "fit-stats.jpg", None, "Stats: a year of training days on one grid, and gym time by week"),
        frames=[("fit-weight.jpg", "Weight: the trend line and every entry"),
                ("fit-log.jpg", "Log: start a session, or look back over recent visits"),
                ("fit-goals.jpg", "Goals built from what you already do, for the week and the month"),
                ("fit-catalogue.jpg", "The admin console's exercise catalogue, filed by muscle group")],
    ),
    household=dict(
        group="apps", years=(2026, None), logo="logo-household.png", portrait=True,
        thumb=["household-home.jpg", "household-price-finder.jpg", "household-budget.jpg"],
        tags=["live", "web"], state="In use at home",
        frames=[("household-home.jpg", "Home: every part of the app with one live line, such as tonight's dinner or what is left this month"),
                ("household-price-finder.jpg", "The price finder: one search for milk, answered by several shops"),
                ("household-specials.jpg", "Specials from the shops, with the price before and the saving"),
                ("household-shopping-list-trolley.jpg", "A shopping list: your own items, and what is already in the trolley"),
                ("household-budget.jpg", "The budget for a pay period: what is left together"),
                ("household-budget-who-pays.jpg", "Who pays: each shared expense split between two people"),
                ("household-meal-planner.jpg", "The week: meals and events on one calendar"),
                ("household-meals.jpg", "The recipe library"),
                ("household-meal-prep.jpg", "Prep mode for a batch cook: gather, then cook"),
                ("household-photo-album.jpg", "A photo album, with a switch to make each picture public")],
    ),
    entroonce=dict(
        group="apps", years=(2018, None), logo="logo-entroonce.svg", thumb=["entroonce-start.jpg", "entroonce-done.jpg"],
        history=[("2018", "The first intro bot, written in JavaScript."),
                 ("2021", "Rebuilt as a second bot, still in JavaScript."),
                 ("2024", "Rewritten in Python as Entroonce."),
                 ("2026", "Published, with a Windows installer, Docker and a setup page in the browser.")],
        tags=["live", "source"], state="Published 26 November 2026", portrait=True,
        frames=[("entroonce-start.jpg", "Entroonce's setup page at the start: paste the bot token"),
                ("entroonce-done.jpg", "Entroonce's setup page, finished and ready")],
    ),
    wiscare=dict(
        group="pieces", years=(2026, None), logo="logo-wiscare.png", portrait=True,
        thumb=["wiscare-today.jpg", "wiscare-stats.jpg", "wiscare-charts.jpg"],
        tags=["live", "web"], state="In use",
        frames=[("wiscare-today.jpg", "Today: what has been done, what is due, and nothing urgent"),
                ("wiscare-quick-log.jpg", "Quick-log cards: food and water in one tap"),
                ("wiscare-stats.jpg", "Stats: the medicine streak, a three-day tummy watch, weight and appetite"),
                ("wiscare-charts.jpg", "The weight trend and food per day"),
                ("wiscare-insights.jpg", "Why she vomited, and a calendar of the days it happened"),
                ("wiscare-diary.jpg", "The diary: a summary of the day, then every entry"),
                ("wiscare-tracker-setup.jpg", "Editing a tracker: a live preview and the kinds to choose from"),
                ("wiscare-alerts.jpg", "Alerts and reminders, each with its rule and a switch")],
    ),
    fortnight=dict(
        group="pieces", years=(2025, None), logo="logo-fortnight.svg", thumb=["fortnight-home.jpg"],
        tags=["web"], state="Being rebuilt",
        frames=[("fortnight-home-numbers.jpg", "The world in numbers: blocks mined and placed, deaths, kilometres on foot"),
                ("fortnight-live.jpg", "Live: what is happening in the world, and the chat with the game"),
                ("fortnight-stats.jpg", "Stats: every player ranked, by hours played and eight other measures"),
                ("fortnight-players.jpg", "Players: everyone who has set foot in the world"),
                ("fortnight-player.jpg", "One player's page: totals, and what they mined, killed, crafted and used most"),
                ("fortnight-memories.jpg", "Memories: screenshots worth keeping"),
                ("fortnight-join.jpg", "The guide to joining, for your operating system"),
                ("fortnight-profile.jpg", "Your own profile, with what your player is carrying")],
    ),
    **{"coffee-rewards": dict(
        group="pieces", years=(2026, 2026), portrait=True,
        thumb=["coffee-wallet.jpg", "coffee-scan-live.jpg", "coffee-claim-qr.jpg"],
        tags=["web"], state="Made for one shop",
        frames=[("coffee-wallet.jpg", "The wallet: a coffee card with three of five stamps"),
                ("coffee-scan-live.jpg", "Scanning a slip: the items are found first, then the order number and time"),
                ("coffee-scan-done.jpg", "Redeemed: two stamps added from one slip"),
                ("coffee-wallet-ready.jpg", "A full card, ready to claim"),
                ("coffee-claim-qr.jpg", "The single-use code to show at the counter"),
                ("coffee-history.jpg", "History: every slip scanned and every free item"),
                ("coffee-admin-customers.jpg", "For staff: find a customer and see each card's progress"),
                ("coffee-admin-rewards.jpg", "For staff: the reward cards, and new items seen on slips")],
    )},
    budgie=dict(
        group="pieces", years=(2026, None), logo="logo-budgie.svg", thumb=["budgie-overview.jpg"],
        tags=["web"], state="Private",
        frames=[("budgie-money-flow.jpg", "Money flow: from salary, through needs and wants, to each category"),
                ("budgie-budget.jpg", "Budget: what is left to plan, money in, and the debit orders it found"),
                ("budgie-transactions.jpg", "Transactions, sorted into flows and categories"),
                ("budgie-goals.jpg", "Goals, each with what it needs a month and when it is reached"),
                ("budgie-compare.jpg", "Compare: three savings plans side by side"),
                ("budgie-accounts.jpg", "Savings accounts, with interest and the goals inside each")],
    ),
    clipstor=dict(group="earlier", years=(2022, 2022), tags=["desktop"], state="Finished"),
    examprepper=dict(group="earlier", years=(2024, 2024), tags=["desktop", "source"], state="Unfinished, code open"),
)
for p in WORK:
    p.update(SHEET[p["slug"]])
    p.setdefault("frames", []); p.setdefault("big", None)
    p.setdefault("logo", None); p.setdefault("thumb", []); p.setdefault("history", [])

# The home page shows the work in three groups, in this order.
GROUPS = [
    ("apps", "Current apps", "Apps", "Products I run and keep building."),
    ("pieces", "Portfolio pieces", "Portfolio", "Smaller builds, each made to solve one problem."),
    ("earlier", "Earlier work", "Earlier", "Where it started."),
]

def when(p):
    """A project's years in words: "2025 to now", "2022", "2021 to 2023"."""
    a, b = p["years"]
    if b is None:
        return f"{a} to now"
    return str(a) if a == b else f"{a} to {b}"

def in_group(key):
    return [p for p in WORK if p["group"] == key]

def number(n):
    words = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"]
    return words[n] if n < len(words) else str(n)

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
    ("Front end", [("React and TypeScript", ["shifties", "fit", "household", "wiscare"]), ("Next.js", ["fit", "household", "coffee-rewards", "budgie"]),
                   ("Tailwind", ["shifties", "fit"]), ("WebGL", ["seqwence"])]),
    ("Back end", [("Django, Celery and Redis", ["shifties", "fortnight"]), ("Node.js", ["seqwence", "fit", "household"]),
                  ("Python", ["shifties", "entroonce"]), ("PostgreSQL", ["shifties", "coffee-rewards", "budgie"]),
                  ("SQLite", ["fit", "household", "entroonce", "wiscare"])]),
    ("Desktop and video", [("FFmpeg", ["seqwence", "clipstor"]), ("Electron", ["seqwence"]),
                           ("C# and Windows Forms", ["clipstor", "examprepper"]), ("C++, an OpenFX host", ["seqwence"])]),
    ("Running it", [("Docker", ["shifties", "entroonce", "fortnight"]), ("nginx on my own Linux servers", ["household", "wiscare"]),
                    ("Cloudflare Workers", ["coffee-rewards"]),
                    ("Playwright and Vitest", ["household", "wiscare"])]),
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
<meta name="theme-color" content="#08090c">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/geist.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
<script>document.documentElement.classList.add('js');setTimeout(function(){{document.documentElement.classList.add('shown')}},2500)</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

KOFI = "https://ko-fi.com/royalenite"
HEART = '<svg class="heart" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="currentColor" d="M12 21s-7.6-4.7-9.7-9.4C.8 8.1 2.9 4.5 6.6 4.5c2 0 3.6 1 5.4 3 1.8-2 3.4-3 5.4-3 3.7 0 5.8 3.6 4.3 7.1C19.6 16.3 12 21 12 21z"/></svg>'

def top(current=""):
    def nav(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return f"""<a class="strip" href="{KOFI}" rel="noopener" aria-label="My tools are free. Support me on Ko-fi">{HEART}<span class="wide">My tools are free. Support me on Ko-fi</span><span class="narrow">Support me on Ko-fi</span><svg class="arr" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.4" d="M5 12h14M13 6l6 6-6 6"/></svg></a>
<header class="top">
  <a class="who" href="/">Waldre Roos</a>
  <nav aria-label="Main">
    {chr(10).join("    " + nav(f"/#{key}", short, key) for key, _, short, _ in GROUPS if in_group(key)).strip()}
    {nav("/#about", "About", "about")}
    <a class="button ghost" href="{KOFI}" rel="noopener" aria-label="Support my free tools on Ko-fi">{HEART}<span>Support</span></a>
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
  <a class="tile give" href="{KOFI}" rel="noopener">
    <span class="big">Support my free tools</span>
    <span class="addr">ko-fi.com/royalenite</span>
    {HEART}
  </a>
  <nav class="tile" aria-label="Footer">
    <a href="/#apps">Current apps</a>
    <a href="/#pieces">Portfolio pieces</a>
    <a href="/#earlier">Earlier work</a>
    <a href="/#about">About</a>
    <a href="https://shifties.co.za">shifties.co.za</a>
  </nav>
  <p class="legal">© {YEAR} Waldre Roos. Every screen on this site is the real product, showing made-up demo data.</p>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""

def links(p):
    out = []
    if p["link"]:
        out.append(f'<a href="{p["link"][1]}">{e(p["link"][0])}</a>')
    return out

# ---------------------------------------------------------------- home
def logo(p, cls="logo"):
    """A project's own logo, or a plain square with its initial where it has none."""
    if p["logo"]:
        return f'<img class="{cls}" src="/assets/img/{p["logo"]}" alt="" width="80" height="80" loading="lazy" decoding="async">'
    return f'<span class="{cls} mark" aria-hidden="true">{e(p["name"][0])}</span>'

def card(p, i, first=False):
    """One project on the home page: a short screenshot, its logo and name, one sentence, its years and state.
    The whole card leads to the project's own page."""
    href = f'/work/{p["slug"]}'
    if p["thumb"]:
        alts = dict((fr[0], fr[1]) for fr in p["frames"])
        if p["shot"]:
            alts[p["shot"][0]] = p["shot"][1]
        pics = "".join(img(name, alts.get(name, p["name"]), lazy=not first) for name in p["thumb"])
        kind = " phones" if len(p["thumb"]) > 1 else ""
        shot = f'\n      <div class="shot{kind}">{pics}</div>'
    elif p["logo"]:
        shot = f'\n      <div class="shot none">{logo(p)}</div>'
    else:
        shot = ""
    points = ""
    if first:
        points = '\n        <ul class="points">' + "".join(f"<li>{e(t)}</li>" for t, _ in p["features"][:4]) + "</ul>"
    cls = "card" + (" lead" if first else "") + ("" if shot else " text")
    live = " live" if "live" in p["tags"] else ""
    return f"""    <article class="{cls}" id="{p["slug"]}" data-r style="--i:{i % 3}">{shot}
      <div class="body">
        <div class="name">{logo(p)}<h3><a href="{href}">{e(p["name"])}</a></h3></div>
        <p class="lede">{e(p["lede"])}</p>{points}
        <p class="foot"><span>{e(p["kind"])} · {when(p)}</span><span class="chip{live}">{e(p["state"])}</span></p>
      </div>
    </article>"""

def group(key, title, note, lead):
    ps = in_group(key)
    if not ps:
        return ""
    cards = "\n".join(card(p, i, first=lead and i == 0) for i, p in enumerate(ps))
    n = len(ps)
    return f"""<section class="work {key}" id="{key}" aria-labelledby="{key}-h">
  <div class="rail">
    <h2 id="{key}-h">{e(title)} <span class="count">{n} project{"" if n == 1 else "s"}</span></h2>
    <p>{e(note)}</p>
  </div>
  <div class="cards">
{cards}
  </div>
</section>
"""

def home():
    now = "\n".join(
        f'      <li><a href="/work/{slug}"><span><b>{e(name)}</b> {e(what)}</span><time datetime="{iso}">{e(day)}</time></a></li>'
        for iso, day, slug, name, what in NOW)
    groups = "\n".join(group(key, title, note, key == "apps") for key, title, _, note in GROUPS)
    tools = "\n".join(
        f'''      <div class="group" data-r>
        <h3>{e(g)}</h3>
        <ul>
{chr(10).join(f'          <li><span>{e(n)}</span><span class="val">{", ".join(f"""<a href="/work/{s}">{e(BY_SLUG[s]["name"])}</a>""" for s in used)}</span></li>' for n, used in rows)}
        </ul>
      </div>''' for g, rows in TOOLS)
    total = len(WORK)

    return head("Waldre Roos · Software developer",
                f"South African software developer. Shifties, Seqwence and {number(total - 2)} more projects: what they do, how they are made, and what is being built now.",
                "/") + top() + f"""<main id="main">
<section class="band" aria-label="Introduction">
  <div class="say">
    <h1>Waldre Roos, South&nbsp;African software developer</h1>
    <p>I design, build and run software end to end: the interface, the API, the installer and the servers under it. {number(total).capitalize()} projects are below; open any one for its screens and how it is made.</p>
  </div>
  <div class="now" id="now">
    <h2>Now</h2>
    <ul>
{now}
    </ul>
  </div>
</section>

{groups}
<section class="about" id="about" aria-labelledby="about-h">
  <div class="side">
  <h2 id="about-h">About</h2>
  <dl class="facts" data-r>
    <dt>Code</dt><dd><a href="{GITHUB}">github.com/RoyaleNite</a></dd>
    <dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
  </dl>
  </div>
  <div class="story" data-r>
    <p><strong>I'm Waldre Roos, a South African software developer.</strong> I build the whole of a product, from its screens to the servers it runs on. <a href="/work/shifties">Shifties</a>, my rostering product, is used by restaurants, guest houses and schools. <a href="/work/seqwence">Seqwence</a>, my video editor, went into public Beta in November 2026.</p>
    <p>Most of it is React and TypeScript in front of Django or Node, on Linux servers I run myself, with deploys that test themselves before they go live. On the desktop it is Electron, C# and a great deal of FFmpeg.</p>
  </div>
</section>

<section class="tools" id="tools" aria-labelledby="tools-h">
  <div class="col">
    <h2 id="tools-h" data-r>What I work with</h2>
{tools}
  </div>
</section>
</main>
""" + foot()

# ---------------------------------------------------------------- project pages
def case(i, p):
    mates = in_group(p["group"])
    nxt = mates[(mates.index(p) + 1) % len(mates)]
    if nxt is p:
        nxt = WORK[(i + 1) % len(WORK)]
    facts = [e(p["kind"]), when(p), e(p["source"]), e(p["state"])]
    out = links(p)
    history = ""
    if p["history"]:
        rows = "\n".join(f'    <li><time>{e(y)}</time><span>{e(t)}</span></li>' for y, t in p["history"])
        history = f'  <h2 data-r>History</h2>\n  <ol class="history" data-r>\n{rows}\n  </ol>\n'
    group_title = next(title for key, title, _, _ in GROUPS if key == p["group"])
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
    return head(f"{p['name']} · Waldre Roos", p["lede"], f"/work/{p['slug']}", f"/assets/img/{pic}" if pic and pic.endswith(".jpg") else None) + top(p["group"]) + f"""<main id="main">
<section class="case-head">
  <p class="crumb"><a href="/#{p["group"]}">{e(group_title)}</a></p>
  <h1>{logo(p)}{e(p["name"])}</h1>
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
{history}</section>
{gallery}<a class="next" href="/work/{nxt['slug']}"><span>Next</span><strong>{e(nxt['name'])}</strong><span>{e(nxt['kind'])}, {when(nxt)}</span></a>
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
  <p>The page doesn't exist, or it moved. Every project is on the home page.</p>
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
