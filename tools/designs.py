# Build the five design previews for Dima's site: site/designs/<n>/index.html and the chooser site/designs/index.html.
# Dinis, 4 Dec 2026: five designs, "completely different one from the other", built around Dima's photos, with
# "some kind of animation flying around" in one of them. Each design here has its own layout, type and colour,
# not only its own colours: a TV broadcast, a floodlit night, a club poster, a magazine cover story, and a WebGL court.
# Every design carries the same facts (from the live page, nothing new), the same photos and video, and the same play.
# Run from the repository root: python3 tools/designs.py   (then tools/design-shots.py for the chooser thumbnails)
# By dima.b@SovereignWebsite.dinis.
import os, html, re

ROOT = "site"
BASE = "https://dima.padel.sport.sovereignweb.site"
FC_CSS = open("tools/src/family-credit.css").read()    # the seeded family credit, saved once from the seeded start page
FC_HTML = open("tools/src/family-credit.html").read()
CSSD = {}  # each design's own CSS, by design number, for its subpages
THEME = {1: "chalk", 2: "broadcast", 3: "print", 4: "print", 5: "arcade"}  # the Studio embed theme in each design
HOME_DESC = "Dima is an accredited padel and tennis coach in London, coaching since 2013. UK iPadel Mixed National Champion 2025."
IG = "https://www.instagram.com/dimapadellondon/"
STUDIO = "https://padel.sport.sovereignweb.site/studio/"

# Photos: (file, width, height, alt, short caption). All of Dima only, from his public Instagram (see the commits).
P = {
    "t1": ("dima-tournament-1", 1000, 855, "Dima looking up for an overhead at the Stratford LTA Grade 1 tournament", "Stratford LTA Grade 1"),
    "t2": ("dima-tournament-2", 900, 944, "Dima ready to serve, ball in hand", "Ready to serve"),
    "t3": ("dima-tournament-3", 900, 880, "Dima preparing an overhead at the Stratford LTA Grade 1 tournament", "The overhead"),
    "n1": ("dima-night-1", 1000, 767, "Dima walking on a dark court, racket in hand", "Between points"),
    "n2": ("dima-night-2", 1000, 856, "Dima reaching for a volley, racket raised, in motion blur", "The volley"),
    "n3": ("dima-night-3", 1000, 1079, "Dima stretching low for a ball, racket near the floor", "Low and fast"),
    "l1": ("dima-lta-1", 1000, 1062, "Dima playing an overhead at an LTA tournament at Rocks Lane", "LTA tournament, Rocks Lane"),
    "l2": ("dima-lta-2", 814, 1140, "Dima turning for a backhand at an LTA tournament at Rocks Lane", "Turning for the backhand"),
    "l3": ("dima-lta-3", 1000, 1115, "Dima lunging low for a ball at an LTA tournament at Rocks Lane", "Full stretch"),
    "m1": ("dima-medal-1", 500, 1270, "Dima smiling with a medal at Rocks Lane Chiswick", "With a medal, Rocks Lane Chiswick"),
    "m2": ("dima-medal-2", 585, 1310, "Dima smiling with an award in its case at Rocks Lane", "With an award, Rocks Lane"),
}
ORDER = ["m1", "l2", "t1", "n2", "l3", "t3", "m2", "l1", "t2", "n3", "n1"]


def img(k, cls="", lazy=True):
    f, w, h, alt, _ = P[k]
    c = f' class="{cls}"' if cls else ""
    lz = ' loading="lazy"' if lazy else ""
    return f'<img{c} src="/assets/img/{f}.webp" width="{w}" height="{h}" alt="{html.escape(alt)}"{lz}>'


VIDEO = '<video src="/assets/video/dima-viboras.mp4" poster="/assets/video/dima-viboras-poster.webp" width="540" height="766" controls muted loop playsinline preload="none" aria-label="Dima hitting viboras at Rocks Lane Chiswick"></video>'
VIDEO_CAP = "Viboras, on the right and the left, at Rocks Lane Chiswick."
LEAD = "Accredited padel and tennis coach in London, on court since 2013."
COACH = "Dima coaches padel and tennis at Rocks Lane in London. To ask about sessions, times and prices, message him directly: this site does not list prices until Dima sets them."
PLAYTXT = "Padel is a game of positions. Press play to see the basic shape: serve, then both players move in to take the net."


def play(theme):
    return (f'<div data-padel-play="serve-and-move-in" data-theme="{theme}" data-view="top" data-size="large"></div>'
            f'<noscript><p>The animation needs JavaScript. See it at the <a href="{STUDIO}">Padel Studio</a>.</p></noscript>')


def vibora(theme, cls=""):
    # The Studio's 3D play (WebGL, falls back to 2D). The vibora is the shot in Dima's own video.
    t = f' data-theme="{theme}"' if theme else ""
    return (f'<section class="blk sig {cls}" aria-labelledby="sig"><h2 id="sig">Signature shot: the vibora</h2>'
            f'<p>The vibora is the shot in Dima\'s video: an overhead with sidespin that pulls the ball into the side glass. Drag the court to turn it. The animation is the Studio\'s general coaching knowledge, not Dima\'s own teaching.</p>'
            f'<div class="lab-frame sig-frame"><div data-padel-play="vibora" data-render="3d" data-autoplay="on" data-camera="side"{t}></div>'
            f'<noscript><p>The animation needs JavaScript. See the vibora at the <a href="https://padel.sport.sovereignweb.site/tactics/#vibora">Padel Studio</a>.</p></noscript></div></section>')


HEAT = ('<section class="blk" aria-labelledby="hm"><h2 id="hm"><small>Positions</small>Where the players stand</h2>'
        '<p>The same vibora from above: each pair\'s heat shows where they stood during the play, stronger where they stayed longer. The ball\'s path is dashed over it.</p>'
        '<div class="lab-frame"><div data-padel-play="vibora" data-render="heat" data-theme="night"></div></div></section>')


TIMELINE = ('<section class="blk tl" aria-labelledby="tl"><h2 id="tl">The road so far</h2><ol class="tline">'
            '<li><b>2013</b><span>Starts coaching</span></li>'
            '<li><b>2025</b><span>UK iPadel Mixed National Champion</span></li>'
            '<li><b>Today</b><span>Coaching padel and tennis at Rocks Lane, London</span></li></ol></section>')
TLCSS = """.tline{list-style:none;margin:1rem 0 0;padding:0;display:grid;gap:0;grid-template-columns:1fr;position:relative}
@media (min-width:47rem){.tline{grid-template-columns:repeat(3,1fr)}}
.tline li{position:relative;padding:1.2rem 1rem 1rem 2.2rem;border-left:3px solid currentColor}
@media (min-width:47rem){.tline li{border-left:0;border-top:3px solid currentColor;padding:1.4rem 1rem 0 0}}
.tline li::before{content:"";position:absolute;left:-.6rem;top:1.4rem;width:.9rem;height:.9rem;border-radius:50%;background:var(--tl,currentColor)}
@media (min-width:47rem){.tline li::before{left:0;top:-.6rem}}
.tline b{display:block;font-size:2.2rem;line-height:1}.tline span{display:block;margin-top:.3rem}
"""


FONTS = """@font-face{font-family:"Barlow Condensed";src:url("/assets/fonts/barlow-condensed-700.woff2") format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:"Barlow Condensed";src:url("/assets/fonts/barlow-condensed-latin-800-normal.woff2") format("woff2");font-weight:800;font-display:swap}
@font-face{font-family:"Big Shoulders Display";src:url("/assets/fonts/big-shoulders-display.woff2") format("woff2");font-weight:600 900;font-display:swap}
@font-face{font-family:"Archivo";src:url("/assets/fonts/archivo.woff2") format("woff2");font-weight:400 900;font-stretch:62% 125%;font-display:swap}
@font-face{font-family:"Instrument Serif";src:url("/assets/fonts/instrument-serif.woff2") format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Instrument Serif";src:url("/assets/fonts/instrument-serif-italic.woff2") format("woff2");font-weight:400;font-style:italic;font-display:swap}
@font-face{font-family:"Space Grotesk";src:url("/assets/fonts/space-grotesk.woff2") format("woff2");font-weight:300 700;font-display:swap}
@font-face{font-family:"IBM Plex Mono";src:url("/assets/fonts/ibm-plex-mono.woff2") format("woff2");font-weight:400 600;font-display:swap}
"""

BASECSS = """*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);font:18px/1.6 system-ui,-apple-system,Segoe UI,sans-serif}
img,video{max-width:100%;height:auto;display:block}
.skip{position:absolute;left:-999px;z-index:60}.skip:focus{left:1rem;top:1rem;background:#fff;color:#000;padding:.3rem .6rem}
a{color:var(--link)}
.wrap{max-width:74rem;margin:0 auto;padding:0 1.25rem}
.top{--family-fg:var(--note-fg);--family-fg-strong:var(--note-fg);--family-bg:var(--note-bg)}
.dbar{position:sticky;top:0;z-index:70;background:var(--note-bg);color:var(--note-fg);--family-fg:var(--note-fg);--family-fg-strong:var(--note-fg);--family-bg:var(--note-bg);--family-top:50%}
.dbar .family-credit{transform:translateY(-50%)}
.dnote{margin:0;font:15px/1.4 system-ui,sans-serif;display:flex;align-items:center;min-height:48px;padding:0 9.5rem 0 max(.5rem,env(safe-area-inset-left))}
.dnote a{color:inherit;font-weight:700}
.navlinks{display:flex;flex-wrap:wrap;gap:0 1.1rem}.navlinks a{display:inline-flex;align-items:center;min-height:44px;font-weight:600}
.cta{display:inline-flex;flex-wrap:wrap;max-width:100%;align-items:center;gap:.6rem;min-height:48px;text-decoration:none;font-weight:800;padding:.8rem 1.4rem}
.lab-frame{padding:clamp(6px,2vw,20px)}
.morelinks{display:flex;flex-wrap:wrap;gap:0 1.4rem}.morelinks a{display:inline-flex;align-items:center;min-height:44px;font-weight:700}
footer.site{padding:1.5rem 1.25rem 3rem;font-size:15px;font-family:system-ui,sans-serif}
footer.site nav{display:flex;flex-wrap:wrap;gap:0 1.25rem;margin-bottom:.6rem}
footer.site nav a{display:inline-flex;align-items:center;min-height:44px;font-weight:600}
footer.site a{overflow-wrap:anywhere}
.sig-frame{margin-top:1rem}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
.subbar{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:0 1rem;padding-top:2.4rem;padding-bottom:.6rem;border-bottom:2px solid var(--fg)}
.subbar .name{font-weight:800;color:var(--fg);text-decoration:none}.subbar .navlinks a{color:var(--fg)}
.subtop{--family-fg:var(--fg);--family-fg-strong:var(--fg);--family-bg:var(--bg)}
main.sub{padding-top:2rem;padding-bottom:3rem;max-width:52rem}
main.sub h1{font-size:clamp(2.2rem,7vw,3.6rem);line-height:1.05;margin:.4rem 0 1rem}
main.sub h2{font-size:clamp(1.6rem,4.5vw,2.4rem)}
main.sub p,main.sub li{color:var(--muted)}main.sub a{overflow-wrap:anywhere}
main.sub .play{margin:1rem 0 2.5rem}
.mark{font:700 .8rem/1 system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--link)}
main.sub pre{white-space:pre-wrap;background:rgba(127,127,127,.12);padding:.8rem 1rem;border-radius:6px}
"""


def min_font(css):
    """design.b round 4: no text under 16 px. Raises every font size below 1rem (or 16px, or .8em and the like
    inside clamp-free rules) in our own CSS to 1rem. The seeded family credit (FC_CSS) is left as it is."""
    def small(n, u):
        n = float(n)
        return (u == "rem" and n < 1) or (u == "px" and n < 16)
    css = re.sub(r"font-size:(\d*\.?\d+)(rem|px)", lambda m: "font-size:1rem" if small(*m.groups()) else m.group(0), css)
    return re.sub(r"(font:(?:(?:\d{3}|italic|normal|bold)\s+)*)(\d*\.?\d+)(rem|px)", lambda m: m.group(1) + ("1rem" if small(m.group(2), m.group(3)) else m.group(2) + m.group(3)), css)


def head(path, t, d, index=False):
    url, im = BASE + path, BASE + "/assets/share/card-1200x630.jpg"
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
{"" if index else '<meta name="robots" content="noindex">\n'}<meta property="og:type" content="website">
<meta property="og:site_name" content="Dima, padel coach">
<meta property="og:locale" content="en_GB">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{im}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Dima, padel coach">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{im}">
<link rel="canonical" href="{url}">
"""


def top(n, name):
    # design.b round 4: the design note and the picker are one sticky bar (it was a 44 px picker bar and a 61 px note).
    # tools/fab.py puts the picker in the slot; its button reads "Design n of 5: name" and its panel holds "Compare".
    return f"""<div class="dbar">
{FC_HTML}
<div class="dnote" data-n="{n}" data-name="{name}"><!-- fab:slot --></div>
</div>
<header class="top">"""


def footer():
    return f"""<footer class="site wrap">
<nav aria-label="About this site"><a href="/">Live home page</a><a href="/designs/">All designs</a><a href="/plays/">Plays</a><a href="/start/">Start here</a></nav>
Photos and video of Dima: from his Instagram, <a href="{IG}">@dimapadellondon</a>. The animated play comes from the <a href="{STUDIO}">Padel Studio</a> library and shows general coaching ideas.
</footer>
<script src="https://padel.sport.sovereignweb.site/studio/embed.js" defer></script>"""


def page(n, name, tag, css, body, extra_js=""):
    return (head(f"/designs/{n}/", f"Design {n}, {name}: Dima, padel coach", f"A design preview for Dima's padel coaching site. {tag}")
            + "<style>\n" + FONTS + min_font(BASECSS + TLCSS) + FC_CSS + min_font(css) + "</style>\n</head>\n<body>\n"
            + '<a class="skip" href="#main">Skip to content</a>\n' + body + "\n" + footer() + extra_js + "\n</body>\n</html>\n")


def who(cls=""):
    return (f'<section class="blk who {cls}" aria-labelledby="who"><h2 id="who">Who is it for?</h2>'
            '<p>New to padel, coming over from tennis, playing tournaments, or asking for your child: send Dima a message, say where you are with the game, and ask which sessions would suit you.</p></section>')


YOURS = f'''<section class="yours" aria-labelledby="yours-h">
<h2 id="yours-h">This site is yours, Dima</h2>
<p>Everything on this site lives in a GitHub repository that you control: <a href="https://github.com/SovereignWebsite/Site__Sport__Padel__Dima">SovereignWebsite/Site__Sport__Padel__Dima</a>. Send Dinis your GitHub name and ask "here's my GitHub, can I edit it?", and it is yours to change.</p>
<p>You can edit it yourself on GitHub, or with your own Claude: connect it to the repository and say what you want, in plain words. It makes the change and the site updates in a minute or two.</p>
<ul><li>Your words, facts and results</li><li>Your photos and videos</li><li>Which of the <a href="/designs/">five designs</a> the site uses, or a mix of them</li><li>The plays you teach, drawn in the <a href="{STUDIO}">Padel Studio</a></li><li>How people book you</li></ul>
<p><a href="/start/#questions">Start here</a>: the steps, and a few questions for you.</p>
</section>'''
HOME_FOOTER = f"""<footer class="site wrap">
<nav aria-label="About this site"><a href="/designs/">Designs</a><a href="/plays/">Plays</a><a href="/start/">Start here</a><a href="/agents/">Use with your AI</a><a href="/admin/">How this site was made</a><a href="/policy/">How this site is governed</a></nav>
Photos and video of Dima: from his Instagram, <a href="{IG}">@dimapadellondon</a>. The animated plays come from the <a href="{STUDIO}">Padel Studio</a> library and show general coaching ideas. A sovereign website, made with the <a href="https://sovereignwebsite.org/">open pattern</a>. Source: <a href="https://github.com/SovereignWebsite/Site__Sport__Padel__Dima">github.com/SovereignWebsite/Site__Sport__Padel__Dima</a>.
</footer>
<script src="https://padel.sport.sovereignweb.site/studio/embed.js" defer></script>"""
BAND = f'<div class="band"><h2>Ready to play?</h2><a class="cta" href="{IG}">@dimapadellondon <span aria-hidden="true">&rarr;</span></a></div>'
MORE = '<p class="morelinks"><a href="/plays/">The lob to take the net</a><a href="/plays/">Defending off the back glass</a></p>'
CTA = f'<a class="cta" href="{IG}">Message Dima on Instagram <span aria-hidden="true">&rarr;</span></a>'
NAV = '<nav class="navlinks" aria-label="This site"><a href="/plays/">Plays</a><a href="/designs/">Designs</a></nav>'


# 2. MATCHDAY: a live TV broadcast. Score bug, lower third, scoreboard stats, a highlights reel that scrolls sideways.
def d1():
    css = CSSD[2] = """
:root{--bg:#eef2f8;--fg:#0b1626;--muted:#45556b;--link:#0a4fa3;--note-bg:#ffe94d;--note-fg:#0b1626;--blue:#0a3d91;--ball:#ffe94d;--red:#d01526}
@media (prefers-color-scheme:dark){:root{--bg:#07101d;--fg:#eef3fa;--muted:#a9b8cc;--link:#8dc0ff}}
body{font-family:"Barlow Condensed",system-ui,sans-serif;font-size:20px}
.bug{background:#0b1626;color:#fff;display:flex;align-items:stretch;flex-wrap:wrap;font-weight:800;text-transform:uppercase;letter-spacing:.06em}
.bug>span{padding:.5rem 1rem;display:flex;align-items:center}
.bug .live{background:var(--red);gap:.5rem}
.bug .live::before{content:"";width:.6rem;height:.6rem;border-radius:50%;background:#fff;animation:rec 1.4s steps(2) infinite}
@keyframes rec{50%{opacity:.2}}
.bug .who{background:var(--blue)}.bug .where{color:var(--ball)}
.bug nav{margin-left:auto;padding:0 1rem}.bug nav a{color:#fff}
.screen{background:linear-gradient(180deg,var(--blue),#062b68);color:#fff;padding:2.5rem 0 0}
.screen .wrap{display:grid;gap:2rem}
@media (max-width:59.99rem){.screen{padding-top:0}.screen .wrap{gap:1.2rem;padding:0}.screen .txt{padding:0 1.25rem 2rem}.screen .tv{order:-1;border-width:0 0 6px}.screen .tv img{aspect-ratio:auto;width:100%;height:max(26rem,calc(100svh - 230px));object-fit:cover;object-position:50% 30%}
  .bug{position:absolute;left:0;right:0;z-index:2;background:rgba(11,22,38,.86)}}
/* design.b round 4: on phones the LIVE bar sits over the photo, which fills most of the first screen */
@media (min-width:60rem){.screen .wrap{grid-template-columns:.9fr 1.1fr;align-items:end}.screen .txt{padding-bottom:2.5rem}}
.screen h1{font-weight:800;text-transform:uppercase;font-size:clamp(6rem,22vw,13rem);line-height:.82;margin:0}
.screen .lead{font-size:1.5rem;color:#dbe6f7;margin:1rem 0 1.5rem}
.cta{background:var(--ball);color:#0b1626;text-transform:uppercase;letter-spacing:.06em}.cta:hover,.cta:focus-visible{background:#fff}
.tv{position:relative;border:6px solid var(--ball);border-bottom:0;margin:0}
.tv img{width:100%;aspect-ratio:16/11;object-fit:cover;object-position:50% 20%}
.third{position:absolute;left:0;right:0;bottom:1rem;display:flex;flex-wrap:wrap;font-weight:800;text-transform:uppercase;font-size:1.6rem}
.third b{background:var(--ball);color:#0b1626;padding:.2rem .8rem}.third span{background:#0b1626;color:#fff;padding:.2rem .8rem;letter-spacing:.06em}
.board{background:#0b1626;color:#fff;margin:0;padding:0;list-style:none;border-top:6px solid var(--red)}
.board li{display:grid;grid-template-columns:7rem 1fr;align-items:center;border-bottom:1px solid #22324a;max-width:74rem;margin:0 auto}
.board b{background:var(--ball);color:#0b1626;font-size:2.4rem;font-weight:800;text-align:center;padding:.4rem 0}
.board span{padding:.4rem 1rem;text-transform:uppercase;letter-spacing:.06em;font-weight:700;font-size:1.3rem}
section.blk{padding:3rem 0}
h2{font-weight:800;text-transform:uppercase;font-size:clamp(2.4rem,6vw,3.6rem);line-height:1;margin:0 0 .8rem}
.blk p{font-family:system-ui,sans-serif;font-size:18px;color:var(--muted)}
.reel{display:flex;gap:1rem;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:1rem;margin-top:0;margin-bottom:0;list-style:none}
.reel li{flex:0 0 min(72vw,20rem);scroll-snap-align:start;background:#0b1626;color:#fff}
.reel figure{margin:0}.reel img,.reel video{width:100%;aspect-ratio:3/4;object-fit:cover}
.reel .cap{display:flex;gap:.5rem;align-items:center;padding:.4rem .6rem;text-transform:uppercase;font-weight:700;letter-spacing:.04em}
.reel .cap i{font-style:normal;background:var(--red);padding:0 .4rem}
.reel:focus-visible{outline:3px solid var(--red)}
.lab-frame{background:#0b1626;border-top:6px solid var(--red);color:#e8eef7;--muted:#c3cfdf;--fg:#e8eef7}.lab-frame a{color:var(--ball)}
.band{background:var(--ball);color:#0b1626;display:flex;flex-wrap:wrap;gap:1rem;align-items:center;justify-content:space-between;padding:2rem;margin-top:1.5rem}
.band h2{margin:0}.band .cta{background:#0b1626;color:var(--ball)}
footer.site{color:var(--muted)}
"""
    reel = [f'<li><figure>{VIDEO}<figcaption class="cap"><i>Replay</i> Viboras, Rocks Lane Chiswick</figcaption></figure></li>']
    reel += [f'<li><figure>{img(k)}<figcaption class="cap"><i>{i+1:02d}</i> {P[k][4]}</figcaption></figure></li>' for i, k in enumerate(ORDER)]
    body = top(2, "Matchday") + f"""
<div class="bug"><span class="live">Live</span><span class="who">Dima</span><span class="where">Padel coach, London</span>{NAV.replace('class="navlinks"', 'class="navlinks"', 1)}</div>
<div class="screen"><div class="wrap">
<div class="txt"><h1>Dima</h1><p class="lead">{LEAD}</p>{CTA}</div>
<figure class="tv">{img("t1", lazy=False)}<figcaption class="third"><b>Dima</b><span>Padel coach, London</span></figcaption></figure>
</div></div>
</header>
<main id="main">
<ul class="board" aria-label="At a glance">
<li><b>2013</b><span>Coaching since</span></li>
<li><b>2025</b><span>UK iPadel Mixed National Champion</span></li>
<li><b>2</b><span>Sports: accredited padel and tennis coach</span></li>
</ul>
<section class="blk" aria-labelledby="co"><div class="wrap">
<h2 id="co">Pre-match: book a session</h2><p>On court at Rocks Lane, London, for padel and tennis. For times and prices, message Dima: no prices are listed here until he sets them.</p>{BAND}{who()}
</div></section>
<section class="blk" aria-labelledby="hl"><div class="wrap">
<h2 id="hl">Highlights</h2><p>Swipe through the reel. Press play on the replay for Dima's viboras.</p></div>
<ul class="reel wrap" tabindex="0" aria-label="Highlights reel">{"".join(reel)}</ul></section>
<section class="blk" aria-labelledby="lab"><div class="wrap">
<h2 id="lab">The replay room</h2><p>Slow it down and watch the shape of a point: the serve, then both players moving up to the net together.</p>
<div class="lab-frame">{play("broadcast")}</div>{MORE}
</div></section>
<div class="wrap">{vibora("broadcast")}</div>
</main>"""
    return page(2, "Matchday", "A live TV broadcast: score bug, lower third, scoreboard and a highlights reel.", css, body)


# 1. NIGHT SESSION (also the live home page; Dinis, 4 Dec 2026: "the first one should always be the one that has a big photo of the player"): the floodlit court at night. A full-screen photograph, the name across it, a masonry wall.
def d2(home=False):
    css = CSSD[1] = """
:root{--bg:#06080a;--fg:#f3f5ef;--muted:#aab2a8;--link:#d9f74a;--note-bg:#d9f74a;--note-fg:#06080a;--ball:#d9f74a}
body{font-size:19px}
.night{position:relative;min-height:min(100svh,58rem);display:grid;align-items:end;overflow:hidden;color:#fff}
.night>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:62% 30%}
.night::after{content:"";position:absolute;inset:0;background:radial-gradient(50% 45% at 62% 20%,rgba(255,255,230,.16),transparent 70%),linear-gradient(180deg,rgba(6,8,10,.25),rgba(6,8,10,0) 40%,rgba(6,8,10,.95))}
.night .in{position:relative;z-index:1;padding-bottom:3rem;padding-top:5rem}
.bar{position:absolute;top:0;left:0;right:0;z-index:2;display:flex;justify-content:space-between;align-items:center;padding-top:1rem}
.bar .name{color:#fff;font-weight:700;text-decoration:none}.bar .navlinks a{color:#fff}
.bar{padding-top:2rem;flex-wrap:wrap;gap:0 1rem;background:linear-gradient(180deg,rgba(6,8,10,.75),rgba(6,8,10,0))}
@media (max-width:47rem){.bar .name{width:100%}.bar .navlinks{gap:0 .9rem}.bar .navlinks a{font-size:15px;min-height:40px}.night{min-height:calc(100svh - 76px)}body:has(.dbar) .night{min-height:calc(100svh - 127px)}.night .in{padding-bottom:1.5rem}}
.home-top{--family-fg:#d7ddd3;--family-fg-strong:#fff;--family-bg:#11151a}
.night h1{font-family:"Big Shoulders Display",system-ui,sans-serif;font-weight:900;text-transform:uppercase;font-size:clamp(7rem,30vw,22rem);line-height:.78;margin:0;color:var(--ball);text-shadow:0 0 60px rgba(217,247,74,.25)}
.kick{font-family:"Big Shoulders Display",system-ui,sans-serif;font-weight:800;letter-spacing:.3em;text-transform:uppercase;font-size:1.3rem;margin:0}
.lead{font-size:1.3rem;color:#e3e8df;max-width:30rem}
.cta{background:var(--ball);color:#06080a;border-radius:999px}.cta:hover,.cta:focus-visible{background:#fff}
.lines{list-style:none;margin:0;padding:3rem 0;display:grid;gap:.4rem}
.lines li{font-family:"Big Shoulders Display",system-ui,sans-serif;font-weight:800;text-transform:uppercase;font-size:clamp(1.8rem,6vw,3.6rem);line-height:1.05;border-bottom:1px solid #20261f;padding:.6rem 0}
.lines b{color:var(--ball)}
h2{font-family:"Big Shoulders Display",system-ui,sans-serif;font-weight:900;text-transform:uppercase;font-size:clamp(2.6rem,7vw,4.4rem);line-height:1;margin:0 0 1rem}
section.blk{padding:2.5rem 0}.blk p{color:var(--muted)}
.wall{columns:2 11rem;column-gap:1rem;margin:0;padding:0;list-style:none}
@media (min-width:60rem){.wall{columns:4}}
.wall li{break-inside:avoid;margin:0 0 1rem}
@media (max-width:47rem){.wall{display:flex;columns:auto;overflow-x:auto;scroll-snap-type:x mandatory;gap:1rem;padding-bottom:.8rem}.wall>li{flex:0 0 74vw;scroll-snap-align:start;margin:0}}
.wall figure{margin:0}
.wall img,.wall video{width:100%;height:auto;border-radius:18px;box-shadow:0 0 0 1px #20261f}
.wall figcaption{font-size:.85rem;color:var(--muted);padding:.3rem .2rem 0}
.lab-frame{background:radial-gradient(70% 60% at 50% 0%,#1d261c,#0b0f0c 80%);border-radius:24px;border:1px solid #2a3028}
.band{border:2px solid var(--ball);border-radius:24px;padding:2rem;display:flex;flex-wrap:wrap;gap:1rem;align-items:center;justify-content:space-between}
.band h2{margin:0}
footer.site{color:var(--muted);border-top:1px solid #20261f}
.yours{border:1px solid #2a3028;border-radius:24px;padding:1.6rem;margin:1rem 0 2.5rem;background:#0b0f0c}.yours h2{font-size:clamp(2rem,5vw,3rem)}
.yours p,.yours ul{color:var(--muted)}.yours ul{padding-left:1.2rem}.yours a{overflow-wrap:anywhere}
"""
    wall = [f'<li><figure>{VIDEO}<figcaption>{VIDEO_CAP}</figcaption></figure></li>']
    wall += [f'<li><figure>{img(k)}<figcaption>{P[k][4]}</figcaption></figure></li>' for k in ["n2", "m1", "l3", "n3", "t1", "l2", "m2", "t3", "l1", "t2"]]
    hd = f'<header class="top home-top">\n{FC_HTML}' if home else top(1, "Night Session")
    nav = ('<nav class="navlinks" aria-label="This site"><a href="/designs/">Designs</a><a href="/plays/">Plays</a><a href="/start/">Start here</a><a href="/agents/">Use with your AI</a></nav>' if home else NAV)
    body = hd + f"""
<div class="night">{img("n1", lazy=False)}
<div class="bar wrap"><a class="name" href="/">Dima, padel coach</a>{nav}</div>
<div class="in wrap"><p class="kick">Padel coach, London</p><h1>Dima</h1><p class="lead">{LEAD}</p>{CTA}</div>
</div>
</header>
<main id="main" class="wrap">
<ul class="lines" aria-label="At a glance">
<li>On court since <b>2013</b></li>
<li><b>2025</b> UK iPadel Mixed National Champion</li>
<li>Accredited in <b>padel</b> and <b>tennis</b></li>
</ul>
<section class="blk" aria-labelledby="wl"><h2 id="wl">Under the lights</h2><ul class="wall" tabindex="0" aria-label="Photos and video">{"".join(wall)}</ul></section>
{who()}
<section class="blk" aria-labelledby="lab"><h2 id="lab">After dark, the basics</h2><p>Every point starts with a shape. Press play: serve, then both players move in together to take the net.</p><div class="lab-frame">{play("chalk")}</div>{MORE}</section>
{vibora("night")}
<section class="blk" aria-labelledby="co"><h2 id="co">Train with Dima</h2><p>Sessions with Dima are at Rocks Lane in London, padel or tennis. Times and prices: ask him directly, as this site lists none until he sets them.</p>{BAND}</section>
{YOURS if home else ""}
</main>"""
    if home:
        return (head("/", "Dima, padel coach", HOME_DESC, index=True) + "<style>\n" + FONTS + min_font(BASECSS + TLCSS) + FC_CSS + min_font(css) + "</style>\n</head>\n<body>\n"
                + '<a class="skip" href="#main">Skip to content</a>\n' + body + "\n" + HOME_FOOTER + "\n</body>\n</html>\n")
    return page(1, "Night Session", "The floodlit court at night: a full-screen photograph, the name across it, a wall of photos. Dark on purpose.", css, body)


# 3. CLUB POSTER: a bold printed poster. Narrow headlines, wide labels, numbered prints pinned in a grid.
def d3():
    css = CSSD[3] = """
:root{--bg:#f4ecdc;--fg:#1a1410;--muted:#5a4d40;--link:#b3261e;--note-bg:#1a1410;--note-fg:#f4ecdc;--red:#c8302a;--blue:#1d4e89;--paper:#fffaf0}
@media (prefers-color-scheme:dark){:root{--bg:#17120d;--fg:#f4ecdc;--muted:#c9bba7;--link:#ff8a7a;--paper:#241c14}}
body{font-family:"Archivo",system-ui,sans-serif}
.poster{border-bottom:14px solid var(--red);padding-bottom:2.5rem}
.pbar{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;padding-top:1rem;border-bottom:3px solid var(--fg);margin-bottom:1.5rem}
.pbar .name{font-weight:800;color:var(--fg);text-decoration:none;font-stretch:125%;text-transform:uppercase;letter-spacing:.2em;font-size:.8rem}
.pbar .navlinks a{color:var(--fg)}
.pgrid{display:grid;gap:2.5rem}
@media (max-width:59.99rem){.poster{display:flex;flex-direction:column}.poster .pgrid{order:1;padding-top:1rem}.poster .pbar{order:2;margin:1.5rem 0 0}.pgrid .frame{order:-1;margin:0 -.6rem .6rem;padding:.5rem;transform:rotate(.8deg)}.pgrid .frame img{aspect-ratio:auto;height:max(24rem,calc(100svh - 330px))}.pgrid{gap:1.6rem}}
@media (min-width:60rem){.pgrid{grid-template-columns:1.1fr .9fr;align-items:center}}
.poster h1{font-weight:900;font-stretch:62%;text-transform:uppercase;font-size:clamp(8rem,36vw,21rem);line-height:.8;margin:0;color:var(--red);letter-spacing:-.01em}
.kick{font-weight:700;font-stretch:125%;text-transform:uppercase;letter-spacing:.35em;font-size:.85rem;border-top:3px solid currentColor;border-bottom:3px solid currentColor;padding:.4rem 0;display:inline-block;margin:0}
.lead{font-size:1.4rem;font-stretch:90%}
.cta{background:var(--blue);color:#fff;font-stretch:125%;text-transform:uppercase;letter-spacing:.12em;font-size:.9rem}.cta:hover,.cta:focus-visible{background:var(--red)}
.frame{margin:0 .8rem;background:var(--blue);padding:1rem;outline:3px solid var(--fg);outline-offset:8px;transform:rotate(1.5deg)}
.frame img{width:100%;aspect-ratio:4/5;object-fit:cover}
.frame figcaption{color:#f4ecdc;font-stretch:125%;text-transform:uppercase;letter-spacing:.25em;font-size:.7rem;padding-top:.6rem}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(14rem,1fr));margin:2.5rem 0;padding:0;list-style:none;border-top:3px solid var(--fg);border-bottom:3px solid var(--fg)}
.facts li{padding:1.2rem 1rem}.facts li+li{border-left:3px solid var(--fg)}
@media (max-width:47rem){.facts li+li{border-left:0;border-top:3px solid var(--fg)}}
.facts b{display:block;font-weight:900;font-stretch:62%;font-size:4rem;line-height:1;color:var(--blue);text-transform:uppercase}
@media (prefers-color-scheme:dark){.facts b{color:#8fb7ee}}
.facts span{font-stretch:125%;text-transform:uppercase;letter-spacing:.14em;font-size:.8rem;font-weight:700}
h2{font-weight:900;font-stretch:62%;text-transform:uppercase;font-size:clamp(3rem,9vw,5.4rem);line-height:.95;margin:0 0 1rem}
section.blk{padding:2rem 0}.blk p{color:var(--muted)}
.prints{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,15rem),1fr));gap:2rem 1.5rem;margin:0;padding:0;list-style:none}
.prints figure{margin:0;background:var(--paper);padding:.7rem .7rem 0;box-shadow:0 2px 0 var(--fg)}
.prints li:nth-child(odd) figure{transform:rotate(-1.2deg)}.prints li:nth-child(even) figure{transform:rotate(1deg)}
.prints img,.prints video{width:100%;aspect-ratio:1;object-fit:cover}
@media (max-width:47rem){.prints{display:flex;columns:auto;overflow-x:auto;scroll-snap-type:x mandatory;gap:1rem;padding-bottom:.8rem}.prints>li{flex:0 0 74vw;scroll-snap-align:start;margin:0}}

.prints figcaption{display:flex;gap:.6rem;align-items:baseline;padding:.6rem 0;font-stretch:110%;font-size:.85rem;color:var(--fg)}
.prints figcaption b{font-weight:900;font-stretch:62%;font-size:1.6rem;color:var(--red)}
@media (prefers-color-scheme:dark){.prints figcaption b{color:#ff8a7a}}
.lab-frame{background:var(--blue);outline:3px solid var(--fg);outline-offset:6px;color:#fff;--muted:#e6eefa;--fg:#fff}.lab-frame a{color:#ffe1a8}
.band{background:var(--red);color:#fff;padding:2rem;display:flex;flex-wrap:wrap;gap:1rem;align-items:center;justify-content:space-between;margin:2rem 0}
.band h2{margin:0}.band .cta{background:#f4ecdc;color:#1a1410}
footer.site{color:var(--muted);border-top:3px solid var(--fg)}
"""
    items = [f'<li><figure>{VIDEO}<figcaption><b>00</b> {VIDEO_CAP}</figcaption></figure></li>']
    items += [f'<li><figure>{img(k)}<figcaption><b>{i+1:02d}</b> {P[k][4]}</figcaption></figure></li>' for i, k in enumerate(ORDER)]
    body = top(3, "Club Poster") + f"""
<div class="poster wrap">
<div class="pbar"><a class="name" href="/">Dima, padel coach</a>{NAV}</div>
<div class="pgrid">
<div><p class="kick">Padel coach, London</p><h1>Dima</h1><p class="lead">{LEAD}</p>{CTA}</div>
<figure class="frame">{img("t3", lazy=False)}<figcaption>Rocks Lane, London</figcaption></figure>
</div></div>
</header>
<main id="main" class="wrap">
<ul class="facts" aria-label="At a glance">
<li><b>2013</b><span>Coaching since</span></li>
<li><b>2025</b><span>UK iPadel Mixed National Champion</span></li>
<li><b>2 sports</b><span>Accredited padel and tennis coach</span></li>
</ul>
<section class="blk" aria-labelledby="co"><h2 id="co">Notice: lessons with a national champion</h2><p>Padel and tennis coaching at Rocks Lane, London. Ask Dima for times and prices: they go up here only once he sets them.</p>{BAND}{who()}</section>
<section class="blk" aria-labelledby="pr"><h2 id="pr">The prints</h2><ul class="prints" tabindex="0" aria-label="Photos and video">{"".join(items)}</ul></section>
{vibora("print")}
<section class="blk" aria-labelledby="lab"><h2 id="lab">The first lesson</h2><p>A diagram worth pinning up: serve, then both players move in to take the net.</p><div class="lab-frame">{play("print")}</div>{MORE}</section>
</main>"""
    return page(3, "Club Poster", "A bold club poster: very narrow headlines, very wide labels, numbered prints pinned in a grid.", css, body)


# 4. COVER STORY: a sports magazine. A cover with masthead and cover lines, then an article with spreads.
def d4():
    css = CSSD[4] = """
:root{--bg:#fbf8f3;--fg:#141414;--muted:#55524c;--link:#9b2c1f;--note-bg:#141414;--note-fg:#fbf8f3;--accent:#9b2c1f}
@media (prefers-color-scheme:dark){:root{--bg:#131211;--fg:#f2eee7;--muted:#bdb6aa;--link:#f29a8b;--accent:#f29a8b}}
body{font-family:system-ui,-apple-system,Segoe UI,sans-serif;font-size:19px;line-height:1.6}
.cover,h2,blockquote,.dek,.mast .t{font-family:"Instrument Serif",Georgia,serif}
.cover{position:relative;max-width:74rem;margin:1.5rem auto 0;color:#fff;overflow:hidden;min-height:min(92svh,56rem);display:grid;background:#222}
.cover>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 25%}
.cover::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.6),rgba(0,0,0,0) 35%,rgba(0,0,0,0) 50%,rgba(0,0,0,.8))}
.cin{position:relative;z-index:1;display:grid;grid-template-rows:auto 1fr auto;padding:1.25rem}
.mast{display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:.5rem}
.mast .t{font-style:italic;font-size:clamp(3.6rem,13vw,8.5rem);line-height:.85;letter-spacing:-.02em;margin:0}
.mast .navlinks a{color:#fff;font-family:system-ui,sans-serif;font-size:16px}
.mast .issue{font-family:"IBM Plex Mono",monospace;font-size:13px;letter-spacing:.12em;text-transform:uppercase;margin:0}
.lines{display:grid;gap:.4rem;max-width:26rem;margin:0;padding:0;list-style:none}
.lines li{font-size:1.5rem;line-height:1.15;border-top:1px solid rgba(255,255,255,.6);padding-top:.4rem}
.lines b{font-family:system-ui,sans-serif;font-weight:800;font-size:.8rem;letter-spacing:.14em;text-transform:uppercase;display:block}
.cover h1{font-size:clamp(5rem,19vw,10rem);line-height:.85;margin:1rem 0 .8rem;font-weight:400;letter-spacing:-.02em}
@media (max-width:47rem){.cover{min-height:calc(100svh - 200px)}}
.cover h1 i{display:block;font-size:max(1.4rem,.22em);line-height:1.15;letter-spacing:0}
.cta{background:#fff;color:#141414;font-family:system-ui,sans-serif;border-radius:2px}.cta:hover,.cta:focus-visible{background:#f2d7d2}
article{max-width:40rem;margin:0 auto;padding:3rem 1.25rem 1rem}
.dek{font-size:1.7rem;line-height:1.3;color:var(--fg)}
article p.first::first-letter{float:left;font-size:5.2rem;line-height:.8;padding:.3rem .5rem 0 0;color:var(--accent)}
blockquote{margin:2.5rem 0;padding:1.5rem 0;border-top:2px solid var(--fg);border-bottom:2px solid var(--fg);font-size:clamp(2rem,5vw,3rem);line-height:1.1;font-style:italic;text-align:center}
blockquote span{display:block;font-family:"IBM Plex Mono",monospace;font-style:normal;font-size:13px;letter-spacing:.12em;text-transform:uppercase;margin-top:.8rem;color:var(--muted)}
h2{font-weight:400;font-style:italic;font-size:clamp(2.4rem,6vw,3.6rem);line-height:1;margin:0 0 1rem}
.spread{max-width:74rem;margin:3rem auto;padding:0 1.25rem;display:grid;gap:1rem;grid-template-columns:repeat(6,1fr)}
.spread figure{margin:0;display:flex;flex-direction:column}.spread img{width:100%;flex:1;object-fit:cover;min-height:0}
.spread figcaption{font-family:"IBM Plex Mono",monospace;font-size:14px;letter-spacing:.06em;color:var(--muted);padding-top:.3rem}
.s-a{grid-column:span 4;grid-row:span 2}.spread figure.s-a img{flex:none}.s-b,.s-c,.s-d,.s-e,.s-f{grid-column:span 2}
.s-a img{aspect-ratio:4/3;object-position:50% 30%}.s-b img,.s-c img,.s-d img,.s-e img,.s-f img{aspect-ratio:1}
@media (max-width:47rem){.spread{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:1rem;padding-bottom:.8rem}.spread figure{flex:0 0 82vw;scroll-snap-align:start}.spread img,.spread .s-a img{aspect-ratio:4/5;flex:none}}
.side{max-width:74rem;margin:0 auto;padding:2rem 1.25rem;display:grid;gap:2rem}
@media (min-width:56rem){.side{grid-template-columns:1fr 2fr}}
.side figure{margin:0}.side figcaption{font-family:"IBM Plex Mono",monospace;font-size:14px;color:var(--muted);padding-top:.3rem}
.side p{color:var(--muted)}
.lab-frame{border:2px solid var(--fg)}
.article-wide{max-width:74rem;margin:0 auto;padding:0 1.25rem}.article-wide .tline b{font-weight:400;font-style:italic}
.sign{max-width:40rem;margin:2rem auto 3rem;padding:0 1.25rem;text-align:center}
.sign p{color:var(--muted)}.sign .cta{background:var(--fg);color:var(--bg)}
footer.site{color:var(--muted)}
"""
    spread = "".join(f'<figure class="{c}">{img(k)}<figcaption>{P[k][4]}</figcaption></figure>' for c, k in [("s-a", "m1"), ("s-b", "n2"), ("s-c", "t1"), ("s-d", "l3"), ("s-e", "m2"), ("s-f", "t3")])
    spread2 = "".join(f'<figure class="{c}">{img(k)}<figcaption>{P[k][4]}</figcaption></figure>' for c, k in [("s-a", "l1"), ("s-b", "n3"), ("s-c", "t2"), ("s-d", "n1")])
    body = top(4, "Cover Story") + f"""
<div class="cover">{img("l2", lazy=False)}
<div class="cin">
<div class="mast"><p class="t" aria-hidden="true">Padel</p><div><p class="issue">The coach issue, London</p>{NAV}</div></div>
<div></div>
<div>
<ul class="lines" aria-label="Cover lines">
<li><b>Since 2013</b>Coaching padel and tennis</li>
<li><b>2025</b>UK iPadel Mixed National Champion</li>
</ul>
<h1>Dima <i>a padel coach at Rocks Lane, London</i></h1>
{CTA}
</div></div></div>
</header>
<main id="main">
<article>
<p class="dek">{LEAD}</p>
<p class="first">{COACH}</p>
<blockquote>UK iPadel Mixed National Champion<span>2025</span></blockquote>
<p>He is accredited to coach both padel and tennis. His Instagram, <a href="{IG}">@dimapadellondon</a>, follows his tournaments and training. Below, a few frames from it.</p>
</article>
<section class="spread" tabindex="0" aria-label="Photo spread">{spread}</section>
<div class="side">
<figure>{VIDEO}<figcaption>{VIDEO_CAP}</figcaption></figure>
<section aria-labelledby="lab"><h2 id="lab">The diagram</h2><p>{PLAYTXT}</p><div class="lab-frame">{play("print")}</div>{MORE}</section>
</div>
<div class="article-wide">{vibora("")}{TIMELINE}</div>
<section class="spread" tabindex="0" aria-label="More photographs">{spread2}</section>
<div class="article-wide">{who()}</div>
<div class="sign"><h2>Ready to play?</h2><p>Send Dima a message to book a session.</p><a class="cta" href="{IG}">@dimapadellondon <span aria-hidden="true">&rarr;</span></a></div>
</main>"""
    return page(4, "Cover Story", "A sports magazine: a cover with masthead and cover lines, then an article with photo spreads.", css, body)


# 5. COURT IN MOTION: a WebGL court with balls flying in arcs behind the name; data readouts; tilting cards.
def d5():
    css = CSSD[5] = """
:root{--bg:#050912;--fg:#e9f1ff;--muted:#9fb0c8;--link:#d8f84a;--note-bg:#d8f84a;--note-fg:#050912;--ball:#d8f84a;--cyan:#8cd8ff}
body{font-family:"Space Grotesk",system-ui,sans-serif}
.motion{position:relative;min-height:min(100svh,52rem);overflow:hidden;background:radial-gradient(80% 70% at 50% 100%,#0e2547,#050912 70%)}
.motion canvas{position:absolute;inset:0;width:100%;height:100%}
.mbar{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;padding-top:1rem}
.mbar .name{font-family:"IBM Plex Mono",monospace;color:var(--fg);text-decoration:none;font-size:15px}
.mbar .navlinks a{color:var(--fg)}
.mgrid{position:relative;z-index:2;display:grid;gap:2rem;align-items:center;padding-top:3rem;padding-bottom:4rem}
@media (max-width:59.99rem){.mgrid .orb{order:-1;width:calc(100% + 2.5rem);margin:0 -1.25rem;aspect-ratio:auto;height:max(24rem,calc(100svh - 360px));border-radius:0}.mgrid .orb img{border-radius:0;object-position:46% 50%;box-shadow:none;border-bottom:3px solid var(--ball)}.mgrid .orb::before{display:none}.motion h1{font-size:clamp(5rem,22vw,15rem)}.mgrid{padding-top:1.5rem;gap:1.2rem}}
@media (min-width:60rem){.mgrid{grid-template-columns:1.2fr .8fr}}
.tag{font-family:"IBM Plex Mono",monospace;font-size:14px;letter-spacing:.14em;text-transform:uppercase;color:var(--cyan);margin:0}
.motion h1{font-weight:700;font-size:clamp(6rem,24vw,15rem);line-height:.8;letter-spacing:-.05em;margin:.4rem 0;color:#fff;text-shadow:0 4px 30px rgba(5,9,18,.8)}
.motion h1 span{color:var(--ball)}
.lead{font-size:1.3rem;color:#d3deef;max-width:30rem;text-shadow:0 2px 12px rgba(5,9,18,.9)}
.cta{background:var(--ball);color:#050912;border-radius:10px}.cta:hover,.cta:focus-visible{background:#fff}
.orb{width:min(88%,28rem);justify-self:center;aspect-ratio:1;border-radius:50%;position:relative}
.orb img{width:100%;height:100%;border-radius:50%;object-fit:cover;box-shadow:0 0 0 3px var(--ball),0 0 80px rgba(216,248,74,.25)}
.orb::before{content:"";position:absolute;inset:-16px;border-radius:50%;border:2px dashed rgba(140,216,255,.6);animation:spin 30s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.read{display:grid;grid-template-columns:repeat(auto-fit,minmax(14rem,1fr));gap:1rem;margin:0;padding:2.5rem 0;list-style:none}
.read li{border:1px solid #1d2b44;border-radius:12px;padding:1.2rem;background:linear-gradient(180deg,#0b1424,#070c16)}
.read .k{font-family:"IBM Plex Mono",monospace;font-size:15px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.read b{display:block;font-size:3rem;line-height:1.05;color:var(--ball);font-weight:700}
.read .bar{height:6px;border-radius:3px;background:#1d2b44;margin-top:.8rem;overflow:hidden}
.read .bar i{display:block;height:100%;background:linear-gradient(90deg,var(--cyan),var(--ball));animation:fill 1.6s ease-out both}
@keyframes fill{from{width:0}}
h2{font-weight:700;font-size:clamp(2.2rem,5vw,3.4rem);letter-spacing:-.03em;line-height:1;margin:0 0 1rem}
h2 small{display:block;font-family:"IBM Plex Mono",monospace;font-weight:400;font-size:14px;letter-spacing:.14em;text-transform:uppercase;color:var(--cyan);margin-bottom:.5rem}
section.blk{padding:2.5rem 0}.blk p{color:var(--muted)}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,14rem),1fr));gap:1.2rem;margin:0;padding:0;list-style:none;perspective:900px}
.cards figure{margin:0;border-radius:14px;overflow:hidden;background:#0b1424;border:1px solid #1d2b44;transition:transform .35s ease,box-shadow .35s ease;transform:rotateX(5deg) rotateY(-6deg)}
.cards li:nth-child(even) figure{transform:rotateX(5deg) rotateY(6deg)}
.cards li figure:hover,.cards li figure:focus-within{transform:none;box-shadow:0 20px 50px rgba(140,216,255,.18)}
.cards img,.cards video{width:100%;aspect-ratio:4/5;object-fit:cover}
@media (max-width:47rem){.cards{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:.8rem}.cards>li{flex:0 0 74vw;scroll-snap-align:start}}
.gl-pause{min-height:44px;padding:.4rem 1rem;border-radius:10px;border:1px solid #3a4b66;background:rgba(5,9,18,.6);color:var(--fg);font:500 15px/1 "IBM Plex Mono",monospace;cursor:pointer}
.cards figcaption{font-family:"IBM Plex Mono",monospace;font-size:15px;padding:.5rem .7rem;color:var(--muted)}
.lab-frame{border:1px solid #1d2b44;border-radius:16px;background:#070c16}
.tl{--tl:var(--ball)}.tline{color:var(--cyan)}.tline b{color:var(--ball)}.tline span{color:var(--muted)}
.band{border-radius:16px;padding:2rem;display:flex;flex-wrap:wrap;gap:1rem;align-items:center;justify-content:space-between;background:linear-gradient(90deg,#0e2547,#132f1f)}
.band h2{margin:0}
footer.site{color:var(--muted);border-top:1px solid #1d2b44}
"""
    cards = [f'<li><figure>{VIDEO}<figcaption>01: viboras, Rocks Lane Chiswick</figcaption></figure></li>']
    cards += [f'<li><figure>{img(k)}<figcaption>{i+2:02d}: {P[k][4]}</figcaption></figure></li>' for i, k in enumerate(ORDER)]
    body = top(5, "Court in Motion") + f"""
<div class="motion">
<canvas data-court-gl aria-hidden="true"></canvas>
<div class="mbar wrap"><a class="name" href="/">dima / padel coach</a>{NAV}</div>
<div class="mgrid wrap">
<div><p class="tag">Padel coach, London</p><h1>Dima<span>.</span></h1><p class="lead">{LEAD}</p>{CTA}<p><button class="gl-pause" type="button" data-court-pause aria-pressed="false">Pause animation</button></p></div>
<div class="orb"><img src="/assets/img/dima-night-2.webp" width="1000" height="856" alt="Dima reaching for a volley, racket raised, in motion blur"></div>
</div></div>
</header>
<main id="main" class="wrap">
<ul class="read" aria-label="At a glance">
<li><span class="k">On court since</span><b>2013</b><div class="bar" aria-hidden="true"><i style="width:100%"></i></div></li>
<li><span class="k">UK iPadel Mixed National Champion</span><b>2025</b><div class="bar" aria-hidden="true"><i style="width:100%"></i></div></li>
<li><span class="k">Accredited coach</span><b>Padel + tennis</b><div class="bar" aria-hidden="true"><i style="width:100%"></i></div></li>
</ul>
<section class="blk" aria-labelledby="ar"><h2 id="ar"><small>On court</small>Frames</h2><ul class="cards" tabindex="0" aria-label="Photos and video">{"".join(cards)}</ul></section>
<section class="blk" aria-labelledby="lab"><h2 id="lab"><small>Simulation</small>Watch the game</h2><p>{PLAYTXT}</p><div class="lab-frame">{play("arcade")}</div>{MORE}</section>
{vibora("night")}
{HEAT}
{TIMELINE}
{who()}
<section class="blk" aria-labelledby="co"><h2 id="co"><small>Sessions</small>Train with Dima</h2><p>{COACH}</p>{BAND}</section>
</main>"""
    return page(5, "Court in Motion", "A WebGL padel court with balls flying in arcs behind the name, data readouts and tilting photo cards.", css, body,
                extra_js='\n<script src="/designs/court.js" defer></script>')


# Subpages in every design, so a chosen design follows the visitor (Dinis, 4 Dec 2026: "make sure that you don't lose
# the design ... as I navigated"). Design n's pages link to /designs/n/, /designs/n/plays/ and /designs/n/start/;
# design 1 is also the live site, so /, /plays/ and /start/ are design 1 too.
SUBMETA = {"plays": ("Padel plays, Dima, padel coach", "Three padel plays, animated: serving and moving in, the lob to take the net, and defending off the back glass."),
           "start": ("Start here: Dima, padel coach", "Where to start, for the owner of this site: connecting GitHub, the first change, and asking for more.")}


def localise(html_text, n):
    """Keep design n's internal links inside design n."""
    html_text = html_text.replace('class="name" href="/"', f'class="name" href="/designs/{n}/"')
    html_text = re.sub(r'href="/plays/', f'href="/designs/{n}/plays/', html_text)
    html_text = re.sub(r'href="/start/', f'href="/designs/{n}/start/', html_text)
    return html_text


def sub(n, name, kind, live=False):
    inner = open(f"tools/src/{kind}-main.html").read()
    inner = re.sub(r'data-theme="[^"]*"', f'data-theme="{THEME[n]}"', inner)
    t, d = SUBMETA[kind]
    path = f"/{kind}/" if live else f"/designs/{n}/{kind}/"
    hd = f'<header class="top subtop">\n{FC_HTML}' if live else top(n, name)
    nav = '<nav class="navlinks" aria-label="This site"><a href="/designs/">Designs</a><a href="/plays/">Plays</a><a href="/start/">Start here</a><a href="/agents/">Use with your AI</a></nav>'
    body = (hd + f'\n<div class="subbar wrap"><a class="name" href="/">Dima, padel coach</a>{nav}</div>\n</header>\n'
            + f'<main id="main" class="wrap sub">\n{inner}</main>')
    out = (head(path, t if live else f"{t} (design {n}, {name})", d, index=live) + "<style>\n" + FONTS + min_font(BASECSS + TLCSS) + FC_CSS + min_font(CSSD[n])
           + "</style>\n</head>\n<body>\n" + '<a class="skip" href="#main">Skip to content</a>\n' + body + "\n"
           + (HOME_FOOTER if live else footer()) + "\n</body>\n</html>\n")
    return out if live else localise(out, n)


DESIGNS = [(1, "Night Session", "The floodlit court at night: a full-screen photograph with the name across it, and a wall of photos.", d2),
           (2, "Matchday", "A live TV broadcast: score bug, lower third, scoreboard and a sideways highlights reel.", d1),
           (3, "Club Poster", "A bold club poster: very narrow headlines, very wide labels, numbered prints pinned in a grid.", d3),
           (4, "Cover Story", "A sports magazine: a cover with masthead and cover lines, then an article with photo spreads.", d4),
           (5, "Court in Motion", "A WebGL padel court with balls flying in arcs behind the name, data readouts and tilting cards.", d5)]


def chooser():
    items = "\n".join(f'<li><a href="/designs/{n}/"><img src="/designs/{n}/thumb.webp" width="600" height="700" alt="Screenshot of design {n}, {name}, on a phone" loading="lazy"><span class="dn">{n}. {name}</span><span class="dt">{tag}</span></a></li>' for n, name, tag, _ in DESIGNS)
    css = """
:root{--bg:#f6f7f2;--fg:#101820;--muted:#4a5560;--line:#dfe3da;--card:#fff;--link:#1f5c3d}
@media (prefers-color-scheme:dark){:root{--bg:#0b1118;--fg:#eef1ea;--muted:#a7b0b8;--line:#25303a;--card:#121b24;--link:#9fdcb8}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:18px/1.6 system-ui,-apple-system,Segoe UI,sans-serif}
.skip{position:absolute;left:-999px}.skip:focus{left:1rem;top:1rem}
a{color:var(--link)}main,footer{max-width:76rem;margin:0 auto;padding:3rem 1.25rem}
h1{font-size:clamp(2rem,6vw,3.2rem);line-height:1.1;margin:0 0 1rem}p{color:var(--muted);max-width:46rem}
.grid{list-style:none;margin:2rem 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,17rem),1fr));gap:1.2rem}
.grid a{display:grid;gap:.5rem;align-content:start;color:var(--fg);text-decoration:none;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:.8rem;height:100%}
.grid a:hover,.grid a:focus-visible{outline:3px solid var(--link);outline-offset:2px}
.grid img{width:100%;height:auto;border-radius:8px;background:var(--line)}
.dn{font-weight:800;font-size:1.2rem}.dt{color:var(--muted);font-size:.95rem}
footer{padding-top:0;font-size:.9rem;color:var(--muted)}footer a{display:inline-flex;min-height:44px;align-items:center}
"""
    return (head("/designs/", "Choose a design: Dima, padel coach", "Five completely different designs for Dima's padel coaching site, for Dima to choose from.")
            + "<style>" + css + FC_CSS + "</style>\n</head>\n<body>\n" + f"""<a class="skip" href="#main">Skip to content</a>
<header>{FC_HTML}</header>
<main id="main">
<h1>Choose a design</h1>
<p>Five completely different looks for Dima's site, each built around his photos and his vibora video. The words are the same in all of them; the layout, the type and the mood change. Design 1, Night Session, is what the live site opens with. Dima chooses the one the site keeps, or a mix.</p>
<ul class="grid">
{items}
</ul>
</main>
<footer><a href="/">Back to the live home page</a></footer>
</body>
</html>
""")


for n, name, tag, fn in DESIGNS:
    os.makedirs(f"{ROOT}/designs/{n}", exist_ok=True)
    open(f"{ROOT}/designs/{n}/index.html", "w").write(localise(fn(), n))
    for kind in ("plays", "start"):
        os.makedirs(f"{ROOT}/designs/{n}/{kind}", exist_ok=True)
        open(f"{ROOT}/designs/{n}/{kind}/index.html", "w").write(sub(n, name, kind))
for kind in ("plays", "start"):
    open(f"{ROOT}/{kind}/index.html", "w").write(sub(1, "Night Session", kind, live=True))
open(f"{ROOT}/designs/index.html", "w").write(chooser())
open(f"{ROOT}/index.html", "w").write(d2(home=True))  # the live home page is design 1
print("built", len(DESIGNS), "designs and the chooser")

# The floating five-design picker and the licence line, on these pages and the live ones.
import subprocess
subprocess.run(["python3", "tools/fab.py"], check=True)
