/* Every page is useful without JavaScript. JS enhances print, copying and the existing analytics. */
const year = document.getElementById('year');
if (year) year.textContent = new Date().getFullYear();
document.querySelectorAll('.print-button').forEach(button => {
  button.hidden = false;
  button.addEventListener('click', () => window.print());
});
document.querySelectorAll('.copy-email').forEach(button => {
  button.hidden = false;
  button.addEventListener('click', async () => {
    const status = document.querySelector('.copy-status');
    try {
      await navigator.clipboard.writeText(button.dataset.email);
      if (status) status.textContent = 'Email address copied.';
    } catch {
      if (status) status.textContent = 'Could not copy automatically. You can select the email address above.';
    }
  });
});
// Preserve site-level GoatCounter tracking from the existing portfolio.
if (location.protocol === 'https:' && location.hostname === 'rf-faisal.github.io') {
  const script = document.createElement('script');
  script.src = 'https://gc.zgo.at/count.js';
  script.async = true;
  script.dataset.goatcounter = 'https://rf-faisal.goatcounter.com/count';
  script.dataset.goatcounterSettings = JSON.stringify({
    path: '/portfolio',
    title: 'M Rayhan Ferdous Faisal | Portfolio'
  });
  document.head.append(script);
}
