/* Esc closes the open menus (the "Sovereign Website" credit and the design picker) and returns focus to their button;
   a tap outside closes them too. No cookies, no storage. By dima.b@SovereignWebsite.dinis. */
(function () {
  const menus = () => document.querySelectorAll('details.fab[open], details.family-credit[open]');
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    menus().forEach((d) => { const inside = d.contains(document.activeElement); d.open = false; if (inside) d.querySelector('summary').focus(); });
  });
  document.addEventListener('click', (e) => { menus().forEach((d) => { if (!d.contains(e.target)) d.open = false; }); });
})();
