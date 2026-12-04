# The five-design picker and the licence line, on every page of Dima's site that we write.
# Dinis, 4 Dec 2026 (via b.padel.studio): "the fab design should always be visible ... we want to show 5 designs to
# allow them to think, oh, I can mix and match", and "everything we do is CC by 4" (Dima's own photos stay his).
# A floating button (bottom right) on wide screens, a sticky bar at the top on phones (design.b round 2: never over a
# control), opens a panel of the five designs. details/summary; /assets/menus.js adds Esc and tap-outside to close.
# Idempotent: it replaces what sits between its markers. Run after tools/designs.py:  python3 tools/fab.py
# By dima.b@SovereignWebsite.dinis. site/assets/fab.js (cl-8.padel.dima@dinis) moves the wide-screen button off any control.
import re

PAGES = ["site/index.html", "site/plays/index.html", "site/start/index.html", "site/designs/index.html"] + \
        [f"site/designs/{n}/{k}index.html" for n in range(1, 6) for k in ("", "plays/", "start/")]
NAMES = ["Night Session", "Matchday", "Club Poster", "Cover Story", "Court in Motion"]

CSS = """/* fab:start */
.fab{position:fixed;right:max(12px,env(safe-area-inset-right));bottom:max(12px,env(safe-area-inset-bottom));z-index:70;font:600 15px/1.3 system-ui,-apple-system,Segoe UI,sans-serif}
.fab summary{list-style:none;cursor:pointer;display:inline-flex;align-items:center;gap:.5rem;min-height:48px;padding:.5rem 1.1rem;border-radius:999px;background:#101820;color:#fff;border:2px solid #d4f53c;box-shadow:0 8px 24px rgba(0,0,0,.35)}
.fab summary::-webkit-details-marker{display:none}
.fab summary::before{content:"";width:16px;height:16px;background:conic-gradient(#d4f53c 0 25%,#fff 0 50%,#d4f53c 0 75%,#fff 0);border-radius:3px}
.fab summary:hover,.fab summary:focus-visible{background:#1f2d3d}
.fab .fab-panel{position:absolute;right:0;bottom:calc(100% + 10px);width:min(34rem,calc(100vw - 24px));max-height:min(70vh,36rem);overflow:auto;padding:14px;background:#101820;color:#fff;border-radius:16px;border:1px solid #2c3a4a;box-shadow:0 18px 48px rgba(0,0,0,.45)}
.fab .fab-panel p{margin:0 0 10px;font-weight:400;color:#c9d3de}
.fab .fab-panel a{color:#fff}
.fab ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(8.5rem,1fr));gap:10px}
.fab li a{display:block;padding:6px;border-radius:10px;border:1px solid #2c3a4a;text-decoration:none;background:#16222f;height:100%}
.fab li a:hover,.fab li a:focus-visible{outline:2px solid #d4f53c;outline-offset:1px}
.fab li a[aria-current=page]{border:2px solid #d4f53c}
.fab img{display:block;width:100%;height:auto;border-radius:6px;margin-bottom:6px;background:#2c3a4a}
.fab .fab-n{display:block;font-size:14px}
.fab .fab-all{display:flex;flex-wrap:wrap;gap:0 1rem;margin-top:10px}.fab .fab-all a{display:inline-flex;align-items:center;min-height:44px}
@media print{.fab{display:none}}
.fab.fab-away{right:0;bottom:var(--fab-b,12px)}
.fab.fab-away summary{width:1.25rem;padding:0;gap:0;justify-content:center;min-height:52px;border-radius:10px 0 0 10px;border-right:0}
.fab.fab-away summary::before{width:10px;height:10px}
.fab.fab-away .fl{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
body{padding-bottom:84px}
@media (max-width:47.99rem){
.fab{position:sticky;top:0;left:0;right:auto;bottom:auto;width:100%}
.fab summary{width:100%;justify-content:center;border-radius:0;border:0;border-bottom:2px solid #d4f53c;min-height:44px;box-shadow:none}
.fab .fab-panel{top:100%;bottom:auto;left:8px;right:8px;width:auto;max-height:calc(100svh - 60px)}
.fab ul{grid-template-columns:repeat(2,minmax(0,1fr))}
.fab img{aspect-ratio:4/3;object-fit:cover;object-position:top}
body{padding-bottom:0}}
video:focus,video:focus-visible{outline:4px solid #d4f53c;outline-offset:-4px}
figure:has(video:focus-visible),figure:has(video:focus){outline:3px solid #101820;box-shadow:0 0 0 6px #d4f53c;outline-offset:2px}
a:focus-visible,summary:focus-visible,button:focus-visible,video:focus-visible,[tabindex]:focus-visible{outline:3px solid #101820;box-shadow:0 0 0 6px #d4f53c;outline-offset:2px}
.sws-top a{display:inline-flex;align-items:center;min-height:24px;min-width:24px}
header.top{position:relative}:root{--family-top:.55rem}
.licence{margin-top:.6rem}
/* the picker in a design's sticky bar (design.b round 4): no floating button there */
.fab.fab-bar{position:static;width:auto;font-size:15px}
.fab.fab-bar summary{width:auto;min-height:40px;padding:.3rem .8rem;border-radius:999px;border:2px solid currentColor;background:transparent;color:inherit;box-shadow:none;justify-content:flex-start;text-align:left;font-weight:400}
.fab.fab-bar summary::before{display:none}
.fab.fab-bar summary::after{content:"";flex:none;width:.45rem;height:.45rem;border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(45deg) translateY(-2px);margin-left:.2rem}
.fab.fab-bar summary:hover,.fab.fab-bar summary:focus-visible,.fab.fab-bar[open] summary{background:rgba(127,127,127,.18)}
.fab.fab-bar .fab-panel{top:100%;bottom:auto;left:8px;right:auto;width:min(34rem,calc(100vw - 16px))}
body:has(.fab-bar){padding-bottom:0}
html:has(.fab-bar){scroll-padding-top:6rem}
.skip:focus{z-index:90!important}
@media (max-width:47.99rem){html:has(.fab){scroll-padding-top:6rem}}
@media (max-width:47.99rem){.fab.fab-bar .fab-panel{left:8px;right:8px;width:auto}.fab.fab-bar .fw{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}
/* fab:end */
"""


def html_for(page):
    here = page.replace("site", "", 1).replace("index.html", "")
    m = re.match(r"/designs/\d/(.*)", here)
    kind = m.group(1) if m else ("" if here in ("/", "/designs/") else here.strip("/") + "/")
    items = []
    for i, name in enumerate(NAMES, 1):
        cur = ' aria-current="page"' if here == f"/designs/{i}/{kind}" else ""
        items.append(f'<li><a href="/designs/{i}/{kind}"{cur}><img src="/designs/{i}/thumb.webp" width="600" height="700" alt="" loading="lazy"><span class="fab-n">{i}. {name}</span></a></li>')
    live = ' aria-current="page"' if here == "/" else ""
    m = re.search(r'<div class="dnote" data-n="(\d)" data-name="([^"]+)">', open(page).read())
    if m:  # a design page: the picker is its sticky bar's button
        return f"""<!-- fab:start --><details class="fab fab-bar">
<summary><span><span class="fw">Design </span>{m.group(1)} of 5: <strong>{m.group(2)}</strong><span class="vh">. Choose a design</span></span></summary>
<div class="fab-panel">
<p>Five looks for this site. Open one, then mix and match: Dima chooses what the site keeps.</p>
<ul>{''.join(items)}</ul>
<p class="fab-all"><a href="/designs/">Compare all five, side by side</a><a href="/{kind}"{live}>The live site</a></p>\n<script src="/assets/menus.js" defer></script>
</div>
</details><!-- fab:end -->"""
    return f"""<!-- fab:start -->
<details class="fab">
<summary><span class="fl">Choose a design</span></summary>
<div class="fab-panel">
<p>Five looks for this site. Open one, then mix and match: Dima chooses what the site keeps.</p>
<ul>{''.join(items)}</ul>
<p class="fab-all"><a href="/designs/">All five, side by side</a><a href="/{kind}"{live}>The live site</a></p>\n<script src="/assets/menus.js" defer></script><script src="/assets/fab.js" defer></script>
</div>
</details>
<!-- fab:end -->
"""


LIC = """<!-- licence:start --><p class="licence">Our words, designs and code on this site are shared under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. The photos and video of Dima are his own and are not covered by that licence: ask him before you reuse them.</p><!-- licence:end -->"""

for p in PAGES:
    s = open(p).read()
    s = re.sub(r"/\* fab:start \*/.*?/\* fab:end \*/\n", "", s, flags=re.S)
    s = s.replace("</style>", CSS + "</style>", 1)
    s = re.sub(r"<!-- fab:start -->.*?<!-- fab:end -->\n?", "", s, flags=re.S)
    if "<!-- fab:slot -->" in s: s = s.replace("<!-- fab:slot -->", "<!-- fab:slot -->" + html_for(p), 1)
    else: s = s.replace('<a class="skip" href="#main">Skip to content</a>\n', '<a class="skip" href="#main">Skip to content</a>\n' + html_for(p), 1)
    s = re.sub(r"<!-- licence:start -->.*?<!-- licence:end -->\n", "", s, flags=re.S)
    s = s.replace("</footer>", LIC + "\n</footer>", 1)
    open(p, "w").write(s)
print("picker and licence on", len(PAGES), "pages")
