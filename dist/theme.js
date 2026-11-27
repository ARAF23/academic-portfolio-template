(() => {
  let saved;
  try {
    saved = localStorage.getItem('portfolio-theme');
  } catch {}
  if (saved === 'dark' || saved === 'light') {
    document.documentElement.dataset.theme = saved;
  }
})();
