(() => {
  'use strict';
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const dust = document.querySelector('.dust');
  const progress = document.querySelector('.progress');
  const clear = () => dust.replaceChildren();
  if (!reduced.matches && !document.hidden) {
    const count = matchMedia('(max-width:940px)').matches ? 16 : 32;
    const random = (min, max) => min + Math.random() * (max - min);
    const fragment = document.createDocumentFragment();
    for (let i = 0; i < count; i++) {
      const grain = document.createElement('i');
      const side = i % 2 ? 16 : 65;
      grain.style.left = random(side, side + 19) + '%';
      grain.style.top = random(23, 91) + '%';
      for (const [name, value] of Object.entries({
        size: random(1, 2.7) + 'px', duration: random(1350, 2780) + 'ms',
        delay: random(390, 850) + 'ms', dx: random(-15, 15) + 'px',
        dy: random(-54, -25) + 'px', alpha: random(.56, .96)
      })) grain.style.setProperty('--' + name, value);
      fragment.append(grain);
    }
    dust.append(fragment);
    setTimeout(clear, 3890);
    document.addEventListener('visibilitychange', () => { if (document.hidden) clear(); });
    reduced.addEventListener?.('change', clear);
    if ('IntersectionObserver' in window) {
      const counter = document.querySelector('[data-years]');
      if (counter) {
        const years = Number(counter.dataset.years);
        const label = counter.querySelector('b');
        const watch = new IntersectionObserver(entries => {
          if (!entries.some(entry => entry.isIntersecting)) return;
          watch.disconnect();
          if (reduced.matches || document.hidden) return;
          const start = performance.now();
          function tick(now) {
            const done = reduced.matches || document.hidden;
            const part = done ? 1 : Math.min(1, Math.max(0, (now - start) / 900));
            label.textContent = Math.round(years * (1 - (1 - part) ** 3));
            if (part < 1) requestAnimationFrame(tick);
          }
          requestAnimationFrame(tick);
        });
        watch.observe(counter);
      }
      const observer = new IntersectionObserver(entries => {
        for (const { target, isIntersecting } of entries) {
          if (isIntersecting) {
            target.classList.add('enter');
            observer.unobserve(target);
          }
        }
      }, { rootMargin: '0px 0px -4% 0px' });
      document.querySelectorAll('[data-reveal]').forEach(item => observer.observe(item));
    }
  }
  if (!CSS.supports('animation-timeline: scroll()')) {
    const update = () => {
      const extent = document.documentElement.scrollHeight - innerHeight;
      progress.style.transform = 'scaleX(' + Math.min(1, Math.max(0, scrollY / extent || 0)) + ')';
    };
    addEventListener('scroll', update, {passive:true});
    addEventListener('resize', update);
    document.querySelector('.filters')?.addEventListener('click', update);
    update();
  }
})();
