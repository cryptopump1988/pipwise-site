#!/usr/bin/env python3
"""Builds the Pipwise Labs multi-page site (Design 1 · Studio Dark) into the repo."""
import os, sys
ROOT = sys.argv[1]

PAGES = [("/", "Home"), ("/build/", "Websites & apps"), ("/ai/", "AI & automation"),
         ("/growth/", "Growth"), ("/bi/", "Data & BI"), ("/agencies/", "Agencies")]

FAV = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2308090B'/%3E"
       "%3Cpath d='M20 46V18h13a9 9 0 0 1 0 18H20' fill='none' stroke='%23F2F2F0' stroke-width='6' stroke-linecap='round'/%3E%3Cpath d='M40 46 50 18' stroke='%234D7CFF' stroke-width='6' stroke-linecap='round'/%3E%3C/svg%3E")

def head(title, desc, path):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://pipwise.store{path}">
<meta property="og:image" content="https://pipwise.store/img/ai-receptionist.jpg">
<link rel="icon" href="{FAV}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v=2">
</head>
<body>
"""

def header(path):
    links = "".join(f'<a href="{p}"{" aria-current=\"page\"" if p == path else ""}>{n}</a>' for p, n in PAGES[1:])
    return f"""<header class="top"><div class="wrap">
<a class="brand" href="/">pipwise<span>/</span>labs</a>
<nav class="nav" id="nav" aria-label="Main">{links}<a href="/#work">Work</a></nav>
<a class="pill" href="/#preview">Free preview ↗</a>
<button class="navbtn" aria-label="Menu" aria-controls="nav" aria-expanded="false"><svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 6h14M3 10h14M3 14h14" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>
</div></header>
"""

FOOT = """<footer class="ft"><div class="wrap">
<span>© 2026 Pipwise Labs · Websites, apps, AI, growth and business intelligence · US · UK · Ireland · Europe · UAE</span>
<nav aria-label="Footer"><a href="/build/">Websites &amp; apps</a><a href="/ai/">AI &amp; automation</a><a href="/growth/">Growth</a><a href="/bi/">Data &amp; BI</a><a href="/agencies/">Agencies</a><a href="/trading.html">Trading communities</a><a href="mailto:amitbakale@gmail.com">amitbakale@gmail.com</a></nav>
</div></footer>
<script src="/assets/site.js?v=2"></script>
</body>
</html>
"""

def preview_form(title="Let's build yours.", sub="Tell us where to find your business. You get a free homepage preview within two working days. No card, no obligation."):
    return f"""<section id="preview" class="cta line"><div class="wrap">
<h2>{title}</h2>
<p class="lead" style="margin:0 auto">{sub}</p>
<form class="form" id="pf">
<label>Business name<input id="f1" required autocomplete="organization"></label>
<label>Your email<input id="f3" type="email" required autocomplete="email"></label>
<label class="full">Website, Google or Facebook link<input id="f2" placeholder="So we can use your real services and prices"></label>
<label class="full">What do you need?<select id="f4"><option>Free homepage preview</option><option>Website or app</option><option>AI phone agent / receptionist</option><option>Google reviews / SEO / social</option><option>Business dashboard (BI)</option><option>White-label for my agency</option></select></label>
<button type="submit">Send my request</button>
</form>
<p class="note">Opens your email app with the details filled in. We reply within one working day.</p>
</div></section>
"""

def rows(items):
    return '<div class="rows">' + "".join(
        f'<div class="r"><em>{i+1:02d}</em><b>{n}</b><span>{d}</span><i>{t}</i></div>' for i, (n, d, t) in enumerate(items)) + "</div>"

WORK = [("preview/#smile-studio", "dental", "Clinic · dental", "Smile Studio Dental", "Booking, prices and AI receptionist"),
        ("preview/#harbour-physio", "physio", "Clinic · physio", "Harbour Physio", "Online booking with intake forms"),
        ("preview/#fade-factory", "barber", "Salon · barber", "Fade Factory", "Book-a-chair site with reviews"),
        ("preview/#sparkle-co", "cleaning", "Trades · cleaning", "Sparkle &amp; Co", "Instant quotes and booking"),
        ("preview/#green-light", "driving", "Education · driving", "Green Light Driving", "Lesson packages and booking"),
        ("preview/#bright-minds", "tutor", "Education · tutoring", "Bright Minds Tutoring", "Subjects, slots and payments")]

def work_grid(n=6):
    out = '<div class="work">'
    for href, img, tag, name, desc in WORK[:n]:
        out += (f'<a class="wk" href="/{href}" target="_blank" rel="noopener"><div class="im"><img src="/img/{img}-sm.jpg" alt="{name} website demo" loading="lazy" width="800" height="500"></div>'
                f'<div class="t"><small>{tag.upper()}</small><h3>{name}</h3><p>{desc} · open the live demo ↗</p></div></a>')
    return out + "</div>"

BUNDLES = """<section class="band"><div class="wrap">
<h2 class="sec">Bundles by trade</h2>
<p class="sub">Everything a business like yours needs, at one monthly price. 3-month minimum, then month to month.</p>
<div class="bund">
<div class="bd"><div class="who">Clinics · physio, dental, osteo</div><div class="p">$299 <small>setup + $149/mo</small></div><p>Website, online booking, intake forms and deposits, AI phone agent, review booster.</p></div>
<div class="bd dark"><div class="who">Trades · most popular</div><div class="p">$149 <small>setup + $99/mo</small></div><p>Missed-call text-back, AI phone agent, Google profile and review booster. Website on subscription if you have none.</p></div>
<div class="bd"><div class="who">Salons · barbers, beauty, groomers</div><div class="p">$149 <small>setup + $129/mo</small></div><p>Booking site, review booster, WhatsApp automation, 12 social posts a month.</p></div>
</div>
<p class="note" style="color:#4A4E57">Prices in USD; we quote the same numbers in £ for the UK and € for Ireland and Europe.</p>
</div></section>
"""

STEPS = """<section class="line"><div class="wrap">
<h2 class="sec">How it works</h2>
<div class="steps">
<div><b>1 · Free preview</b>We build your homepage (or a dashboard health check) first, so you see it before paying.</div>
<div><b>2 · Fixed price</b>A bundle for your trade or single services. 50% upfront, 50% on handover.</div>
<div><b>3 · Live in ~7 days</b>On your own domain and accounts. You own everything.</div>
<div><b>4 · 3 months of care</b>Fixes, small changes and support included. Then monthly or annual care, or nothing.</div>
</div></div></section>
"""

def page(path, title, desc, body):
    d = os.path.join(ROOT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(head(title, desc, path) + header(path) + "<main>" + body + "</main>" + FOOT)

# ---------------- HOME ----------------
home = f"""
<link rel="stylesheet" href="/assets/hero3d.css?v=1">
<section class="hero"><div class="wrap">
<div class="tx">
<p class="kick">Digital · AI · Data studio</p>
<h1 class="big">We build the engine behind <span class="b">your business.</span></h1>
<p class="lead" style="margin-top:30px">Websites, apps, AI phone agents, automations, Google reviews and business dashboards for clinics, trades, salons, agencies and online stores. Live in about a week, with three months of care on every build.</p>
<div class="btns"><a class="btn" href="#preview">Get a free homepage preview</a><a class="btn ghost" href="#work">See live demos ↓</a></div>
</div>
<div class="vis"><div class="stage" id="stage" aria-hidden="true"><div class="spin" id="spin"></div></div>
<div class="capn"><button type="button" id="hprev" aria-label="Previous service"><svg width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 4 6 9l5 5"/></svg></button><a id="hcap" href="/build/">Websites</a><button type="button" id="hnext" aria-label="Next service"><svg width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m7 4 5 5-5 5"/></svg></button></div></div>
</div>
<div class="wrap"><div class="stats">
<div><b>~7 days</b><span>brief to live</span></div><div><b>3 months</b><span>care included</span></div>
<div><b>16</b><span>services, one team</span></div><div><b>100%</b><span>yours: your domain, your accounts</span></div>
</div></div></section>

<section id="services"><div class="wrap">
<h2 class="sec">What we do</h2>
<p class="sub">Four practices. Open one to see every service, what's included and the price.</p>
<div class="areas">
<a class="area" href="/build/"><span class="n">01 · Build</span><h3>Websites &amp; apps</h3><p>The front door of your business: fast, credible and built to take bookings and orders.</p><ul><li>Websites</li><li>Web &amp; mobile apps</li><li>Online ordering &amp; shops</li><li>Intake forms &amp; payments</li></ul><span class="go">Explore websites &amp; apps →</span></a>
<a class="area" href="/ai/"><span class="n">02 · AI</span><h3>AI &amp; automation</h3><p>Assistants and workflows that answer, book and follow up around the clock.</p><ul><li>AI phone agent</li><li>AI receptionist</li><li>WhatsApp automation</li><li>Business automation</li></ul><span class="go">Explore AI &amp; automation →</span></a>
<a class="area" href="/growth/"><span class="n">03 · Growth</span><h3>Reviews, SEO &amp; marketing</h3><p>Get found on Google, collect 5-star reviews and stay in front of past customers.</p><ul><li>Google profile &amp; reviews</li><li>Local SEO</li><li>Social media content</li><li>Email marketing</li></ul><span class="go">Explore growth →</span></a>
<a class="area" href="/bi/"><span class="n">04 · Data</span><h3>Business intelligence</h3><p>Your sales, bookings, ads and profit on one live dashboard, with an analyst's monthly note.</p><ul><li>Live dashboards</li><li>Monthly analyst report</li><li>Lead lists &amp; data</li><li>Free health check</li></ul><span class="go">See sample dashboards →</span></a>
</div>
<p class="note" style="margin-top:22px">Agency or community owner? See <a href="/agencies/" style="color:var(--ac2)">white-label builds and Telegram/Discord bots →</a></p>
</div></section>

<section id="work" class="line"><div class="wrap">
<h2 class="sec">Live demos</h2>
<p class="sub">Real, working sample sites with booking built in. Every business we contact gets its own free preview like these.</p>
{work_grid()}
<div class="split" style="margin-top:56px">
<div><p class="kick">Business intelligence</p><h2 class="sec" style="font-size:clamp(32px,4vw,52px)">Four sample dashboards, <span class="b">ready to explore.</span></h2><p class="lead">Online store, clinic group, restaurant group and an agency client report, each with an analyst note.</p><div class="btns"><a class="btn" href="/bi/">Open the dashboards</a></div></div>
<div class="bars3d" aria-hidden="true"><i style="height:30%"></i><i style="height:46%"></i><i style="height:40%"></i><i style="height:64%"></i><i class="on" style="height:82%"></i><i class="on" style="height:100%"></i></div>
</div>
</div></section>
{BUNDLES}{STEPS}
<section class="line"><div class="wrap">
<h2 class="sec">Questions</h2>
<details><summary>Do I really get a free preview?</summary><p>Yes. Send us your business name and a link to your Google or Facebook page. We build a homepage with your services and a booking button within two working days. If you don't like it, you've lost nothing.</p></details>
<details><summary>Who owns the website and accounts?</summary><p>You do. Everything goes live on your own domain, hosting and accounts. If you stop paying for care, your site and tools keep running.</p></details>
<details><summary>What happens after the 3 months of care?</summary><p>You choose: monthly care, annual maintenance (two months free), or nothing at all. We never switch anything off.</p></details>
<details><summary>Where are your clients?</summary><p>We work with businesses in the US, UK, Ireland, Europe and the UAE, remotely, by email, WhatsApp or video call.</p></details>
</div></section>
{preview_form()}
<script src="/assets/hero3d.js?v=1"></script>
"""
page("/", "Pipwise Labs · Websites, AI phone agents, reviews and dashboards for local businesses",
     "Websites, online booking, AI phone agents, automations, Google reviews, SEO and business dashboards for clinics, trades, salons, agencies and online stores. Free homepage preview, live in about a week.", home)

def sub_header(crumb, h1, lead, extra=""):
    return f"""<section class="ph"><div class="wrap">
<p class="crumb"><a href="/">Home</a> / {crumb}</p>
<h1>{h1}</h1><p class="lead">{lead}</p>{extra}
</div></section>"""

# ---------------- BUILD ----------------
build = sub_header("Websites &amp; apps", 'Websites &amp; apps that <span style="color:var(--ac)">take bookings.</span>',
    "Fast, mobile-first websites, apps and online shops with your real services, prices and booking built in. See your homepage free before you pay.",
    '<div class="btns"><a class="btn" href="#preview">Get a free homepage preview</a><a class="btn ghost" href="#demos">Open the live demos ↓</a></div>') + f"""
<section><div class="wrap"><div class="cards">
<div class="card"><h3>Websites</h3><p>Up to 6 pages, mobile-first and fast, with booking and contact built in.</p><ul><li>Your services, prices and photos</li><li>Online booking or enquiry form</li><li>WhatsApp and click-to-call buttons</li><li>Google Business and basic SEO set up</li></ul><div class="pr">$99 <small>setup + $49/mo, hosting and changes included</small></div><p class="note">Or one-time $399 with 3 months of care.</p></div>
<div class="card"><h3>Web &amp; mobile apps</h3><p>Booking apps, customer apps, client portals and dashboards for Android and iOS.</p><ul><li>Loyalty cards and customer accounts</li><li>Client portals with logins</li><li>Phone app (PWA or Android/iOS)</li><li>Scoped to your requirements</li></ul><div class="pr">from $990 <small>+ optional $79/mo care</small></div></div>
<div class="card"><h3>Online ordering &amp; shops</h3><p>Online menus and product shops with card payments, collection and delivery options.</p><ul><li>Card payments (Stripe)</li><li>Order alerts by email or WhatsApp</li><li>No marketplace commission</li><li>Menu or catalogue you can edit</li></ul><div class="pr">$499 <small>+ $29/mo</small></div></div>
<div class="card"><h3>Intake forms &amp; payments</h3><p>Online intake and consent forms, deposits or full payment at booking.</p><ul><li>Fewer no-shows with deposits</li><li>Forms saved to a sheet or CRM</li><li>Works with your booking page</li><li>Reminders before each visit</li></ul><div class="pr">$149 <small>+ $19/mo</small></div></div>
</div></div></section>
<section id="demos" class="line"><div class="wrap">
<h2 class="sec">Live demo sites</h2><p class="sub">Click any demo: these are working sites with booking, the same kind of preview we make for your business.</p>
{work_grid()}
</div></section>
{STEPS}{preview_form("See your new homepage first.")}"""
page("/build/", "Websites, apps and online shops · Pipwise Labs",
     "Mobile-first websites with booking, web and mobile apps, online ordering and intake forms for small businesses. From $99 setup + $49/month.", build)

# ---------------- AI ----------------
ai = sub_header("AI &amp; automation", 'AI that answers, books <span style="color:var(--ac)">and follows up.</span>',
    "An AI phone agent and receptionist that pick up every call and message, plus automations that send the quotes, reminders and follow-ups for you.",
    '<div class="btns"><a class="btn" href="#preview">Get a free demo for my business</a></div>') + """
<section><div class="wrap"><div class="split">
<div><p class="kick">AI phone agent</p><h2 class="sec" style="font-size:clamp(32px,4vw,52px)">Never miss a call again.</h2><p class="lead">It answers in a natural voice, knows your services and prices, books into your calendar and texts back anyone who hangs up. You get a summary of every call by email.</p></div>
<div class="mock" aria-label="Sample AI phone agent conversation"><small>Incoming call · 18:42 · after hours</small>
<div class="m">Hi, do you have anything this week for a sports massage?</div>
<div class="m me">Yes, Thursday at 10:30 or 15:00. A 45-minute sports massage is £55. Which suits you?</div>
<div class="m">Thursday 10:30 please.</div>
<div class="m me">Booked for Thursday 10:30. I've texted you the confirmation and a link for the £10 deposit.</div>
<small>Sample conversation for illustration.</small></div>
</div></div></section>
<section class="line"><div class="wrap"><div class="cards">
<div class="card"><h3>AI phone agent</h3><p>Answers every call 24/7, books jobs and texts back missed calls.</p><ul><li>Natural voice, your business details</li><li>Books into your calendar</li><li>Missed-call text-back</li><li>Call summaries by email</li></ul><div class="pr">$299 <small>setup + $79/mo</small></div></div>
<div class="card"><h3>AI receptionist</h3><p>Website and WhatsApp/SMS chat trained on your services and prices.</p><ul><li>Answers questions 24/7</li><li>Books appointments</li><li>Sends leads to your inbox or CRM</li><li>Hands over to you when needed</li></ul><div class="pr">$299 <small>setup + $49/mo</small></div></div>
<div class="card"><h3>WhatsApp automation</h3><p>Auto-replies, catalogue and broadcast offers on WhatsApp Business.</p><ul><li>Instant replies to common questions</li><li>Price list and booking link</li><li>Broadcast lists for offers</li><li>Enquiries logged to a sheet</li></ul><div class="pr">$149 <small>setup + $29/mo</small></div></div>
<div class="card"><h3>Business automation</h3><p>The admin that eats your evenings, done automatically.</p><ul><li>Forms to CRM</li><li>Quotes and invoices</li><li>Appointment reminders</li><li>Follow-up and review-request emails</li></ul><div class="pr">$199 <small>setup + $29/mo</small></div></div>
</div></div></section>
""" + BUNDLES + STEPS + preview_form("Hear it answer your calls.", "Tell us your business and we'll set up a free sample of the AI phone agent or receptionist with your own services and prices.")
page("/ai/", "AI phone agent, AI receptionist and automation · Pipwise Labs",
     "AI phone agents that answer and book 24/7, AI receptionists for website and WhatsApp, and business automations for small businesses. From $149 setup.", ai)

# ---------------- GROWTH ----------------
growth = sub_header("Growth", 'Get found, get chosen, <span style="color:var(--ac)">get reviewed.</span>',
    "Google profile, review requests, local SEO, social content and email marketing that keep new customers finding you and old ones coming back.",
    '<div class="btns"><a class="btn" href="#preview">Start with the $79 review booster</a></div>') + """
<section><div class="wrap"><div class="cards">
<div class="card"><h3>Google profile &amp; review booster</h3><p>A fully set-up Google Business Profile plus automatic review requests after every visit.</p><ul><li>Categories, services, photos and posts</li><li>Review request by SMS or email</li><li>Direct link to your Google review box</li><li>Monthly review report</li></ul><div class="pr">$79 <small>setup + $29/mo</small></div></div>
<div class="card"><h3>Local SEO</h3><p>Rank for "[your service] near me" in your town.</p><ul><li>Listings and citations</li><li>On-page fixes on your site</li><li>Two local blog posts a month</li><li>Monthly ranking and enquiry report</li></ul><div class="pr">$149 <small>/mo</small></div></div>
<div class="card"><h3>Social media content</h3><p>Twelve posts and reels a month made from your own photos and services.</p><ul><li>Captions and hashtags written</li><li>Ready to post, or scheduled for you</li><li>Instagram, Facebook and Google posts</li><li>Matches your brand</li></ul><div class="pr">$99 <small>/mo</small></div></div>
<div class="card"><h3>Email marketing</h3><p>Turn past customers into repeat bookings.</p><ul><li>Newsletter set up</li><li>Welcome and win-back sequences</li><li>Review-request emails</li><li>One campaign written and sent each month</li></ul><div class="pr">$149 <small>setup + $29/mo</small></div></div>
</div></div></section>
<section class="line"><div class="wrap">
<h2 class="sec">Have a website already?</h2><p class="sub">We don't sell you a new one. The Has-website bundle adds local SEO, the review booster and booking or speed fixes to the site you have: $99 setup + $149/mo.</p>
<div class="btns"><a class="btn ghost" href="#preview">Get a free check of my site</a></div>
</div></section>
""" + BUNDLES + preview_form("More reviews, starting this month.")
page("/growth/", "Google reviews, local SEO, social and email marketing · Pipwise Labs",
     "Google Business Profile set-up and review booster, local SEO, social media content and email marketing for small businesses. From $79 setup.", growth)

# ---------------- AGENCIES ----------------
agencies = sub_header("Agencies &amp; communities", 'Your build team, <span style="color:var(--ac)">under your brand.</span>',
    "SEO, PPC and social agencies: resell websites, AI receptionists, review boosters and client dashboards at wholesale prices. We never contact your clients.",
    '<div class="btns"><a class="btn" href="mailto:amitbakale@gmail.com?subject=White-label%20partnership">Talk about a white-label trial</a><a class="btn ghost" href="/bi/#agency">See a client report sample</a></div>') + """
<section><div class="wrap">
<h2 class="sec">Wholesale price list</h2><p class="sub">Delivered in your brand in 5–7 days, with 3 months of free care. Your first project is 25% off so you can test our quality.</p>
<div class="scroll"><table class="tbl">
<thead><tr><th>Service</th><th>Typical agency resale</th><th>Wholesale</th></tr></thead><tbody>
<tr><td>Small-business website (5 pages, mobile, SEO-ready)</td><td>$700–1,500</td><td>$249</td></tr>
<tr><td>Online booking add-on</td><td>$200–400</td><td>$79</td></tr>
<tr><td>AI receptionist (website + WhatsApp)</td><td>$500 + $99/mo</td><td>$199 + $29/mo</td></tr>
<tr><td>AI phone agent</td><td>$500 + $149/mo</td><td>$199 + $39/mo</td></tr>
<tr><td>Review booster</td><td>$150 + $49/mo</td><td>$49 + $15/mo</td></tr>
<tr><td>Social content pack (12 posts a month)</td><td>$199/mo</td><td>$59/mo</td></tr>
<tr><td>Client reporting dashboard (BI)</td><td>$500 + $99/mo</td><td>$179 + $29/mo</td></tr>
<tr><td>Automation (forms, CRM, follow-ups, reviews)</td><td>$300+</td><td>from $129</td></tr>
<tr><td>Monthly care per site</td><td>$49–99/mo</td><td>$19/mo</td></tr>
</tbody></table></div>
</div></section>
<section class="line"><div class="wrap"><div class="split">
<div><p class="kick">Trading communities &amp; academies</p><h2 class="sec" style="font-size:clamp(32px,4vw,52px)">Telegram &amp; Discord on autopilot.</h2><p class="lead">Paid-member access, renewals, signal posting to every channel and AI support agents for signal services and trading academies.</p><div class="btns"><a class="btn" href="/trading.html">See community packages</a></div></div>
<div class="cards" style="grid-template-columns:1fr"><div class="card"><h3>From $249</h3><ul><li>Join bot with payments and auto-removal on expiry</li><li>Post once, publish to Telegram, Discord and X</li><li>AI support agent trained on your lessons</li></ul></div></div>
</div></div></section>
""" + preview_form("Try us on one project.", "Send one client brief. We'll quote it at wholesale with 25% off the first project.")
page("/agencies/", "White-label websites, AI and dashboards for agencies · Pipwise Labs",
     "Wholesale white-label websites, AI receptionists, AI phone agents, review boosters and client reporting dashboards for marketing agencies. First project 25% off.", agencies)
print("built")

# ---------------- BI ----------------
bi = sub_header("Data &amp; BI", 'Your whole business <span style="color:var(--ac)">on one screen.</span>',
    "We connect your store, booking system, ads and accounts into one live dashboard, and an analyst writes you a short report every month: what changed, why, and what to do next.",
    '<div class="btns"><a class="btn" href="#start">Get a free health-check dashboard</a><a class="btn ghost" href="#samples">Explore the samples ↓</a></div>') + """
<section id="samples"><div class="wrap">
<h2 class="sec">Sample dashboards</h2><p class="sub">Pick a business type. Every dashboard ends with an analyst note: the three things worth acting on.</p>
<div class="tabs" role="tablist" id="tabs">
<button role="tab" aria-selected="true" data-d="store">Online store</button>
<button role="tab" aria-selected="false" data-d="clinic">Clinic group</button>
<button role="tab" aria-selected="false" data-d="rest">Restaurant group</button>
<button role="tab" aria-selected="false" data-d="agency">Agency client report</button>
</div>
<div class="dash" id="dash" role="tabpanel"></div>
<p class="disc">Sample data for illustration only. Your dashboard uses your own live numbers.</p>
</div></section>
<section class="line"><div class="wrap">
<h2 class="sec">Packages</h2>
<div class="pk">
<div class="card"><h3>Free health check</h3><p>Send one export (sales, bookings or ads). Get back a one-page dashboard with three things worth fixing.</p><div class="pr">$0</div></div>
<div class="card"><h3>BI Starter</h3><p>One live dashboard, up to 3 data sources, weekly email summary.</p><div class="pr">$249 <small>+ $49/mo</small></div></div>
<div class="card"><h3>BI Growth</h3><p>Up to 6 sources, several locations, targets and alerts, monthly written analyst report.</p><div class="pr">$599 <small>+ $149/mo</small></div></div>
<div class="card"><h3>Analyst on call</h3><p>Data warehouse, forecasts, custom reports and a monthly review call.</p><div class="pr">$1,500 <small>+ $399/mo</small></div></div>
</div>
<p class="note">Agencies: white-label client dashboards at $179 + $29/mo per client (<a href="/agencies/" style="color:var(--ac2)">wholesale list</a>). 3 months of care included. You keep ownership of all data and dashboards.</p>
</div></section>
<section class="line"><div class="wrap"><div class="cards">
<div class="card"><h3>Lead lists &amp; data</h3><p>Verified business lead lists for agencies and B2B firms: name, niche, town, website, public email, phone and reviews, delivered in Excel or Google Sheets.</p><div class="pr">$99 <small>per 1,000 leads</small></div><p class="note">Optional monthly refresh $79.</p></div>
<div class="card"><h3>Tools we connect</h3><ul><li>Shopify, WooCommerce, Stripe, Square</li><li>Google Ads, Meta Ads, Google Analytics 4</li><li>Booking systems and Google Sheets</li><li>Xero and QuickBooks</li></ul><p class="note">Built on your own Looker Studio or Power BI, with view-only access. We never change anything in your accounts.</p></div>
</div></div></section>
<section class="line"><div class="wrap">
<h2 class="sec">How it works</h2>
<div class="steps">
<div><b>1 · Short intake</b>Your goals and which tools you use.</div>
<div><b>2 · View-only access</b>You share read-only access to your tools.</div>
<div><b>3 · Built in 5–7 days</b>Refreshes automatically, on your own account.</div>
<div><b>4 · Monthly report</b>A one-page note from an analyst on what moved and what to do.</div>
</div></div></section>
<section id="start" class="cta line"><div class="wrap">
<h2>Free health check.</h2>
<p class="lead" style="margin:0 auto">Email us one export of your sales, bookings or ad results. You'll have a one-page dashboard back within two working days.</p>
<div class="btns" style="justify-content:center"><a class="btn" href="mailto:amitbakale@gmail.com?subject=Free%20health-check%20dashboard">Email us your export</a></div>
</div></section>
<link rel="stylesheet" href="/assets/bi.css?v=2">
<script src="/assets/bi.js?v=2"></script>
"""
page("/bi/", "Business intelligence dashboards · Pipwise Labs",
     "Live business dashboards for online stores, clinic groups, restaurants and agencies, with a monthly analyst report. Free health check; from $249 setup + $49/month.", bi)
print("bi built")
