// Assembly pages: the step list of the bar under the menu shows the step you are reading and jumps to another one.
(function () {
  const bar = document.querySelector('.nl-steps');
  if (!bar) return;
  const head = document.querySelector('.md-header');
  const setTop = () => document.documentElement.style.setProperty('--nl-head', head.offsetHeight + 'px');
  setTop();
  window.addEventListener('resize', setTop);
  const row = bar.querySelector('.nl-steps__chapters'), active = row.querySelector('.nl-active');
  if (active) row.scrollLeft = active.offsetLeft - (row.clientWidth - active.offsetWidth) / 2;     // on a phone the pills scroll sideways
  const steps = [...document.querySelectorAll('.md-content h2[id]')];
  if (!steps.length) return;
  const label = bar.querySelector('.nl-steps__step'), select = label.querySelector('select');
  for (const h of steps) select.add(new Option(h.textContent.replace(/¶$/, '').trim(), h.id));
  label.hidden = false;
  select.addEventListener('change', () => { location.hash = select.value; });
  const current = () => {
    const line = Math.max(head.offsetHeight + bar.offsetHeight + 60, window.innerHeight * 0.4);
    let i = 0;
    steps.forEach((h, k) => { if (h.getBoundingClientRect().top <= line) i = k; });
    select.selectedIndex = i;
  };
  document.addEventListener('scroll', current, { passive: true });
  window.addEventListener('hashchange', current);
  current();
})();
