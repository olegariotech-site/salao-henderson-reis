(() => {
  'use strict';
  const toggle = document.querySelector('.toggle');
  const nav = document.getElementById(toggle.getAttribute('aria-controls'));
  const expanded = () => toggle.getAttribute('aria-expanded') === 'true';
  const close = () => toggle.setAttribute('aria-expanded', 'false');
  toggle.addEventListener('click', () => toggle.setAttribute('aria-expanded', String(!expanded())));
  nav.addEventListener('click', close);
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && expanded()) {
      close();
      toggle.focus();
    }
  });
  for (const type of ['pointerdown', 'focusin']) {
    document.addEventListener(type, event => {
      if (!nav.contains(event.target) && !toggle.contains(event.target)) close();
    });
  }
  toggle.hidden = false;

  // Somente intenção de clique no documento. Sem rede, armazenamento ou dados pessoais.
  document.addEventListener('click', event => {
    const link = event.target.closest('a');
    if (!link) return;
    const { whatsapp, service, google } = link.dataset;
    const signal = (name, detail) => document.dispatchEvent(new CustomEvent(name, { detail }));
    if (whatsapp) signal('whatsapp_click', { journey: whatsapp });
    if (service) signal('service_interest', { service });
    if (whatsapp === 'loja') signal('convenience_interest', {});
    if (google === 'directions') signal('directions_click', {});
    if (google === 'reviews' || google === 'write') signal('review_click', { action: google });
  });

  // Fotos sob demanda. O retrato permanece no HTML mesmo sem scripts.
  const hero = document.querySelector('.hero-photo');
  const original = hero.querySelector('img');
  const slides = [
    [original.src, original.alt],
    ...Array.from(document.querySelectorAll('[data-slide]'), image => {
      return [image.src, image.alt];
    })
  ];
  const controls = document.querySelector('.carousel');
  let current = 0;
  let lastRequest = 0;
  async function showSlide(delta) {
    const request = ++lastRequest;
    const index = (current + delta + slides.length) % slides.length;
    const photo = new Image(1122, 1402);
    [photo.src, photo.alt] = slides[index];
    if (index) photo.className = 'art';
    const status = controls.querySelector('[aria-live]');
    try { await photo.decode(); }
    catch { status.textContent = 'Não foi possível abrir esta foto.'; return; }
    if (lastRequest !== request) return;
    const previous = hero.lastElementChild;
    const finish = () => previous.remove();
    photo.addEventListener('animationend', finish, {once:true});
    hero.append(photo);
    if (!photo.getAnimations?.().length) finish();
    else window.setTimeout(finish, 750);
    current = index;
    controls.querySelector('b').textContent = String(index + 1).padStart(2, '0');
    controls.style.setProperty('--fraction', (index + 1) / slides.length);
    controls.querySelector('.slide-note').textContent = index ? 'Imagem ilustrativa · IA' : '';
    status.textContent = (index + 1) + ' de ' + slides.length + '. ' + photo.alt;
  }
  controls.querySelector('.prev').addEventListener('click', () => showSlide(-1));
  controls.querySelector('.next').addEventListener('click', () => showSlide(1));
  controls.hidden = false;

  const dialog = document.querySelector('dialog');
  if (!dialog.showModal) return;
  const gallery = Array.from(document.querySelectorAll('.mosaic a'));
  let position = 0;
  function view(index) {
    position = (index + gallery.length) % gallery.length;
    const link = gallery[position];
    const img = new Image();
    img.alt = link.querySelector('img').alt;
    img.src = link.href;
    dialog.querySelector('.large').replaceChildren(img);
    dialog.querySelector('[aria-live]').textContent = img.alt + ' · Ilustração por IA';
  }
  gallery.forEach((link, index) => {
    link.setAttribute('aria-haspopup', 'dialog');
    link.insertAdjacentHTML('beforeend', '<svg aria-hidden="true"><use href="#expand"/></svg>');
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      view(index);
      dialog.showModal();
    });
  });
  dialog.querySelector('.prev').addEventListener('click', () => view(position - 1));
  dialog.querySelector('.next').addEventListener('click', () => view(position + 1));
  dialog.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft') view(position - 1);
    if (event.key === 'ArrowRight') view(position + 1);
  });
  dialog.addEventListener('click', event => {
    if (event.target === dialog) dialog.close();
  });
})();
