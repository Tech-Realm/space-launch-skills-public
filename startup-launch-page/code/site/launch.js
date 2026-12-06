// Launch page: film sound toggle (starts muted for autoplay), pause film under reduced motion, copy install command.
(() => {
  const v = document.getElementById('launch-film');
  const s = document.getElementById('sound');
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { v.removeAttribute('autoplay'); v.pause(); }
  s.addEventListener('click', () => {
    v.muted = !v.muted;
    if (!v.muted) { v.currentTime = 0; const p = v.play(); if (p && p.catch) p.catch(() => {}); }
    s.setAttribute('aria-pressed', String(!v.muted));
    s.textContent = v.muted ? 'Play with sound' : 'Mute';
  });
  const btn = document.getElementById('copy');
  const out = document.getElementById('copy-status');
  btn.addEventListener('click', async () => {
    const text = document.getElementById(btn.dataset.target).textContent;
    try { await navigator.clipboard.writeText(text); out.textContent = 'Copied. Paste it in your terminal.'; }
    catch { out.textContent = 'Select the line above and copy it.'; }
    btn.textContent = 'Copied';
  });
})();
