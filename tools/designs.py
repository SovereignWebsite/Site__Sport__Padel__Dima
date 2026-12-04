# Build the design previews for Dima's site: site/designs/<n>/index.html and the chooser site/designs/index.html.
# Same words in every design (the live home page's facts, nothing new); each design is its own CSS.
# Run from the repository root: python3 tools/designs.py   (then tools/design-shots.mjs for the thumbnails)
# By dima.b@SovereignWebsite.dinis, 4 Dec 2026, after Dinis asked for a "wow" site built around Dima's face.
import os, re

ROOT = "site"
BASE = "https://dima.padel.sport.sovereignweb.site"
home = open(f"{ROOT}/index.html").read()
FC_CSS = home[home.index("/* The Sovereign Website credit"):home.index(".hero{")]
FC_HTML = home[home.index('<details class="family-credit">'):home.index("</details>") + len("</details>")]
IG = "https://www.instagram.com/dimapadellondon/"

FONTS = """@font-face{font-family:"Barlow Condensed";src:url("/assets/fonts/barlow-condensed-700.woff2") format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:"Barlow Condensed";src:url("/assets/fonts/barlow-condensed-latin-800-normal.woff2") format("woff2");font-weight:800;font-display:swap}
@font-face{font-family:"Big Shoulders Display";src:url("/assets/fonts/big-shoulders-display.woff2") format("woff2");font-weight:600 900;font-display:swap}
@font-face{font-family:"Archivo";src:url("/assets/fonts/archivo.woff2") format("woff2");font-weight:400 900;font-stretch:62% 125%;font-display:swap}
"""

# What every design shares: layout, the full-bleed photo slot, the big court lab, 44 px targets.
SHARED = """*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);font:18px/1.6 system-ui,-apple-system,Segoe UI,sans-serif}
.skip{position:absolute;left:-999px;z-index:60}.skip:focus{left:1rem;top:1rem;background:#fff;color:#000;padding:.3rem .6rem}
a{color:var(--link)}
.wrap{max-width:72rem;margin:0 auto;padding:0 1.25rem}
.top{--family-fg:var(--note-fg);--family-fg-strong:var(--note-fg);--family-bg:var(--note-bg)}
.dnote{background:var(--note-bg);color:var(--note-fg);font-size:.9rem;text-align:center;padding:.6rem 3.5rem .6rem 1rem}
.dnote a{color:inherit;font-weight:700}
.topbar{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem 1.4rem;padding-top:1.4rem;padding-bottom:1rem}
.topbar .name{font-weight:800;text-decoration:none;color:var(--bar-fg)}
.topbar nav{display:flex;flex-wrap:wrap;gap:.2rem 1.1rem;margin-left:auto}
.topbar nav a{color:var(--bar-fg);font-weight:600;display:inline-flex;align-items:center;min-height:44px}
.hero{position:relative;overflow:hidden}
.hero-grid{display:grid;grid-template-columns:1fr;gap:1.5rem;align-items:end;padding-bottom:3rem}
@media (min-width:60rem){.hero-grid{grid-template-columns:1.05fr .95fr;min-height:34rem}}
.hero h1{margin:.6rem 0 .6rem;line-height:.85}
.lead{max-width:32rem;margin:0 0 1.6rem}
.cta{display:inline-flex;flex-wrap:wrap;max-width:100%;align-items:center;gap:.6rem;min-height:48px;text-decoration:none;font-weight:800;padding:.8rem 1.4rem}
.photo{position:relative;margin:0;aspect-ratio:4/5;max-height:36rem;width:100%;overflow:hidden;display:grid;place-items:end start}
.photo svg{position:absolute;inset:0;width:100%;height:100%}
.photo .hero-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 25%}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(14rem,1fr));gap:1rem;margin:0;padding:0;list-style:none}
.stats b{display:block;line-height:1}
.lab{padding:3.5rem 0}
.lab h2,.coach h2,.band h2,.gallery h2{margin:0 0 .6rem;line-height:1.05}
.lab-frame{margin-top:1.5rem;padding:clamp(6px,2vw,20px)}
.lab-more{display:flex;flex-wrap:wrap;gap:.5rem 1.4rem;margin-top:1rem}
.lab-more a{display:inline-flex;align-items:center;min-height:44px;font-weight:700}
.coach{padding:1rem 0 3rem;max-width:44rem}
.gallery{padding:3rem 0}
.gallery h2{margin:0 0 1.2rem}
.gal-grid{display:grid;gap:1rem}
@media (min-width:56rem){.gal-grid{grid-template-columns:minmax(0,.8fr) minmax(0,2fr);align-items:start}}
.gal-video{margin:0}.gal-video video{width:100%;height:auto;display:block;border-radius:14px;background:#000}
.gal-video figcaption{font-size:.9rem;margin-top:.5rem;opacity:.85}
.gal-photos{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem}
@media (min-width:40rem){.gal-photos{grid-template-columns:repeat(3,minmax(0,1fr))}}
.gal-photos img{width:100%;height:100%;aspect-ratio:1;object-fit:cover;display:block;border-radius:14px}

.band{display:flex;flex-wrap:wrap;gap:1.2rem;align-items:center;justify-content:space-between;padding:2.2rem 1.6rem;margin-bottom:3rem}
footer{padding:1.5rem 0 3rem;font-size:.9rem}
footer nav{display:flex;flex-wrap:wrap;gap:.25rem 1.25rem;margin-bottom:.8rem}
footer nav a{display:inline-flex;align-items:center;min-height:44px;font-weight:600}
footer a{overflow-wrap:anywhere}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
"""

DESIGNS = [
    dict(n=1, name="Matchday", tag="A broadcast scoreboard: court blue and ball yellow, the stats as a score bug.", css="""
:root{--bg:#f2f5f9;--fg:#0b1626;--muted:#45556b;--link:#0a4fa3;--bar-fg:#fff;--note-bg:#ffe94d;--note-fg:#0b1626;--blue:#0a3d91;--ball:#ffe94d}
@media (prefers-color-scheme:dark){:root{--bg:#07101d;--fg:#eef3fa;--muted:#a9b8cc;--link:#8dc0ff}}
body{font-family:"Barlow Condensed",system-ui,sans-serif;font-size:20px}
.hero{background:linear-gradient(180deg,var(--blue),#062b68);color:#fff}
.hero h1{font-weight:800;text-transform:uppercase;font-size:clamp(6rem,24vw,14rem);letter-spacing:-.02em}
.kicker{display:inline-flex;gap:.6rem;align-items:center;font-weight:700;text-transform:uppercase;letter-spacing:.12em;background:#e11d2e;color:#fff;padding:.3rem .7rem}
.kicker::before{content:"";width:.6rem;height:.6rem;border-radius:50%;background:#fff;animation:rec 1.4s steps(2) infinite}
@keyframes rec{50%{opacity:.2}}
.lead{font-size:1.5rem;color:#dbe6f7}
.cta{background:var(--ball);color:#0b1626;text-transform:uppercase;letter-spacing:.06em}
.cta:hover,.cta:focus-visible{background:#fff}
.photo{background:#0d4fb0;border:6px solid var(--ball)}
.stats{margin-top:-2.2rem;position:relative}
.stats li{display:grid;grid-template-columns:auto 1fr;align-items:center;gap:1rem;background:#0b1626;color:#fff;padding:1rem 1.2rem;border-left:8px solid var(--ball)}
.stats b{font-size:2.8rem;font-weight:800;color:var(--ball)}
.stats span{text-transform:uppercase;letter-spacing:.06em;font-weight:700;line-height:1.2}
.lab h2,.coach h2,.band h2,.gallery h2{font-weight:800;text-transform:uppercase;font-size:clamp(2.4rem,6vw,3.6rem)}
.lab p,.coach p{color:var(--muted);font-family:system-ui,sans-serif;font-size:18px}
.lab-frame{background:#0b1626;border-top:6px solid #e11d2e;color:#e8eef7;--muted:#c3cfdf;--fg:#e8eef7}.lab-frame a{color:#ffe94d}
.band{background:var(--ball);color:#0b1626}.band p{margin:.2rem 0 0;font-family:system-ui,sans-serif;font-size:18px}
.band .cta{background:#0b1626;color:var(--ball)}
footer{color:var(--muted);font-family:system-ui,sans-serif;font-size:16px;border-top:2px solid currentColor}
""", court="#0d4fb0", line="#ffffff", play_theme="broadcast", hero=("dima-tournament-1","Dima looking up for an overhead at the Stratford LTA Grade 1 tournament")),
    dict(n=2, name="Night Session", tag="The floodlit evening court: ball yellow on near black. Dark on purpose.", css="""
:root{--bg:#07090c;--fg:#f3f5ef;--muted:#aab2a8;--link:#d9f74a;--bar-fg:#f3f5ef;--note-bg:#d9f74a;--note-fg:#07090c;--ball:#d9f74a}
body{font-size:19px}
.hero{background:radial-gradient(60% 70% at 70% -10%,rgba(255,255,240,.28),rgba(255,255,240,0) 70%),#07090c}
.hero h1{font-family:"Big Shoulders Display",system-ui,sans-serif;font-weight:900;text-transform:uppercase;font-size:clamp(6.5rem,28vw,16rem);color:var(--ball)}
.kicker{font-family:"Big Shoulders Display",system-ui,sans-serif;font-weight:800;text-transform:uppercase;letter-spacing:.2em;font-size:1.2rem;color:#f3f5ef}
.lead{font-size:1.35rem;color:#d7ddd3}
.cta{background:var(--ball);color:#07090c;border-radius:999px}
.cta:hover,.cta:focus-visible{background:#fff}
.photo{background:radial-gradient(80% 60% at 50% 0%,#2c3a2a,#0d120e 70%);border-radius:28px;box-shadow:0 0 0 1px #2a3028}
.stats li{border:1px solid #2a3028;border-radius:20px;padding:1.3rem 1.4rem;background:#0e1216}
.stats b{font-family:"Big Shoulders Display",system-ui,sans-serif;font-size:3.4rem;font-weight:900;color:var(--ball)}
.stats span{color:var(--muted)}
.lab h2,.coach h2,.band h2,.gallery h2{font-family:"Big Shoulders Display",system-ui,sans-serif;font-weight:900;text-transform:uppercase;font-size:clamp(2.6rem,7vw,4.2rem)}
.lab p,.coach p,.band p{color:var(--muted)}
.lab-frame{background:radial-gradient(70% 60% at 50% 0%,#1d261c,#0b0f0c 80%);border-radius:24px;border:1px solid #2a3028}
.band{border:2px solid var(--ball);border-radius:24px}.band p{margin:.2rem 0 0}
footer{color:var(--muted);border-top:1px solid #2a3028}
""", court="#1f3b2a", line="#e9f3d0", play_theme="chalk", hero=("dima-night-2","Dima reaching for a volley, racket raised, in motion blur")),
    dict(n=3, name="Club Poster", tag="A bold club poster: very narrow headlines, very wide labels, red and court blue on cream.", css="""
:root{--bg:#f4ecdc;--fg:#1a1410;--muted:#5a4d40;--link:#b3261e;--bar-fg:#1a1410;--note-bg:#1a1410;--note-fg:#f4ecdc;--red:#c8302a;--blue:#1d4e89}
@media (prefers-color-scheme:dark){:root{--bg:#17120d;--fg:#f4ecdc;--muted:#c9bba7;--link:#ff8a7a;--bar-fg:#f4ecdc}}
body{font-family:"Archivo",system-ui,sans-serif}
.hero{border-bottom:14px solid var(--red)}
.hero h1{font-weight:900;font-stretch:62%;text-transform:uppercase;font-size:clamp(7rem,34vw,19rem);letter-spacing:-.01em;color:var(--red)}
.kicker{font-weight:700;font-stretch:125%;text-transform:uppercase;letter-spacing:.35em;font-size:.85rem;border-top:3px solid currentColor;border-bottom:3px solid currentColor;padding:.4rem 0;display:inline-block}
.lead{font-size:1.4rem;font-stretch:90%}
.cta{background:var(--blue);color:#fff;font-stretch:125%;text-transform:uppercase;letter-spacing:.12em;font-size:.9rem}
.cta:hover,.cta:focus-visible{background:var(--red)}
.photo{background:var(--blue);outline:3px solid var(--fg);outline-offset:8px}
.stats{border-top:3px solid var(--fg);border-bottom:3px solid var(--fg);gap:0}
.stats li{padding:1.2rem 1rem}
.stats li+li{border-left:3px solid var(--fg)}
@media (max-width:47rem){.stats li+li{border-left:0;border-top:3px solid var(--fg)}}
.stats b{font-weight:900;font-stretch:62%;font-size:4rem;text-transform:uppercase;color:var(--blue)}
@media (prefers-color-scheme:dark){.stats b{color:#8fb7ee}}
.stats span{font-stretch:125%;text-transform:uppercase;letter-spacing:.14em;font-size:.8rem;font-weight:700}
.lab h2,.coach h2,.band h2,.gallery h2{font-weight:900;font-stretch:62%;text-transform:uppercase;font-size:clamp(3rem,9vw,5rem)}
.lab p,.coach p{color:var(--muted)}
.lab-frame{background:var(--blue);outline:3px solid var(--fg);outline-offset:6px;color:#fff;--muted:#e6eefa;--fg:#fff}.lab-frame a{color:#ffe1a8}
.band{background:var(--red);color:#fff}.band p{margin:.2rem 0 0;color:#fff}
.band .cta{background:#f4ecdc;color:#1a1410}
footer{color:var(--muted);border-top:3px solid var(--fg)}
""", court="#1d4e89", line="#f4ecdc", play_theme="print", hero=("dima-tournament-3","Dima preparing an overhead at the Stratford LTA Grade 1 tournament")),
]


def head(title, desc, path, extra=""):
    t = title.replace('"', "&quot;")
    d = desc.replace('"', "&quot;")
    url = BASE + path
    img = BASE + "/assets/share/card-1200x630.jpg"
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="robots" content="noindex">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Dima, padel coach">
<meta property="og:locale" content="en_GB">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{img}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Dima, padel coach">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{img}">
<link rel="canonical" href="{url}">
{extra}"""


def court_art(court, line):
    # A drawn court seen from the stands, standing in until Dima's photo arrives. No faces, no people.
    return f"""<svg viewBox="0 0 400 500" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
<rect width="400" height="500" fill="{court}"/>
<g fill="none" stroke="{line}" stroke-width="4" opacity=".85"><path d="M80 470 L140 60 L260 60 L320 470 Z"/><path d="M110 265 L290 265" stroke-width="7"/><path d="M200 60 L200 470"/><path d="M124 170 L276 170"/><path d="M100 370 L300 370"/></g>
<g opacity=".35" fill="{line}"><rect x="60" y="40" width="10" height="440"/><rect x="330" y="40" width="10" height="440"/></g>
<circle cx="250" cy="150" r="16" fill="#e8f84a"/><path d="M237 140 q13 10 26 0 M237 160 q13 -10 26 0" stroke="#fff" stroke-width="2.5" fill="none"/>
</svg>"""


def page(d):
    path = f"/designs/{d['n']}/"
    title = f"Design {d['n']}, {d['name']}: Dima, padel coach"
    desc = f"A design preview for Dima's padel coaching site. {d['tag']}"
    css = "<style>\n" + FONTS + SHARED + FC_CSS + d["css"] + "</style>\n</head>\n"
    return head(title, desc, path) + css + f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
{FC_HTML}
<p class="dnote">Design preview {d['n']} of 3: <strong>{d['name']}</strong>. The live site is at <a href="/">the home page</a>; <a href="/designs/">compare the designs</a>.</p>
<div class="hero">
<div class="wrap topbar">
<a class="name" href="/">Dima, padel coach</a>
<nav aria-label="This site"><a href="/plays/">Plays</a><a href="/designs/">Designs</a><a href="/start/">Start here</a></nav>
</div>
<div class="wrap hero-grid">
<div>
<span class="kicker">Padel coach, London</span>
<h1>Dima</h1>
<p class="lead">Accredited padel and tennis coach in London, on court since 2013.</p>
<a class="cta" href="{IG}">Message Dima on Instagram <span aria-hidden="true">&rarr;</span></a>
</div>
<figure class="photo"><img class="hero-img" src="/assets/img/{d['hero'][0]}.webp" width="1000" height="900" alt="{d['hero'][1]}"></figure>
</div>
</div>
</header>
<main id="main">
<div class="wrap">
<ul class="stats" aria-label="At a glance">
<li><b>2013</b><span>Coaching since</span></li>
<li><b>2025</b><span>UK iPadel Mixed National Champion</span></li>
<li><b>2 sports</b><span>Accredited padel and tennis coach</span></li>
</ul>
<section class="lab" aria-labelledby="lab-h">
<h2 id="lab-h">Watch the game</h2>
<p>Padel is a game of positions. Press play to see the basic shape: serve, then both players move in to take the net.</p>
<div class="lab-frame"><div data-padel-play="serve-and-move-in" data-theme="{d['play_theme']}" data-view="top" data-size="large"></div>
<noscript><p>The animation needs JavaScript. See it at the <a href="https://padel.sport.sovereignweb.site/studio/">Padel Studio</a>.</p></noscript></div>
<p class="lab-more"><a href="/plays/">The lob to take the net</a><a href="/plays/">Defending off the back glass</a></p>
</section>
<section class="gallery" aria-labelledby="gal-h">
<h2 id="gal-h">On court</h2>
<div class="gal-grid">
<figure class="gal-video"><video src="/assets/video/dima-viboras.mp4" poster="/assets/video/dima-viboras-poster.webp" width="540" height="766" controls muted loop playsinline preload="none"></video><figcaption>Viboras, on the right and the left, at Rocks Lane Chiswick.</figcaption></figure>
<ul class="gal-photos">
<li><img src="/assets/img/dima-medal-1.webp" width="500" height="1270" alt="Dima smiling with a medal at Rocks Lane Chiswick" loading="lazy"></li>
<li><img src="/assets/img/dima-lta-2.webp" width="814" height="1140" alt="Dima turning for a backhand at an LTA tournament at Rocks Lane" loading="lazy"></li>
<li><img src="/assets/img/dima-tournament-1.webp" width="1000" height="855" alt="Dima looking up for an overhead at the Stratford LTA Grade 1 tournament" loading="lazy"></li>
<li><img src="/assets/img/dima-night-2.webp" width="1000" height="856" alt="Dima reaching for a volley, racket raised, in motion blur" loading="lazy"></li>
<li><img src="/assets/img/dima-lta-3.webp" width="1000" height="1115" alt="Dima lunging low for a ball at an LTA tournament at Rocks Lane" loading="lazy"></li>
<li><img src="/assets/img/dima-tournament-3.webp" width="900" height="880" alt="Dima preparing an overhead at the Stratford LTA Grade 1 tournament" loading="lazy"></li>
<li><img src="/assets/img/dima-medal-2.webp" width="585" height="1310" alt="Dima smiling with an award in its case at Rocks Lane" loading="lazy"></li>
<li><img src="/assets/img/dima-lta-1.webp" width="1000" height="1062" alt="Dima playing an overhead at an LTA tournament at Rocks Lane" loading="lazy"></li>
<li><img src="/assets/img/dima-tournament-2.webp" width="900" height="944" alt="Dima ready to serve, ball in hand" loading="lazy"></li>
<li><img src="/assets/img/dima-night-3.webp" width="1000" height="1079" alt="Dima stretching low for a ball, racket near the floor" loading="lazy"></li>
<li><img src="/assets/img/dima-night-1.webp" width="1000" height="767" alt="Dima walking on a dark court, racket in hand" loading="lazy"></li>
</ul>
</div>
</section>
<section class="coach" aria-labelledby="coach-h">
<h2 id="coach-h">Learn padel with a national champion</h2>
<p>Dima coaches padel and tennis at Rocks Lane in London. To ask about sessions, times and prices, message him directly: this site does not list prices until Dima sets them.</p>
</section>
<section class="band" aria-labelledby="band-h">
<div><h2 id="band-h">Ready to play?</h2><p>Send Dima a message on Instagram to book a session.</p></div>
<a class="cta" href="{IG}">@dimapadellondon <span aria-hidden="true">&rarr;</span></a>
</section>
</div>
</main>
<footer class="wrap">
<nav aria-label="About this site"><a href="/">Live home page</a><a href="/designs/">All designs</a><a href="/plays/">Plays</a><a href="/admin/">How this site was made</a></nav>
Photos and video of Dima: from his Instagram, <a href="{IG}">@dimapadellondon</a>. The animated play comes from the <a href="https://padel.sport.sovereignweb.site/studio/">Padel Studio</a> library and shows general coaching ideas. Fonts: Barlow Condensed, Big Shoulders Display and Archivo, SIL Open Font License, served from this site.
</footer>
<script src="https://padel.sport.sovereignweb.site/studio/embed.js" defer></script>
</body>
</html>
"""


def chooser():
    items = "\n".join(f"""<li><a href="/designs/{d['n']}/"><img src="/designs/{d['n']}/thumb.webp" width="600" height="700" alt="Screenshot of design {d['n']}, {d['name']}, on a phone" loading="lazy"><span class="dn">{d['n']}. {d['name']}</span><span class="dt">{d['tag']}</span></a></li>""" for d in DESIGNS)
    css = """<style>
:root{--bg:#f6f7f2;--fg:#101820;--muted:#4a5560;--line:#dfe3da;--card:#fff;--link:#1f5c3d}
@media (prefers-color-scheme:dark){:root{--bg:#0b1118;--fg:#eef1ea;--muted:#a7b0b8;--line:#25303a;--card:#121b24;--link:#9fdcb8}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:18px/1.6 system-ui,-apple-system,Segoe UI,sans-serif}
.skip{position:absolute;left:-999px}.skip:focus{left:1rem;top:1rem}
a{color:var(--link)}main,footer{max-width:72rem;margin:0 auto;padding:3rem 1.25rem}
h1{font-size:clamp(2rem,6vw,3.2rem);line-height:1.1;margin:0 0 1rem}p{color:var(--muted);max-width:44rem}
.grid{list-style:none;margin:2rem 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,19rem),1fr));gap:1.2rem}
.grid a{display:grid;gap:.5rem;color:var(--fg);text-decoration:none;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:.8rem}
.grid a:hover,.grid a:focus-visible{outline:3px solid var(--link);outline-offset:2px}
.grid img{width:100%;height:auto;border-radius:8px;background:var(--line)}
.dn{font-weight:800;font-size:1.2rem}.dt{color:var(--muted);font-size:.95rem}
footer{padding-top:0;font-size:.9rem;color:var(--muted)}footer a{display:inline-flex;min-height:44px;align-items:center}
""" + FC_CSS + "</style>\n</head>\n"
    return head("Choose a design: Dima, padel coach", "Three bold design directions for Dima's padel coaching site, to choose from.", "/designs/") + css + f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header>{FC_HTML}</header>
<main id="main">
<h1>Choose a design</h1>
<p>Three bold directions for Dima's site, each built around a large photo of Dima at the top. The words are the same in all three; only the look changes. The <a href="/">live home page</a> is a fourth option. Dima chooses the one the site will use.</p>
<ul class="grid">
{items}
</ul>
</main>
<footer><a href="/">Back to the live home page</a></footer>
</body>
</html>
"""


for d in DESIGNS:
    os.makedirs(f"{ROOT}/designs/{d['n']}", exist_ok=True)
    open(f"{ROOT}/designs/{d['n']}/index.html", "w").write(page(d))
open(f"{ROOT}/designs/index.html", "w").write(chooser())
print("built", len(DESIGNS), "designs and the chooser")
