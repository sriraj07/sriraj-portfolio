/* Sriraj Rajkumar — portfolio interactions (no dependencies) */
(() => {
  const root = document.documentElement;
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  const lerp = (a, b, t) => a + (b - a) * t;

  /* ---------- page entrance ---------- */
  requestAnimationFrame(() => requestAnimationFrame(() => root.classList.add('loaded')));

  /* ---------- nav: visible near the top, hidden once you scroll down ---------- */
  const nav = document.querySelector('.nav');
  if (nav) {
    const onScroll = () => {
      if (root.classList.contains('menu-open')) return;
      nav.classList.toggle('is-hidden', window.scrollY > 120);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------- phone menu ---------- */
  const burger = document.querySelector('.burger');
  if (burger) {
    const setOpen = open => {
      root.classList.toggle('menu-open', open);
      burger.setAttribute('aria-expanded', String(open));
      burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      if (open) nav.classList.remove('is-hidden');
    };
    burger.addEventListener('click', () => setOpen(!root.classList.contains('menu-open')));
    document.querySelectorAll('.menu a').forEach(a => a.addEventListener('click', () => setOpen(false)));
    document.addEventListener('keydown', e => { if (e.key === 'Escape') setOpen(false); });
    window.matchMedia('(min-width: 810px)').addEventListener('change', e => { if (e.matches) setOpen(false); });
  }

  /* ---------- appear on scroll ---------- */
  const io = new IntersectionObserver(entries => {
    entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
  document.querySelectorAll('[data-appear], .card__media').forEach(el => io.observe(el));

  /* ---------- intro: letters brighten as you scroll ---------- */
  document.querySelectorAll('.reveal-text').forEach(el => {
    const text = el.textContent.trim();
    el.setAttribute('aria-label', text);
    el.textContent = '';
    const chars = [];
    text.split(' ').forEach((word, wi, words) => {
      const w = document.createElement('span');
      w.className = 'w';
      w.setAttribute('aria-hidden', 'true');
      [...word].forEach(ch => { const c = document.createElement('span'); c.className = 'c'; c.textContent = ch; w.appendChild(c); chars.push(c); });
      el.appendChild(w);
      if (wi < words.length - 1) el.appendChild(document.createTextNode(' '));
    });
    if (reduce) { chars.forEach(c => (c.style.opacity = 1)); return; }
    let ticking = false;
    const update = () => {
      ticking = false;
      const r = el.getBoundingClientRect();
      const vh = window.innerHeight;
      // progress 0 when the block's top hits 85% of the viewport, 1 when its bottom reaches 45%
      const start = vh * 0.85, end = vh * 0.45;
      const p = Math.min(1, Math.max(0, (start - r.top) / (start - end + r.height)));
      const lit = p * chars.length * 1.15;
      chars.forEach((c, i) => { c.style.opacity = Math.min(1, Math.max(0.2, 0.2 + (lit - i) * 0.25)); });
    };
    const req = () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
    window.addEventListener('scroll', req, { passive: true });
    window.addEventListener('resize', req);
    update();
  });

  /* ---------- what I do: accordion + cursor-following image ---------- */
  const services = document.querySelector('.services');
  if (services) {
    const items = [...services.querySelectorAll('.svc')];
    items.forEach(item => {
      const btn = item.querySelector('.svc__btn');
      btn.addEventListener('click', () => {
        const open = !item.classList.contains('is-open');
        items.forEach(o => { o.classList.remove('is-open'); o.querySelector('.svc__btn').setAttribute('aria-expanded', 'false'); });
        item.classList.toggle('is-open', open);
        btn.setAttribute('aria-expanded', String(open));
      });
    });

    const ci = document.querySelector('.cursor-img');
    if (ci && finePointer && !reduce) {
      const track = ci.querySelector('.cursor-img__track');
      let x = 0, y = 0, tx = 0, ty = 0, raf = 0, active = false;
      const loop = () => {
        x = lerp(x, tx, 0.16); y = lerp(y, ty, 0.16);
        ci.style.transform = `translate3d(${x + 24}px, ${y - 102}px, 0)`;
        raf = (active || Math.abs(x - tx) > 0.5 || Math.abs(y - ty) > 0.5) ? requestAnimationFrame(loop) : 0;
      };
      services.addEventListener('pointermove', e => {
        tx = e.clientX; ty = e.clientY;
        if (!active) { active = true; if (!ci.classList.contains('is-on')) { x = tx; y = ty; } ci.classList.add('is-on'); }
        if (!raf) raf = requestAnimationFrame(loop);
      });
      items.forEach((item, i) => item.addEventListener('pointerenter', () => { track.style.transform = `translateY(${-213 * i}px)`; }));
      services.addEventListener('pointerleave', () => { active = false; ci.classList.remove('is-on'); });
    }
  }

  /* ---------- CTA: "Get in touch" pill follows the cursor ---------- */
  const cta = document.querySelector('.cta');
  const pill = document.querySelector('.pill');
  if (cta && pill && finePointer && !reduce) {
    let x = 0, y = 0, tx = 0, ty = 0, raf = 0, active = false;
    const loop = () => {
      x = lerp(x, tx, 0.2); y = lerp(y, ty, 0.2);
      pill.style.transform = `translate3d(${x - pill.offsetWidth / 2}px, ${y - pill.offsetHeight / 2}px, 0)`;
      raf = (active || Math.abs(x - tx) > 0.5 || Math.abs(y - ty) > 0.5) ? requestAnimationFrame(loop) : 0;
    };
    cta.addEventListener('pointermove', e => {
      tx = e.clientX; ty = e.clientY;
      if (!active) { active = true; if (!pill.classList.contains('is-on')) { x = tx; y = ty; } pill.classList.add('is-on'); }
      if (!raf) raf = requestAnimationFrame(loop);
    });
    cta.addEventListener('pointerleave', () => { active = false; pill.classList.remove('is-on'); });
  } else if (cta) {
    cta.style.cursor = 'pointer';
  }

  /* ---------- stats: count up when visible ---------- */
  const counters = document.querySelectorAll('[data-count]');
  const cio = new IntersectionObserver(entries => {
    entries.forEach(en => {
      if (!en.isIntersecting) return;
      cio.unobserve(en.target);
      const el = en.target, end = parseFloat(el.dataset.count), pre = el.dataset.prefix || '', suf = el.dataset.suffix || '';
      if (reduce) { el.textContent = pre + end + suf; return; }
      const t0 = performance.now(), dur = 1400;
      const step = now => {
        const t = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - t, 3);
        el.textContent = pre + Math.round(end * e) + suf;
        if (t < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    });
  }, { threshold: 0.4 });
  counters.forEach(c => cio.observe(c));

  /* ---------- contact form → opens the visitor's email app ---------- */
  const form = document.querySelector('.form');
  if (form) {
    form.addEventListener('submit', e => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      const d = new FormData(form);
      const subject = `Portfolio enquiry — ${d.get('type')} — ${d.get('name')}`;
      const body = `${d.get('message')}\n\n— ${d.get('name')}\n${d.get('email')}`;
      window.location.href = `mailto:${form.dataset.to}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      const note = form.querySelector('.form__note');
      if (note) note.textContent = 'Opening your email app… or write to ' + form.dataset.to;
    });
  }
})();
