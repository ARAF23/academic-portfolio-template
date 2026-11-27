const toggle = document.querySelector('.navtoggle');
const nav = document.querySelector('nav');
toggle.addEventListener('click', () => {
  const expanded = nav.classList.toggle('open');
  toggle.setAttribute('aria-expanded', String(expanded));
});
const filters = document.querySelectorAll('[data-filter]');
const projects = document.querySelectorAll('[data-category]');
for (const button of filters) {
  button.addEventListener('click', () => {
    for (const filter of filters) filter.setAttribute('aria-pressed', String(filter === button));
    let visible = 0;
    for (const project of projects) {
      project.hidden = button.dataset.filter !== 'All' && button.dataset.filter !== project.dataset.category;
      if (!project.hidden) visible++;
    }
    document.querySelector('[role="status"]').textContent = visible + (visible === 1 ? ' item' : ' items');
  });
}
const counters = document.querySelectorAll('[data-count]');
if (!matchMedia('(prefers-reduced-motion: reduce)').matches && counters.length) {
  let start;
  function animate(time) {
    start ??= time;
    const fraction = Math.min((time - start) / 650, 1);
    for (const counter of counters) counter.textContent = Math.round(Number(counter.dataset.count) * fraction);
    if (fraction < 1) requestAnimationFrame(animate);
  }
  requestAnimationFrame(animate);
}

for (const button of document.querySelectorAll('[data-panel]')) {
  button.addEventListener('click', () => {
    const panel = document.getElementById(button.dataset.panel);
    const opening = panel.hidden;
    for (const control of button.closest('.paper-card').querySelectorAll('[data-panel]')) {
      const selected = opening && control === button;
      document.getElementById(control.dataset.panel).hidden = !selected;
      control.setAttribute('aria-expanded', String(selected));
    }
  });
}

const publicationYear = document.querySelector('#publication-year');
const publicationType = document.querySelector('#publication-type');
if (publicationYear && publicationType) {
  const papers = document.querySelectorAll('.paper-card');
  const publicationCount = document.querySelector('#publication-count');
  function filterPublications() {
    let count = 0;
    for (const paper of papers) {
      const matchesYear = !publicationYear.value || paper.dataset.year === publicationYear.value;
      const matchesType = !publicationType.value || paper.dataset.type === publicationType.value;
      paper.hidden = !matchesYear || !matchesType;
      if (!paper.hidden) count++;
    }
    publicationCount.textContent = count === 0
      ? 'No publications match these filters.'
      : count + (count === 1 ? ' publication' : ' publications');
  }
  publicationYear.addEventListener('change', filterPublications);
  publicationType.addEventListener('change', filterPublications);
  filterPublications();
}

for (const button of document.querySelectorAll('[data-copy-bib]')) {
  button.addEventListener('click', async () => {
    const panel = button.closest('.paper-panel');
    const citation = panel.querySelector('code');
    const status = panel.querySelector('.copy-status');
    try {
      await navigator.clipboard.writeText(citation.textContent);
      status.textContent = 'BibTeX copied.';
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(citation);
      selection?.removeAllRanges();
      selection?.addRange(range);
      status.textContent = 'Copy the selected BibTeX using your device’s copy command.';
    }
  });
}

const themeToggle = document.querySelector('.theme-toggle');
const systemTheme = matchMedia('(prefers-color-scheme: dark)');
const root = document.documentElement;

function currentTheme() {
  return root.dataset.theme || (systemTheme.matches ? 'dark' : 'light');
}

function updateThemeToggle() {
  const dark = currentTheme() === 'dark';
  themeToggle.setAttribute('aria-pressed', String(dark));
  themeToggle.querySelector('span').textContent = dark ? '☀' : '☾';
  themeToggle.title = dark ? 'Switch to light mode' : 'Switch to dark mode';
}

if (themeToggle) {
  updateThemeToggle();
  themeToggle.hidden = false;
  themeToggle.addEventListener('click', () => {
    const next = currentTheme() === 'dark' ? 'light' : 'dark';
    root.dataset.theme = next;
    try {
      localStorage.setItem('portfolio-theme', next);
    } catch {}
    updateThemeToggle();
  });
  systemTheme.addEventListener('change', updateThemeToggle);
}

const contactForm = document.querySelector('.contact-form');
if (contactForm) {
  contactForm.querySelector('button').disabled = false;
  contactForm.addEventListener('submit', (event) => {
    event.preventDefault();
    const fields = new FormData(contactForm);
    const name = fields.get('name').trim();
    const replyTo = fields.get('email').trim();
    const message = fields.get('message').trim();
    const subject = encodeURIComponent('Portfolio inquiry from ' + name);
    const body = encodeURIComponent('Name: ' + name + '\r\nEmail: ' + replyTo + '\r\n\r\n' + message);
    window.location.href = contactForm.dataset.recipient + '?subject=' + subject + '&body=' + body;
  });
}
