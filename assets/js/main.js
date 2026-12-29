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

const menu = document.querySelector('.menu');
const sections = document.getElementById('sections');
if (menu && sections) {
  menu.hidden = false;
  const showMenu = open => {
    menu.setAttribute('aria-expanded', String(open));
    menu.textContent = open ? 'Close' : 'Menu';
    sections.classList.toggle('open', open);
  };
  menu.addEventListener('click', () => showMenu(!sections.classList.contains('open')));
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && sections.classList.contains('open')) {
      showMenu(false);
      menu.focus();
    }
  });
  document.addEventListener('click', e => {
    if (!menu.contains(e.target)) showMenu(false);
  });
}
const album = document.querySelector('.album');
if (album) {
  const choices = album.querySelector('.proofs');
  const display = album.querySelector('.album-main');
  choices.hidden = false;
  for (const button of choices.querySelectorAll('button')) {
    button.addEventListener('click', () => {
      choices.querySelector('[aria-pressed=true]').setAttribute('aria-pressed','false');
      button.setAttribute('aria-pressed','true');
      display.src = button.querySelector('img').src;
      display.alt = button.dataset.alt;
      display.classList.toggle('group-shot', !button.matches(':first-child'));
      album.querySelector('figcaption').textContent = button.dataset.caption;
    });
  }
}
const safetyDemo = document.querySelector('.safety-demo');
if (safetyDemo) {
  const play = safetyDemo.querySelector('.replay-safety');
  const status = safetyDemo.querySelector('.safety-status');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  let done;
  play.hidden = false;
  play.addEventListener('click', () => {
    clearTimeout(done);
    safetyDemo.classList.remove('is-playing');
    if (!reducedMotion.matches) {
      void safetyDemo.offsetWidth; // Restart the animation on replay.
      safetyDemo.classList.add('is-playing');
      status.textContent = 'Robots approaching the hazards.';
    }
    const finish = () => {
      play.textContent = 'Replay demonstration';
      status.textContent = 'The robots have stopped safely before the obstacle and stair edge.';
    };
    if (reducedMotion.matches) finish();
    else done = setTimeout(finish, 2700);
  });
}
const form = document.querySelector('#contact-form');
if (form) {
  form.hidden = false;
  form.addEventListener('submit', e => {
    e.preventDefault();
    const values = new FormData(form);
    const address = document.querySelector('.email-large').href;
    const subject = encodeURIComponent('Portfolio enquiry from ' + values.get('name'));
    const body = encodeURIComponent(values.get('message') + '\n\nReply to: ' + values.get('email'));
    window.location.href = address + '?subject=' + subject + '&body=' + body;
  });
}
