// Scroll reveal: one observer, unobserved after the first reveal.
const revealTargets = document.querySelectorAll('.reveal');
if ('IntersectionObserver' in window) {
  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add('is-visible');
      observer.unobserve(entry.target);
    }
  }, { rootMargin: '0px 0px -10% 0px' });
  revealTargets.forEach((el) => observer.observe(el));
} else {
  revealTargets.forEach((el) => el.classList.add('is-visible'));
}
// Failsafe: if the observer never fires (headless render, odd browser), show the content.
setTimeout(() => revealTargets.forEach((el) => el.classList.add('is-visible')), 1500);

// Dialog: showModal keeps focus trapped and the rest of the page inert.
const dialog = document.getElementById('dialog');
document.getElementById('open-dialog').addEventListener('click', () => dialog.showModal());
dialog.addEventListener('click', (event) => {
  if (event.target === dialog) dialog.close(); // click on the backdrop
});

// Async button: swap to a loading state without changing the button width.
const save = document.getElementById('save');
save.addEventListener('click', async () => {
  const label = save.textContent;
  save.classList.add('is-loading');
  save.setAttribute('aria-busy', 'true');
  save.innerHTML = '<span class="spinner" aria-hidden="true"></span>Saving';
  try {
    await new Promise((resolve) => setTimeout(resolve, 1200));
  } finally {
    save.classList.remove('is-loading');
    save.removeAttribute('aria-busy');
    save.textContent = label;
  }
});

// View transition: use the API when it exists, otherwise swap straight away.
const views = document.getElementById('views');
document.getElementById('switch-view').addEventListener('click', () => {
  const swap = () => {
    const list = views.querySelector('.view-list');
    const grid = views.querySelector('.view-grid');
    const showGrid = !grid.hidden;
    grid.hidden = showGrid;
    list.hidden = !showGrid;
  };
  if (document.startViewTransition && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.startViewTransition(swap);
  } else {
    swap();
  }
});
