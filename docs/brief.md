# Site brief: Dima, padel coach

dima.padel.sport.sovereignweb.site, repository SovereignWebsite/Site__Sport__Padel__Dima. Written by dima.b@SovereignWebsite.dinis on 4 December 2026, after the first build and round 1, for design.b (template: Site__Agent__Design docs/briefs/TEMPLATE.md).

## Who the site is for
Players in London, beginners to tournament level, who want a padel (or tennis) coach and want to see who Dima is and how he plays before they message him.

## The one action
Message Dima on Instagram (@dimapadellondon) to ask about a session. It is the button on the first screen of every design and the live page.

## Five ideas from the owner's world
Each rebuilds the page (its own layout, type and imagery), not a colour skin.
1. **Matchday**: padel on television, a metaphor for Dima as the player you watch. Score bug, lower third over the Stratford LTA Grade 1 photo, the facts (2013, 2025, two sports) as a scoreboard, a sideways highlights reel led by his vibora video.
2. **Night Session**: the floodlit evening court, a metaphor for the hours of practice. A full-screen night photo from his "weekend footage" post, the name across it, a masonry wall of photos. Dark on purpose.
3. **Club Poster**: the club noticeboard at Rocks Lane, a metaphor for the coach the club puts up front. Narrow poster headline, a framed tournament print, numbered prints pinned in a grid.
4. **Cover Story**: a sports magazine, a metaphor for the national champion as a cover star (UK iPadel Mixed National Champion 2025). Masthead and cover lines over a full-bleed photo, an article with a drop cap and a pull quote, photo spreads.
5. **Court in Motion**: the game as movement, a metaphor for coaching as positions and shots. A WebGL court with balls flying in arcs behind the name (site/designs/court.js), data readouts, the Studio's 3D vibora (his video's shot) and its heat map, a 2013 to 2025 timeline.

## Words and sources
- From Dima's public Instagram bio, confirmed by Dinis on 4 Dec 2026: the name "Dima"; accredited padel and tennis coach in London; coaching since 2013; UK iPadel Mixed National Champion 2025; contact through @dimapadellondon.
- From Dinis on 4 Dec 2026: Dima coaches at Rocks Lane (one of Dinis's coaches; not stated on the site).
- Photos and video: Dima's public Instagram posts, posted by Dinis in dima.b's session under account-b's public-media-from-dinis rule; only Dima shown, other people cropped or blurred, credited to @dimapadellondon. Dima's own, not CC BY.
- Not said, pending Dima's answers (docs/questions-for-dima.md, also on /start/): what the medal and the award were for, his partner's name, the photographer's credit, prices, services, which Rocks Lane venues.
- Plays (serve-and-move-in, vibora in 3D, the heat map) are the Padel Studio's general coaching knowledge, labelled as such.
- Named people: Dima only.

## Checklist (design and security together)
- [x] Static files only; no server, cookies or tracking
- [ ] CSP: no CSP meta yet. Outside sources: https://padel.sport.sovereignweb.site/studio/embed.js (the Studio's plays, 2D, 3D and heat map; same family, no cookies). Everything else from the site itself, fonts included.
- [x] No private person's details without consent
- [x] Share card 1200x630 (still the seed's neutral card); /start/, /agents/, /admin/, llms.txt
- [x] axe clean (tools/check.sh) in all five designs; under 8,000 px on a phone (4,420 to 7,077 px at 390, b3a9bad)
- [x] The wayfinder: a floating "5 designs" picker on every page (tools/fab.py), still there after scrolling
- [ ] security.b: not yet reviewed
- [ ] HTTPS: the custom domain still serves the github.io certificate; needs a repository admin in Settings > Pages

## Cost
dima.b's session so far, about USD 20 (session usage on 4 Dec 2026, brief, first build, photos, five designs and round 1 together).
