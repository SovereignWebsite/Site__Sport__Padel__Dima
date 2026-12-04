// The floating "Choose a design" button never covers a control, a link, a court, a video or a focused element
// (design.b rounds 2 to 4). On wide screens, when anything would sit under the full button, it shrinks to a slim tab
// on the right edge, and the tab climbs the edge to the nearest clear place. It is never hidden. Phones keep the
// sticky bar at the top, which sits in the flow and covers nothing. No cookies, no storage.
// After the fix on Richard's site (cl-8.padel.richard-keeper, 6d2bc7d); by cl-8.padel.dima@dinis.
(() => {
  const fab = document.querySelector('details.fab');
  if (!fab || fab.classList.contains('fab-bar')) return; // a design's sticky bar: nothing floats
  const btn = fab.querySelector('summary');
  const phone = matchMedia('(max-width: 47.99rem)');
  const busy = 'a,button,input,select,textarea,label,summary,canvas,video,iframe,[data-padel-play],[tabindex]:not([tabindex="-1"])';
  const GAP = 4;
  const hits = (r, els) => els.some((el) => [...el.getClientRects()].some((e) => e.width && e.height
    && e.left < r.right + GAP && e.right > r.left - GAP && e.top < r.bottom + GAP && e.bottom > r.top - GAP));
  let queued = false;
  const check = () => {
    queued = false;
    fab.classList.remove('fab-away'); fab.style.removeProperty('--fab-b');
    if (fab.open || phone.matches) return;
    const els = [...document.querySelectorAll(busy)].filter((el) => !fab.contains(el) && !el.closest('.fab'));
    if (!hits(btn.getBoundingClientRect(), els)) return;
    fab.classList.add('fab-away');
    const base = 12, top = 72;
    for (let b = base; b <= innerHeight - top - 52; b += 28) {
      fab.style.setProperty('--fab-b', b + 'px');
      if (!hits(btn.getBoundingClientRect(), els)) return;
    }
    fab.style.setProperty('--fab-b', base + 'px');
  };
  const ask = () => { if (!queued) { queued = true; requestAnimationFrame(check); } };
  addEventListener('scroll', ask, { passive: true });
  addEventListener('resize', ask);
  fab.addEventListener('toggle', ask);
  document.addEventListener('focusin', (e) => { if (!fab.contains(e.target)) ask(); });
  if ('ResizeObserver' in window) new ResizeObserver(ask).observe(document.body);
  setTimeout(ask, 300);
})();
