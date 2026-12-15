#!/usr/bin/env python3
"""Builds the RIA Collective static site.

Edit the COLUMNS and STORIES lists below (or the page functions), then run:
    python3 build.py
Every .html page is regenerated. Shared look lives in assets/style.css,
the moving background in assets/bg.js and the forms in assets/forms.js.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://riacollective.github.io/-ria-collective/"
# Every "Book a free call" goes to the Ria Collective Structured booking page (book.html) on this site.
BOOK = SITE + "book.html#book"
CALENDLY_URL = "https://calendly.com/marimail243az/discovery-call"
ERINA = "https://marimail243az-glitch.github.io/erina-infra-hospitality/"
# beehiiv inline subscribe form id (Subscribers > Subscribe forms > embed code). Empty = use the sheet form.
BEEHIIV_FORM = "bf525f14-b4f0-4bf9-bf93-083316deb15d"

LOGO = (
    '<svg class="orb" viewBox="40 60 580 600" aria-hidden="true"><g fill="none" stroke="#ff8c00">'
    '<circle cx="400" cy="190" r="103" stroke-width="28"/><circle cx="400" cy="190" r="60" stroke-width="4"/>'
    '<circle cx="343" cy="443" r="162" stroke-width="4"/><circle cx="613" cy="248" r="28" stroke-width="9"/>'
    '<circle cx="91" cy="611" r="25" stroke-width="9"/><circle cx="502" cy="553" r="88" stroke-width="14"/>'
    '<circle cx="502" cy="553" r="55" stroke-width="22"/><circle cx="502" cy="553" r="20" stroke-width="8"/></g>'
    '<circle cx="250" cy="531" r="73" fill="#ff8c00"/><text x="360" y="455" text-anchor="middle" '
    'font-family="Mukta,sans-serif" font-weight="800" font-size="118" letter-spacing="-4" fill="#ff8c00">RIA</text></svg>'
)

COLUMNS = [
    dict(k="money", n="The Money Column", d="Pricing, profit and the real numbers",
         g="#ffe27a,#ff7a00 60%,#c2360a"),
    dict(k="record", n="Off the Record", d="What owners can't say anywhere else",
         g="#ffd2a8,#ff5a1f 60%,#a8280a"),
    dict(k="tech", n="Tech and the Future",
         d="How new technology is reshaping the way guests find, book and experience independent stays",
         g="#fff3c4,#ffb800 60%,#e07a00"),
    dict(k="run", n="Running the Place", d="Staff, renovations, rules and repairs",
         g="#ffe9b8,#ff9a1f 60%,#d0500a"),
    dict(k="news", n="News for Owners", d="Headlines through an owner's eyes",
         g="#fff,#ffc44d 55%,#ff6a00"),
]
COL = {c["k"]: c for c in COLUMNS}

# Each story becomes articles/<slug>.html. Sample stories for layout: replace with real interviews.
# The body is HTML. Put [[BOOK]] where the "Book a free call" box goes and [[REFER]] for the referral box.
STORIES = [
    dict(slug="price-increase-2027", c="money", t="Your Next Price Increase Could Kill You in 2027", m="9 min",
         cover=True, sample=False, byline="from RIA", img="cover-canopy-bed.jpg",
         img_alt="A canopy bed glowing in warm sunset light",
         p="The price increases that saved 2026 won't save 2027. What the 1.6% forecast means for independent hotels.",
         dek="The forecast for next year says the price increases that saved 2026 won't save 2027. Here's what that means for independent hotels, and the question almost no owner can answer.",
         body_file="content/price-increase-2027.html"),
    dict(slug="raising-rates", c="money", t="Raising rates without losing guests", m="8 min",
         p="Three owners on the increases that scared them and the numbers a year later.",
         dek="Most small hotels underprice out of fear. The owners who stopped share how they did it, and what happened next.",
         body="""
<p>Ask an independent hotel owner what keeps them up at night and pricing comes up fast. Not because they don't know their costs, but because every increase feels like a bet against the guests who made the place work. Insurance, labor and laundry have all climbed. The nightly rate, at many 20 to 60 room properties, has not kept up.</p>
<p>For this cover story we asked owners of independent properties in the Southeast and Mountain West the same three questions: what made you finally raise rates, how did you do it, and what happened.</p>
<h2>Start with the nights you already sell out</h2>
<p>Every owner we spoke with began in the same place: weekends and peak weeks that booked out months ahead. If a room sells in March for October, it was priced too low in March. Raising those dates first carries almost no risk and pays for the experiment.</p>
<blockquote>If a room sells in March for October, it was priced too low in March.</blockquote>
<h2>Change the stay, not just the number</h2>
<p>A higher rate lands better with something new attached: a later checkout, a local breakfast, a parking spot. The cost is small; the story it gives the guest is large. Owners told us complaints were rare when the rate came with a reason.</p>
<h2>Watch three numbers for 90 days</h2>
<p>Occupancy, average daily rate and direct bookings. Occupancy dipping a few points while revenue per available room rises is a win. Direct bookings matter because every guest who books with you instead of an online travel agency saves the commission.</p>
[[BOOK]]
<h2>What owners would tell their past selves</h2>
<p>Raise in small steps, raise on a schedule, and stop apologizing for the price. Guests who choose an independent property are choosing the people behind it. That is worth paying for.</p>
[[REFER]]
"""),
    dict(slug="ai-booking-tools", c="tech", t="How AI booking tools are changing who finds small hotels", m="7 min",
         p="Search is moving into chat assistants. Owners on what that means for direct bookings.",
         dek="Guests are starting to ask a chat assistant where to stay instead of scrolling a booking site. Independent owners are figuring out how to be the answer.",
         body="""
<p>A couple planning a long weekend used to open three tabs and compare. More of them now type one sentence into an assistant and get back two or three suggestions. For a 30 room inn, that shift can either bury it or put it on equal footing with the chain down the road.</p>
<h2>The assistant reads what you wrote</h2>
<p>Owners who are showing up in these answers have one thing in common: clear, current, specific information about their property in public places. Room types, parking, pet rules, what is walkable. Vague marketing copy gives an assistant nothing to repeat.</p>
<blockquote>The places getting recommended are the ones that answered the guest's question before it was asked.</blockquote>
<h2>Direct bookings are the prize</h2>
<p>When an assistant links straight to a property's own site, the owner keeps the commission. That only works if the booking page is fast on a phone and shows a real price without five clicks.</p>
[[BOOK]]
<h2>What to do this quarter</h2>
<p>Update every public listing so the facts match. Put your best answers to common guest questions on your own site. Then ask your next ten guests how they found you, and write it down.</p>
[[REFER]]
"""),
    dict(slug="the-review", c="record", t="The review that almost broke us", m="6 min",
         p="Owners on the one-star moments that hurt, and what they changed afterward.",
         dek="Every owner has one. The review that was unfair, or worse, the one that was right. Owners talk about the morning they read it.",
         body="""
<p>Nobody warns you how personal a review feels when your name is on the deed. Owners we spoke with could quote theirs word for word, years later.</p>
<h2>When it was unfair</h2>
<p>One lodge owner described a guest who complained about road noise at a property that sits beside a highway, a fact listed in three places. The reply she wrote and deleted four times ended up two sentences long: thanks for staying, here is what we tell every guest before booking. Future guests, she said, read the reply more than the review.</p>
<blockquote>Future guests read the reply more than the review.</blockquote>
<h2>When it was right</h2>
<p>The harder story was the review that named a real problem: a housekeeping miss that had been happening for weeks. The owner fixed the checklist, thanked the guest publicly and invited them back. They came.</p>
[[BOOK]]
<h2>What they changed</h2>
<p>Most owners now read reviews once a week, not every hour. They answer every one, short and calm, and they keep a list of patterns rather than reacting to single nights.</p>
[[REFER]]
"""),
    dict(slug="hiring", c="run", t="Hiring when nobody answers the ad", m="9 min",
         p="What small properties are doing to find and keep housekeeping and front desk staff.",
         dek="Job boards are quiet and the season starts in six weeks. Owners share what actually filled their schedules.",
         body="""
<p>Ask a small hotel owner about staffing and you will hear the same sentence: we posted it everywhere and nobody applied. The owners who solved it stopped posting everywhere.</p>
<h2>Hire from the people already around you</h2>
<p>Referral bonuses paid to current staff, paid in two parts so the new hire stays past their first month, came up again and again. So did local churches, community colleges and the regulars at the café next door.</p>
<blockquote>The best housekeeper I ever had was a guest's daughter.</blockquote>
<h2>Make the schedule the benefit</h2>
<p>Large hotels win on pay. Small properties win on flexibility: school-hours shifts, set days off, and an owner who knows your name. Owners who led with that in the ad got answers.</p>
[[BOOK]]
<h2>Keep them through the second season</h2>
<p>The cost of hiring is in the first year. Owners who check in at thirty and ninety days, and who fix the small annoyances staff raise, said turnover dropped by half.</p>
[[REFER]]
"""),
    dict(slug="ota-commissions", c="money", t="Cutting OTA commissions in half", m="8 min",
         p="The direct-booking playbook from owners who moved most guests off third-party sites.",
         dek="Online travel agencies bring guests, and they take 15 to 25 percent of the bill. Owners on how they won the repeat guests back.",
         body="""
<p>No owner we interviewed wants to leave the big booking sites entirely. They bring first-time guests who would never have found a 25 room inn. The goal is simpler: make sure the second stay is booked direct.</p>
<h2>Win the second stay at the first checkout</h2>
<p>A card at the desk, a thank you email with a return-guest rate and a reason to book with you, like an upgrade or late checkout, moved more guests than any advertising.</p>
<blockquote>The booking sites can have the first night. The second one is ours.</blockquote>
<h2>Make direct easier than the app</h2>
<p>If your own booking page takes longer than the app, guests go back to the app. Owners who rebuilt their booking flow for phones saw direct share climb within a season.</p>
[[BOOK]]
<h2>Measure it monthly</h2>
<p>Track the share of nights booked direct, and the commission paid, every month. Owners who watched both numbers found the savings paid for the changes many times over.</p>
[[REFER]]
"""),
    dict(slug="short-term-rental-rules", c="news", t="New short-term rental rules: threat or gift?", m="5 min",
         p="City by city, how the latest regulations shift the field for independent hotels.",
         dek="Cities keep tightening rules on short-term rentals. For independent hotels the effect depends on where you are.",
         body="""
<p>Over the last few years many cities have added registration, caps or new taxes for short-term rentals. Independent hotel owners have watched closely, because those rentals compete for the same travelers.</p>
<h2>Where it helped</h2>
<p>In towns with strict caps, owners told us weekend demand moved back toward licensed properties, especially for groups and longer stays.</p>
<blockquote>We didn't change a thing. The rules changed who we were competing with.</blockquote>
<h2>Where it didn't</h2>
<p>Where enforcement is weak, the rules mostly added paperwork for everyone. Several owners said the same tax and inspection costs landed on them too.</p>
[[BOOK]]
<h2>What to watch</h2>
<p>Check your city and county agenda for rental ordinances, join your local lodging association and give comments when rules are drafted. Owners who showed up early shaped the outcome.</p>
[[REFER]]
"""),
]
for s in STORIES:
    s.setdefault("cover", False)
    s.setdefault("sample", True)
    if "body_file" in s:
        s["body"] = (ROOT / s["body_file"]).read_text(encoding="utf-8")
    # Sample stories stay locked ("Coming soon") until real interviews replace them.
    s["locked"] = s["sample"]
for c in COLUMNS:
    c["locked"] = not any(x["c"] == c["k"] and not x["locked"] for x in STORIES)

LOCK = ('<svg class="lockic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a5 5 0 0 0-5 5v3H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8a2 2 0 0 0-2-2h-1V7a5 5 0 0 0-5-5Zm-3 8V7a3 3 0 1 1 6 0v3H9Zm3 4a1.5 1.5 0 0 1 .75 2.8V18h-1.5v-1.2A1.5 1.5 0 0 1 12 14Z"/></svg>')
SOON = f'<span class="soon">{LOCK}Coming soon</span>'

# ---------- shared pieces ----------

def gem(g, size=None):
    st = f"background:radial-gradient(circle at 40% 35%,{g})"
    if size:
        st += f";width:{size}px;height:{size}px"
    return f'<span class="gem" style="{st}"></span>'


CTA_BAND = """<section class="band cta" id="talk"><div class="in">
  <div>
    <h2>Published by Erina Infrastructure</h2>
    <p>RIA Collective is run by Erina Infrastructure. We build the custom intelligence behind independent hotels and lodges, shaped around each property's story, guests and daily operations. If a story here sounds like your week, the first call is free.</p>
  </div>
  <a class="pill" href=""""+BOOK+"""">Book a free call</a>
</div></section>"""


def page(r, title, desc, body, current="", cta=True):
    """r is the relative path back to the site root ('' or '../')."""
    def link(href, label, key, cls=""):
        cur = ' aria-current="page"' if key == current else ""
        c = f' class="{cls}"' if cls else ""
        return f'<a href="{r}{href}"{c}{cur}>{label}</a>'
    nav = (link("index.html", "Home", "home") + link("articles/", "Columns", "columns")
           + link("apply.html", "Get featured", "apply") + f'<a class="pill" href="{r}index.html#subscribe">Subscribe</a>')
    full_title = "RIA Collective" if title == "RIA Collective" else f"{title} · RIA Collective"
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full_title)}</title>
<meta name="description" content="{escape(desc)}">
<meta property="og:title" content="{escape(full_title)}">
<meta property="og:description" content="{escape(desc)}">
<meta name="theme-color" content="#ff6a00">
<link rel="icon" href="{r}assets/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Mukta:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/style.css">
</head>
<body>
<canvas id="bg" aria-hidden="true"></canvas>
<div class="wrap">
<nav class="glass" aria-label="Main">
  <a class="logo" href="{r}index.html">{LOGO}RIA Collective</a>
  <div class="links">{nav}</div>
</nav>
{body}
{CTA_BAND if cta else ""}

<footer class="band"><div class="in glass">
  <span><b>RIA Collective</b> · Stories from America's independent hotels</span>
  <span><a href="{r}articles/">Columns</a> · <a href="{r}apply.html">Get featured</a> · <a href="{r}refer.html">Recommend an owner</a> · <a href="{r}privacy.html">Privacy policy</a></span>
  <span>Published by <a href="{ERINA}">Erina Infrastructure</a> · © 2026</span>
</div></footer>
</div>
<script src="{r}assets/config.js"></script>
<script src="{r}assets/forms.js"></script>
<script src="{r}assets/bg.js"></script>
</body>
</html>
"""


def art(c, i):
    g = COL[c]["g"]
    return (f'<div class="ph" style="background:radial-gradient(120% 120% at {20+i*12}% 10%,{g})">'
            f'<i style="width:90px;height:90px;left:{10+i*11}%;top:30px;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.9),rgba(255,255,255,.12) 60%);border:1px solid rgba(255,255,255,.7)"></i>'
            f'<i style="width:36px;height:36px;right:{12+i*5}%;top:18px;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.9),rgba(255,255,255,.1) 60%);border:1px solid rgba(255,255,255,.7)"></i>'
            '<i style="width:140%;height:60px;left:-20%;bottom:-30px;border-radius:50%;background:rgba(255,255,255,.35)"></i></div>')


def card(r, s, i):
    col = COL[s["c"]]
    href = f'{r}articles/{s["slug"]}.html'
    pic = (f'<div class="ph"><img src="{r}assets/img/{s["img"]}" alt="" loading="lazy"></div>' if s.get("img")
           else art(s["c"], i % 6))
    if s["locked"]:
        pic = pic[:-6] + f'<div class="lockover">{SOON}</div></div>'
    return (f'<div class="glass card{" locked" if s["locked"] else ""}"><a href="{href}" tabindex="-1" aria-hidden="true">{pic}</a><div class="bd">'
            f'<a class="kick" style="text-decoration:none;align-self:flex-start" href="{r}columns/{col["k"]}.html">{escape(col["n"])}</a>'
            f'<a class="go" href="{href}"><h3>{escape(s["t"])}</h3></a><p>{escape(s["p"])}</p>'
            f'<div class="meta">{s["m"]} read</div></div></div>')


def col_tiles(r):
    return "".join(
        f'<a class="glass col{" locked" if c["locked"] else ""}" href="{r}columns/{c["k"]}.html">{gem(c["g"])}'
        f'<b>{escape(c["n"])}</b><span>{escape(c["d"])}</span>{SOON if c["locked"] else ""}</a>'
        for c in COLUMNS)

def col_chip(href, c):
    return f'<a class="chip" href="{href}">{LOCK if c["locked"] else ""}{escape(c["n"])}</a>'


def book_box():
    return f"""<div class="glass box" style="margin-top:22px;display:flex;gap:16px;align-items:center;justify-content:space-between;flex-wrap:wrap"><p style="margin:0;max-width:62ch"><b>Every property runs differently.</b> Erina Infrastructure, publisher of RIA Collective, builds a custom system around your property's story, guests and daily operations, then runs it quietly in the background.</p><a class="pill" href="{BOOK}">Book a free call</a></div>"""


def subscribe_section():
    intro = """<section class="band" id="subscribe"><div class="in glass subbox">
  <div><h2>Join RIA Collective</h2><p style="margin:12px 0 0">New owner stories and the conversations behind them, straight to your inbox.</p></div>
  <div>"""
    if BEEHIIV_FORM:
        form = (f'<script async src="https://subscribe-forms.beehiiv.com/v3/loader.js" '
                f'data-beehiiv-form="{BEEHIIV_FORM}"></script>')
    else:
        form = """<form id="subForm" novalidate>
    <div class="row">
      <div><label for="subName">Your name</label><input id="subName" autocomplete="name" required></div>
      <div><label for="subEmail">Email address</label><input id="subEmail" type="email" placeholder="you@yourhotel.com" autocomplete="email" required></div>
    </div>
    <div class="hp" aria-hidden="true"><label>Leave this empty<input tabindex="-1" autocomplete="off"></label></div>
    <div style="margin-top:16px"><button class="pill" type="submit">Join free</button></div>
    <div class="ok" role="status" id="subOk"></div><div class="err" role="alert"></div>
  </form>"""
    return intro + "\n  " + form + "\n  </div>\n</div></section>"


def chips():
    return "".join(f'<button type="button" class="chip" aria-pressed="false">{escape(c["n"])}</button>' for c in COLUMNS)


STEPS = """<ul class="steps">
      <li><span class="gem" style="background:radial-gradient(circle at 40% 35%,#ffe27a,#ff7a00 60%,#c2360a)"></span><span><b>Apply.</b> Tell us about your property and what you're dealing with this year.</span></li>
      <li><span class="gem" style="background:radial-gradient(circle at 40% 35%,#fff3c4,#ffb800 60%,#e07a00)"></span><span><b>A 20 minute call.</b> We send the questions ahead, you talk, we do the writing.</span></li>
      <li><span class="gem" style="background:radial-gradient(circle at 40% 35%,#ffd2a8,#ff5a1f 60%,#a8280a)"></span><span><b>You're published.</b> Your feature goes out to the newsletter.</span></li>
    </ul>"""

# ---------- pages ----------

def home():
    r = ""
    cover = next(s for s in STORIES if s["cover"])
    latest = STORIES[:6]
    cover_pic = (f'<img src="assets/img/{cover["img"]}" alt="">' if cover.get("img") else "")
    body = f"""<main>
<section class="band hero" id="top"><div class="in">
  <div class="mast">
    <h1>RIA<br>Collective</h1>
    <div class="glass tag">
      <p>The magazine for independent hotel owners, written from the voices of independent hotel owners. Honest talk on pricing, staffing, guests and the quiet part nobody says out loud.</p>
      <a class="pill" href="#subscribe">Get the newsletter</a>
    </div>
  </div>

  <div class="glass feat">
    <div class="art" aria-hidden="true">{cover_pic}<svg viewBox="0 0 600 400" preserveAspectRatio="xMidYMid slice"><defs><radialGradient id="b1" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".35" stop-color="#ffe7a3" stop-opacity=".55"/><stop offset="1" stop-color="#ff7a00" stop-opacity=".15"/></radialGradient><linearGradient id="rb" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".7"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs><path d="M-20 300 C 140 180, 300 380, 620 210" stroke="url(#rb)" stroke-width="34" fill="none" opacity=".55"/><path d="M-20 330 C 160 230, 320 420, 620 250" stroke="#fff" stroke-width="2" fill="none" opacity=".6"/><g transform="translate(300 190)"><circle r="120" fill="url(#b1)" stroke="#fff" stroke-opacity=".8" stroke-width="2"/><ellipse cx="-10" cy="-62" rx="78" ry="38" fill="#fff" opacity=".55"/><g fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"><circle cx="-34" cy="0" r="30"/><path d="M-4 0 H 72 M 46 0 V 26 M 66 0 V 20"/></g></g><circle cx="110" cy="110" r="26" fill="url(#b1)" stroke="#fff" stroke-opacity=".7"/><circle cx="500" cy="300" r="40" fill="url(#b1)" stroke="#fff" stroke-opacity=".7"/><circle cx="520" cy="90" r="14" fill="url(#b1)" stroke="#fff" stroke-opacity=".7"/></svg></div>
    <div class="txt">
      <span class="kick">{escape(COL[cover["c"]]["n"])}</span>
      <h2>{escape(cover["t"])}</h2>
      <p>{escape(cover["p"])}</p>
      <div class="meta">Cover story · {cover["m"]} read</div>
      <a class="pill" href="articles/{cover["slug"]}.html">Read the story</a>
    </div>
  </div>
</div></section>

<section class="band" id="columns"><div class="in">
  <div class="head"><h2>Columns</h2><a class="pill ghost" href="articles/">All columns</a></div>
  <div class="cols">{col_tiles(r)}</div>
</div></section>

{subscribe_section()}

<section class="band" id="stories"><div class="in">
  <div class="head"><h2>Latest stories</h2><a class="pill ghost" href="articles/">All stories</a></div>
  <div class="grid">{"".join(card(r, s, i) for i, s in enumerate(latest))}</div>
  {book_box()}
</div></section>

<section class="band" id="featured"><div class="in split">
  <div>
    <h2>Every story here starts with an owner</h2>
    <p style="margin-top:14px">RIA Collective features owners of independent hotels, inns and lodges. If you have a story about building, running or saving an independent property, we want to hear it.</p>
    {STEPS}
  </div>
  <div class="glass">
    <h3>Apply to be featured</h3>
    <p style="margin-top:10px">It takes about two minutes. Pick the topics you'd like to talk about and tell us a little about your property.</p>
    <div style="display:flex;gap:10px;flex-wrap:wrap"><a class="pill" href="apply.html">Apply now</a><a class="pill ghost" href="refer.html">Recommend an owner</a></div>
  </div>
</div></section>
</main>"""
    return page(r, "RIA Collective",
                "The magazine for independent hotel owners, written from the voices of independent hotel owners.", body)


def coming_soon(r, kick_html, title, what, back_href, back_label, gem_g=None):
    """Page shown for a locked column or article."""
    g = gem(gem_g, 56) if gem_g else ""
    return f"""<main>
<section class="band hero"><div class="in">
  <div class="glass page-head soonpage">
    <a class="back" href="{back_href}">← {back_label}</a><br>
    {g}{kick_html}
    <h1>{escape(title)}</h1>
    <p class="soonbig">{LOCK}Coming soon</p>
    <p>{what} We're interviewing independent hotel and lodge owners for it now.</p>
    <p style="margin-top:12px"><b>Want to be featured in this upcoming {"article" if "story" in what else "column"}?</b> Apply and tell us your story.</p>
    <div class="colnav"><a class="pill" href="{r}apply.html">Apply to be featured</a><a class="pill ghost" href="{r}articles/{STORIES[0]["slug"]}.html">Read the cover story</a></div>
  </div>
</div></section>
</main>"""


def article(s):
    r = "../"
    col = COL[s["c"]]
    if s["locked"]:
        kick = f'<a class="kick" style="text-decoration:none" href="{r}columns/{col["k"]}.html">{escape(col["n"])}</a>'
        body = coming_soon(r, kick, s["t"], "This story is still being written.", f"{r}articles/", "All columns")
        return page(r, f'{s["t"]} (coming soon)', s["p"], body, "columns")
    book = f"""<div class="box">
      <h3>Built around your property</h3>
      <p>RIA Collective is published by Erina Infrastructure. No two hotels run the same way, so we build a custom system around how yours works and run it in the background. The first call is free.</p>
      <a class="pill" href="{BOOK}">Book a free call</a>
    </div>"""
    refer = f"""<div class="box">
      <h3>Know an owner with a story like this?</h3>
      <p>We feature the voices behind America's independent hotels. Send them our way.</p>
      <a class="pill ghost" href="{r}refer.html">Recommend an owner</a>
    </div>"""
    content = s["body"].replace("[[BOOK]]", book).replace("[[REFER]]", refer)
    related = [x for x in STORIES if x["slug"] != s["slug"] and x["c"] == s["c"]]
    related += [x for x in STORIES if x["slug"] != s["slug"] and x not in related]
    meta = " · ".join(x for x in [("Cover story" if s["cover"] else ""), s.get("byline", ""), f'{s["m"]} read',
                                   ("Sample article for layout" if s["sample"] else "")] if x)
    body = f"""<main>
  <div class="band"><article class="glass">
    <a class="back" href="{r}articles/">← All columns</a><br>
    <a class="kick" style="text-decoration:none" href="{r}columns/{col["k"]}.html">{escape(col["n"])}</a>
    <h1>{escape(s["t"])}</h1>
    <p class="dek">{escape(s["dek"])}</p>
    <p class="meta">{meta}</p>
{content}
  </article>
  <div class="in related"><div class="head"><h2>Keep reading</h2></div>
    <div class="grid">{"".join(card(r, x, i) for i, x in enumerate(related[:2]))}</div>
  </div></div>
</main>"""
    return page(r, s["t"], s["dek"], body, "columns")


def articles_index():
    r = "../"
    links = "".join(col_chip(f'{r}columns/{c["k"]}.html', c) for c in COLUMNS)
    body = f"""<main>
<section class="band hero"><div class="in">
  <div class="glass page-head">
    <span class="kick">Every story</span>
    <h1>Columns</h1>
    <p>Owner interviews, numbers and the conversations behind them. Each column follows one part of running an independent property. Browse every story, or pick a column.</p>
    <div class="colnav">{links}</div>
  </div>
  <div class="cols" style="margin-bottom:22px">{col_tiles(r)}</div>
  <div class="grid">{"".join(card(r, s, i) for i, s in enumerate(STORIES))}</div>
  {book_box()}
</div></section>
{subscribe_section()}
</main>"""
    return page(r, "Columns", "Every RIA Collective story and column for independent hotel owners.", body, "columns")


def columns_index():
    """The old Columns hub now lives on the merged page at articles/."""
    return """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Columns · RIA Collective</title>
<meta http-equiv="refresh" content="0; url=../articles/"><link rel="canonical" href="../articles/">
</head><body><p><a href="../articles/">Go to Columns</a></p></body></html>
"""


def column_page(c):
    r = "../"
    if c["locked"]:
        body = coming_soon(r, "", c["n"], f'{escape(c["d"])}. The first stories in this column are still being written.',
                           f"{r}articles/", "All columns", c["g"])
        return page(r, f'{c["n"]} (coming soon)', f'{c["n"]}: {c["d"]}.', body, "columns")
    items = [s for s in STORIES if s["c"] == c["k"]]
    grid = ("".join(card(r, s, i) for i, s in enumerate(items)) if items else
            '<div class="glass empty"><p style="margin:0">The first stories for this column are being written now.</p></div>')
    others = "".join(col_chip(f'{x["k"]}.html', x) for x in COLUMNS if x["k"] != c["k"])
    body = f"""<main>
<section class="band hero"><div class="in">
  <div class="glass page-head">
    {gem(c["g"], 56)}
    <h1>{escape(c["n"])}</h1>
    <p>{escape(c["d"])}.</p>
    <div class="colnav">{others}</div>
  </div>
  <div class="grid">{grid}</div>
  {book_box()}
</div></section>
<section class="band"><div class="in glass" style="padding:clamp(22px,3vw,36px);display:flex;gap:16px;align-items:center;justify-content:space-between;flex-wrap:wrap">
  <p style="margin:0;max-width:62ch"><b>Have a story for {escape(c["n"])}?</b> We feature owners of independent hotels, inns and lodges.</p>
  <a class="pill" href="../apply.html">Apply to be featured</a>
</div></section>
</main>"""
    return page(r, c["n"], f'{c["n"]}: {c["d"]}.', body, "columns")


def apply_page():
    r = ""
    body = f"""<main>
<section class="band hero" id="featured"><div class="in split">
  <div>
    <div class="glass page-head">
      <span class="kick">Get featured</span>
      <h1>Every story starts with an owner</h1>
      <p>RIA Collective features owners of independent hotels, inns and lodges. If you have a story about building, running or saving an independent property, we want to hear it.</p>
      {STEPS}
    </div>
  </div>
  <form class="glass" id="featForm" novalidate>
    <h3>Apply to be featured</h3>
    <div class="row">
      <div><label for="fName">Your name</label><input id="fName" required autocomplete="name"></div>
      <div><label for="fRole">Your role</label><select id="fRole"><option>Owner</option><option>Founder</option><option>General manager</option><option>Family operator</option></select></div>
    </div>
    <div class="row">
      <div><label for="fProp">Property name</label><input id="fProp" required></div>
      <div><label for="fRooms">Number of rooms</label><input id="fRooms" type="number" min="1" max="500" inputmode="numeric"></div>
    </div>
    <div class="row">
      <div><label for="fPhone">Phone number</label><input id="fPhone" type="tel" autocomplete="tel" required placeholder="(555) 555-0100"></div>
      <div><label for="fEmail">Email</label><input id="fEmail" type="email" autocomplete="email" placeholder="you@yourhotel.com"></div>
    </div>
    <div class="row">
      <div><label for="fCity">City and state</label><input id="fCity" placeholder="Asheville, NC"></div>
      <div><label for="fIg">Instagram handle (optional)</label><input id="fIg" placeholder="@yourhotel"></div>
    </div>
    <label id="topicL">What topic would you like to talk about?</label>
    <div class="chips" id="chips" role="group" aria-labelledby="topicL">{chips()}</div>
    <label for="fPain">Tell us a little more (optional)</label>
    <textarea id="fPain" placeholder="A story, a struggle or a win you'd like to share"></textarea>
    <h3 style="margin-top:22px;font-size:19px">Know another owner we should feature? (optional)</h3>
    <div class="row">
      <div><label for="rName">Their name</label><input id="rName"></div>
      <div><label for="rPhone">Their phone</label><input id="rPhone" type="tel"></div>
    </div>
    <label for="rEmail">Their email</label><input id="rEmail" type="email">
    <div class="hp" aria-hidden="true"><label>Leave this empty<input tabindex="-1" autocomplete="off"></label></div>
    <div style="margin-top:16px"><button class="pill" type="submit">Send application</button></div>
    <div class="ok" id="featOk" role="status"></div><div class="err" role="alert"></div>
  </form>
</div></section>
</main>"""
    return page(r, "Apply to be featured", "Owners of independent hotels, inns and lodges: apply to be featured in RIA Collective.", body, "apply")


def refer_page():
    r = ""
    body = """<main>
<section class="band hero"><div class="in split">
  <div class="glass page-head">
    <span class="kick">Recommend an owner</span>
    <h1>Know an owner with a story?</h1>
    <p>We feature the voices behind America's independent hotels, inns and lodges. Tell us who to talk to and we'll reach out, mentioning you sent them.</p>
  </div>
  <form class="glass" id="refForm" novalidate>
    <h3>Who should we feature?</h3>
    <div class="row">
      <div><label for="rfName">Their name</label><input id="rfName" required></div>
      <div><label for="rfProp">Their property</label><input id="rfProp"></div>
    </div>
    <div class="row">
      <div><label for="rfPhone">Their phone</label><input id="rfPhone" type="tel"></div>
      <div><label for="rfEmail">Their email</label><input id="rfEmail" type="email"></div>
    </div>
    <div class="row">
      <div><label for="rfCity">City and state</label><input id="rfCity" placeholder="Asheville, NC"></div>
      <div><label for="rfIg">Instagram handle (optional)</label><input id="rfIg" placeholder="@theirhotel"></div>
    </div>
    <label for="rfWhy">Why should we talk to them? (optional)</label>
    <textarea id="rfWhy" placeholder="What makes their story worth telling"></textarea>
    <h3 style="margin-top:22px;font-size:19px">About you</h3>
    <div class="row">
      <div><label for="yName">Your name</label><input id="yName" required autocomplete="name"></div>
      <div><label for="yEmail">Your email</label><input id="yEmail" type="email" autocomplete="email"></div>
    </div>
    <label for="yPhone">Your phone (optional)</label><input id="yPhone" type="tel" autocomplete="tel">
    <div class="hp" aria-hidden="true"><label>Leave this empty<input tabindex="-1" autocomplete="off"></label></div>
    <p class="note">We need a phone number or email for the owner you recommend.</p>
    <div style="margin-top:16px"><button class="pill" type="submit">Send recommendation</button></div>
    <div class="ok" id="refOk" role="status"></div><div class="err" role="alert"></div>
  </form>
</div></section>
</main>"""
    return page(r, "Recommend an owner", "Recommend an independent hotel owner to be featured in RIA Collective.", body, "refer")


def book_page():
    r = ""
    tiles = "".join(f'<div class="tile"><b>{a}</b><span>{b}</span></div>' for a, b in [
        ("Property", "Your story and the stay you promise"), ("Team", "Front desk, housekeeping, upkeep"),
        ("Bookings", "Direct, booking sites, cancellations"), ("Money", "Rates, occupancy, cash, costs")])
    trio = "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in [
        ("Listen", "you talk first"), ("Find", "the biggest leak"), ("Plan", "a clear next step")])
    fit = "".join(f"<li><b>{a}</b> {b}</li>" for a, b in [
        ("Commission-heavy bookings.", "Booking sites take a cut of nights you could have booked direct."),
        ("Empty nights and soft seasons.", "Midweek gaps and slow months nobody plans for until they arrive."),
        ("Owner bottlenecks.", "Check-ins, refunds, repairs and answers all wait on you."),
        ("Guest messages everywhere.", "Questions arriving by phone, email, text and three booking sites at once."),
        ("Housekeeping and maintenance chaos.", "Turnovers, repairs and supplies tracked on paper or in someone's head."),
        ("Rates set by gut feel.", "Prices that don't move with demand, local events or the season."),
        ("Repetitive admin that could run itself.", "Confirmations, pre-arrival messages, review requests and reports done by hand.")])
    bring = "".join(f"<li>{x}</li>" for x in [
        "Your property type and roughly how many rooms or units",
        "Roughly what you brought in last year, and your busy and slow months",
        "Where bookings come from and the tools you use",
        "The one problem you'd fix first if you could"])
    body = f"""<main>
<section class="band hero"><div class="in split bookhero">
  <div class="glass page-head">
    <span class="kick">Ria Collective Structured · for RIA Collective readers</span>
    <h1>The custom-built system behind your property.</h1>
    <p>If a story in <a href="{r}index.html">RIA Collective</a> sounded like your week, this is where we talk about yours.</p>
    <p style="margin-top:12px">Ria Collective Structured, the publisher of RIA Collective, builds one system around your property: its story, the experience it promises every guest, and the way you and your team run it day to day. Then it works quietly in the background, filling empty nights, keeping bookings, guest messages, housekeeping and upkeep in order, and showing you exactly where your money goes.</p>
    <div class="colnav"><a class="pill" href="#book">Pick a time for a free call</a><a class="pill ghost" href="#call">What happens on the call</a></div>
    <p class="note">For small lodges, cabin resorts, boutique hotels, family inns and other independent stays.</p>
  </div>
  <aside class="glass callcard">
    <div class="cc-head"><h3>Discovery call</h3><span class="kick">Free · founder to founder</span></div>
    <div class="tiles">{tiles}</div>
    <a class="pill" style="width:100%" href="#book">Book my call</a>
    <div class="trio">{trio}</div>
  </aside>
</div></section>

<section class="band" id="call"><div class="in glass panel">
  <span class="kick">The call</span>
  <h2>What happens on the call</h2>
  <ol class="bsteps">
    <li><span class="num">01</span><h3>You talk, I listen</h3>
      <p>Every call is led by me, the founder of Ria Collective Structured and the publisher of <a href="{r}index.html">RIA Collective</a>. Not a sales rep, and not a script.</p>
      <p>I only do founder-to-founder calls because I know what building something from nothing takes. You carry the vision, the guests, the staff and the upkeep, often all on the same night, and make big calls on numbers you're not sure you trust. Another founder hears that without needing it explained.</p>
      <p>So you lead. Tell me the story behind your property, the stay it promises, how you and your team work, and what keeps getting in the way. I listen first and I don't pitch.</p></li>
    <li><span class="num">02</span><h3>We find the leak</h3>
      <p>My team and I look at where time and money are being wasted, then trace each problem to its root cause instead of patching symptoms. Empty midweek nights, commission-heavy bookings, slow guest replies and an owner buried in admin are usually signs of something underneath: a missing process, numbers nobody connects, or work that should already run itself. If you've read our <a href="{r}articles/{STORIES[0]["slug"]}.html">cover story</a>, this is where we answer its big question for your property.</p></li>
    <li><span class="num">03</span><h3>Where clarity becomes momentum</h3>
      <p>If you want to move forward, a full proposal lands in your inbox, laying out the system we'd build for your property. When you're ready, my team and I begin with a complete Business Audit, included in your initial price. Then we build the system around your property.</p></li>
  </ol>
</div></section>

<section class="band"><div class="in glass panel split">
  <div><span class="kick">Who it's for</span><h2>Good fit if you're facing…</h2><ul class="bchecks">{fit}</ul></div>
  <div><span class="kick">Before the call</span><h2>Come ready with</h2><ul class="bchecks">{bring}</ul></div>
</div></section>

<section class="band" id="book"><div class="in glass panel">
  <span class="kick">Book</span>
  <h2>Pick a time</h2>
  <p class="note" style="margin:8px 0 16px">Times show in your own time zone.</p>
  <div id="calendly" class="cal"></div>
  <noscript><p>Turn on JavaScript to see open times, or <a href="{CALENDLY_URL}">book on Calendly</a>.</p></noscript>
</div></section>
<script>
(()=>{{const box=document.getElementById('calendly');
const q=new URLSearchParams({{hide_gdpr_banner:'1',hide_landing_page_details:'1',background_color:'fffaf3',text_color:'2a1405',primary_color:'ff6a00'}});
box.className='cal calendly-inline-widget';box.dataset.url='{CALENDLY_URL}?'+q;
const s=document.createElement('script');s.src='https://assets.calendly.com/assets/external/widget.js';s.async=true;document.body.appendChild(s);}})();
</script>
</main>"""
    return page(r, "Book a free call", "Book a free founder-to-founder discovery call with Ria Collective Structured, publisher of RIA Collective.", body, "book", cta=False)


def privacy_page():
    r = ""
    body = f"""<main>
  <div class="band"><article class="glass">
    <span class="kick">Last updated December 2026</span>
    <h1>Privacy policy</h1>
    <p class="dek">RIA Collective is published by Erina Infrastructure. This page explains what we collect on this site and what we do with it.</p>
    <h2>What we collect</h2>
    <p><b>Newsletter signups.</b> When you join the newsletter we collect your name and email address. Our newsletter is sent through beehiiv, which stores your details so we can email you new issues.</p>
    <p><b>Applications and recommendations.</b> When you apply to be featured or recommend an owner, we collect what you type into the form: names, property details, phone numbers, email addresses, location, Instagram handle and anything you write to us. These are stored in a private Google Sheet that only our team can see.</p>
    <p><b>Basic technical data.</b> Like most websites, our hosting provider (GitHub Pages), our font provider (Google Fonts) and beehiiv may log standard technical information such as your IP address and browser type when the page loads.</p>
    <h2>How we use it</h2>
    <p>We use your information to send the newsletter you asked for, to contact you about being featured, and to reach out to owners who were recommended to us. If you applied or were recommended, we may also tell you about Erina Infrastructure's services. We do not sell or rent your information to anyone.</p>
    <h2>Your choices</h2>
    <p>Every newsletter email has an unsubscribe link. To see, correct or delete the information we hold about you, reply to any RIA Collective email and we will take care of it.</p>
    <h2>Changes</h2>
    <p>If we change this policy we will update this page and the date at the top.</p>
  </article></div>
</main>"""
    return page(r, "Privacy policy", "How RIA Collective collects and uses your information.", body)


def not_found():
    # 404 is served at any depth, so it uses absolute links to the project site root.
    r = "/-ria-collective/"
    body = f"""<main><section class="band hero"><div class="in">
  <div class="glass page-head"><span class="kick">404</span><h1>Page not found</h1>
  <p>That page has moved or never existed.</p>
  <div class="colnav"><a class="pill" href="{r}index.html">Go to the homepage</a><a class="pill ghost" href="{r}articles/">Browse columns</a></div></div>
</div></section></main>"""
    return page(r, "Page not found", "Page not found.", body)


def write(path, html):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html, encoding="utf-8")
    print("wrote", path)


if __name__ == "__main__":
    write("index.html", home())
    write("apply.html", apply_page())
    write("refer.html", refer_page())
    write("404.html", not_found())
    write("privacy.html", privacy_page())
    write("book.html", book_page())
    write("articles/index.html", articles_index())
    write("columns/index.html", columns_index())
    for s in STORIES:
        write(f"articles/{s['slug']}.html", article(s))
    for c in COLUMNS:
        write(f"columns/{c['k']}.html", column_page(c))
