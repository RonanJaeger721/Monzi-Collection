(() => {
  const D = window.MONZI, $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const wa = (text) => `https://wa.me/${D.whatsapp}?text=${encodeURIComponent(text)}`;
  const openWA = (text) => { const a = document.createElement('a'); a.href = wa(text); a.target = '_blank'; a.rel = 'noopener'; document.body.appendChild(a); a.click(); a.remove(); };
  window.MonziWA = { wa, openWA };

  /* ---------- MOTION ---------- */
  const root = document.documentElement;
  /* page curtain: fade in on arrival, fade out before leaving */
  const curtain = $('.curtain');
  const firstVisit = (() => { try { const v = !sessionStorage.getItem('mz'); sessionStorage.setItem('mz', 1); return v; } catch (e) { return false; } })();
  if (curtain) {
    if (firstVisit && !reduce) curtain.classList.add('intro');
    setTimeout(() => root.classList.add('ready'), firstVisit && !reduce ? 1300 : 60);
    addEventListener('pageshow', e => { if (e.persisted) root.classList.remove('leaving'); });
    document.addEventListener('click', e => {
      const a = e.target.closest('a[href]'); if (!a || reduce) return;
      const href = a.getAttribute('href');
      if (a.target === '_blank' || e.metaKey || e.ctrlKey || href.startsWith('#') || href.startsWith('http') || href.startsWith('mailto') || href.startsWith('tel')) return;
      const url = new URL(a.href); if (url.pathname === location.pathname && url.hash) return;
      e.preventDefault(); root.classList.add('leaving'); setTimeout(() => location.href = a.href, 520);
    });
  } else root.classList.add('ready');

  /* smooth scroll (Lenis), native fallback */
  let lenis = null;
  if (!reduce && window.Lenis) {
    lenis = new Lenis({ lerp: 0.085, wheelMultiplier: 0.95 });
    const raf = t => { lenis.raf(t); requestAnimationFrame(raf); }; requestAnimationFrame(raf);
    $$('a[href^="#"], a[href*=".html#"]').forEach(a => a.addEventListener('click', e => {
      const u = new URL(a.href); if (u.pathname !== location.pathname || !u.hash) return;
      const el = document.querySelector(u.hash); if (!el) return;
      e.preventDefault(); lenis.scrollTo(el, { offset: -70, duration: 1.4 });
    }));
  }

  /* header: hides on the way down, returns on the way up */
  const hdr = $('.hdr'); let lastY = scrollY;
  const onScroll = () => {
    if (!hdr) return; const y = scrollY;
    hdr.classList.toggle('solid', y > 40);
    if (y > 300 && y > lastY + 4 && !document.body.classList.contains('menu-open')) hdr.classList.add('hide');
    else if (y < lastY - 4 || y < 300) hdr.classList.remove('hide');
    if (Math.abs(y - lastY) > 4) lastY = y;
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  const burger = $('.burger');
  burger && burger.addEventListener('click', () => {
    const open = document.body.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open); lenis && (open ? lenis.stop() : lenis.start());
  });
  $$('.nav a').forEach(a => a.addEventListener('click', () => { document.body.classList.remove('menu-open'); lenis && lenis.start(); }));
  addEventListener('keydown', e => { if (e.key === 'Escape') { document.body.classList.remove('menu-open'); lenis && lenis.start(); closeLB(); } });

  /* split headings into words for a staggered rise */
  $$('main h2, h1.rv, .split-words').forEach(h => {
    if (h.dataset.split || h.closest('.expr')) return; h.dataset.split = 1; h.classList.add('rv');
    let i = 0;
    const walk = node => [...node.childNodes].forEach(n => {
      if (n.nodeType === 3) {
        const frag = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach(w => {
          if (!w) return; if (/^\s+$/.test(w)) { frag.appendChild(document.createTextNode(w)); return; }
          const o = document.createElement('span'); o.className = 'wd'; const s = document.createElement('span'); s.textContent = w; s.style.setProperty('--i', i++); o.appendChild(s); frag.appendChild(o);
        });
        n.replaceWith(frag);
      } else if (n.nodeType === 1 && n.tagName !== 'BR') walk(n);
    });
    walk(h); h.classList.add('words');
  });

  /* reveal both ways: in when entering, out (up or down) when leaving */
  const io = new IntersectionObserver(es => es.forEach(e => {
    const el = e.target;
    if (e.isIntersecting) { el.classList.add('in'); el.classList.remove('gone-up'); }
    else { el.classList.remove('in'); el.classList.toggle('gone-up', e.boundingClientRect.top < 0); }
  }), { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
  const watch = (scope = document) => $$('.rv,.mask', scope).forEach(el => { if (el.dataset.w) return; el.dataset.w = 1; reduce ? el.classList.add('in') : io.observe(el); });
  watch();

  /* parallax: images drift against the scroll, heroes sink and soften */
  const px = $$('.px img, .mask img, [data-speed]');
  const heroBg = $('.hero .bg'), heroIn = $('.hero .wrap');
  let ticking = false;
  const frame = () => {
    ticking = false; const vh = innerHeight;
    px.forEach(el => {
      const r = el.parentElement.getBoundingClientRect(); if (r.bottom < -100 || r.top > vh + 100) return;
      const sp = +(el.dataset.speed || 0.08); const c = (r.top + r.height / 2 - vh / 2) / vh;
      el.style.transform = `translate3d(0,${(c * sp * 100).toFixed(2)}%,0) scale(1.14)`;
    });
    if (heroBg) { const y = Math.min(scrollY, vh); heroBg.style.transform = `translate3d(0,${y * 0.3}px,0)`; if (heroIn) { heroIn.style.opacity = Math.max(0, 1 - y / (vh * 0.7)); heroIn.style.transform = `translate3d(0,${y * 0.15}px,0)`; } }
  };
  if (!reduce) { addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }, { passive: true }); addEventListener('resize', frame); frame(); }

  /* signature: Stay. Glow. Live. sticky story, deterministic both directions */
  const expr = $('.expr');
  if (expr) {
    const words = $$('.words span', expr), panels = $$('.panel', expr), bars = $$('.prog b', expr);
    let stage = -1;
    const tick = () => {
      if (innerWidth <= 860) return;
      const r = expr.getBoundingClientRect(), total = expr.offsetHeight - innerHeight;
      const p = Math.min(1, Math.max(0, -r.top / total));
      const s = Math.min(2, Math.floor(p * 3));
      bars.forEach((b, i) => b.style.transform = `scaleX(${Math.min(1, Math.max(0, p * 3 - i))})`);
      if (s !== stage) {
        stage = s; expr.dataset.stage = s;
        words.forEach((w, i) => w.classList.toggle('on', i === s));
        panels.forEach((pn, i) => pn.classList.toggle('on', i === s));
      }
    };
    addEventListener('scroll', tick, { passive: true }); addEventListener('resize', tick); tick();
  }

  /* rails */
  $$('[data-rail]').forEach(ctl => {
    const rail = document.getElementById(ctl.dataset.rail);
    $$('button', ctl).forEach(b => b.addEventListener('click', () => rail.scrollBy({ left: (b.dataset.dir === 'next' ? 1 : -1) * rail.clientWidth * .7, behavior: 'smooth' })));
  });

  /* experience menu */
  const xp = $('.xp');
  if (xp) {
    const tabs = $('.xp-tabs', xp), view = $('.xp-view', xp);
    tabs.innerHTML = D.experiences.map((x, i) => `<button role="tab" id="t-${x.id}" aria-selected="${i === 0}" aria-controls="xp-view" data-i="${i}">${x.name}<i>0${i + 1}</i></button>`).join('');
    const show = (i) => {
      const x = D.experiences[i];
      $$('button', tabs).forEach((b, j) => { b.setAttribute('aria-selected', i === j); b.tabIndex = i === j ? 0 : -1; });
      view.innerHTML = `<figure><img src="${x.img}" alt="${x.name} at Monzi Hills"></figure><div><p class="eyebrow">The Experience Menu</p><h3>${x.name}</h3><p class="intro-t">${x.intro}</p><ul>${x.items.map(t => `<li>${t}</li>`).join('')}</ul><a class="btn light" href="#plan" data-occ="${x.name}">Enquire about ${x.name.split(' ')[0]} <span class="ar">→</span></a></div>`;
    };
    tabs.addEventListener('click', e => { const b = e.target.closest('button'); if (b) show(+b.dataset.i); });
    tabs.addEventListener('keydown', e => {
      const bs = $$('button', tabs), cur = bs.findIndex(b => b.getAttribute('aria-selected') === 'true');
      if (['ArrowDown', 'ArrowRight', 'ArrowUp', 'ArrowLeft'].includes(e.key)) {
        e.preventDefault(); const n = (cur + (e.key === 'ArrowDown' || e.key === 'ArrowRight' ? 1 : -1) + bs.length) % bs.length; show(n); bs[n].focus();
      }
    });
    view.addEventListener('click', e => {
      const a = e.target.closest('[data-occ]'); if (!a) return;
      const map = { Weddings: 'Wedding', Accommodation: 'Chalet stay', 'Spa & Wellness': 'Spa day', 'Wellness Retreats': 'Wellness retreat', 'Cave Rock Bar & Lounge': 'Cave Rock evening', 'Signature Dining': 'Signature dining' };
      const inp = $(`#plan input[value="${map[a.dataset.occ]}"]`); if (inp) inp.checked = true;
    });
    show(0);
  }

  /* lightbox */
  const lb = $('.lb'); let gal = [], gi = 0;
  function openLB(list, i) { gal = list; gi = i; $('img', lb).src = gal[gi].src; $('img', lb).alt = gal[gi].alt; lb.classList.add('open'); $('.x', lb).focus(); }
  function closeLB() { lb && lb.classList.remove('open'); }
  if (lb) {
    $$('[data-gallery]').forEach(g => { const imgs = $$('img', g); imgs.forEach((im, i) => { const f = im.closest('figure'); f.tabIndex = 0; f.setAttribute('role', 'button'); f.setAttribute('aria-label', 'Enlarge ' + im.alt); f.addEventListener('click', () => openLB(imgs.map(x => ({ src: x.dataset.full || x.src, alt: x.alt })), i)); f.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); f.click(); } }); }); });
    $('.x', lb).addEventListener('click', closeLB);
    lb.addEventListener('click', e => { if (e.target === lb) closeLB(); });
    $('.nx', lb).addEventListener('click', () => openLB(gal, (gi + 1) % gal.length));
    $('.pv', lb).addEventListener('click', () => openLB(gal, (gi - 1 + gal.length) % gal.length));
    $$('[data-open]').forEach(b => b.addEventListener('click', () => openLB([{ src: b.dataset.open, alt: b.dataset.alt || '' }], 0)));
  }

  /* steppers */
  $$('.stepper').forEach(s => {
    const o = $('output', s), inp = $('input', s), min = +s.dataset.min, max = +s.dataset.max;
    $$('button', s).forEach(b => b.addEventListener('click', () => { const v = Math.min(max, Math.max(min, +inp.value + (+b.dataset.d))); inp.value = v; o.textContent = v; }));
  });

  /* forms → WhatsApp handoff (validated first, never a fake "sent" state) */
  $$('form[data-wa]').forEach(f => {
    f.addEventListener('submit', e => {
      e.preventDefault();
      let ok = true;
      $$('[required]', f).forEach(inp => {
        const err = inp.closest('.fld')?.querySelector('.err');
        const bad = !inp.value.trim() || (inp.type === 'email' && !/^\S+@\S+\.\S+$/.test(inp.value));
        if (err) err.textContent = bad ? (inp.dataset.msg || 'Please fill this in.') : '';
        inp.setAttribute('aria-invalid', bad); if (bad && ok) { inp.focus(); ok = false; }
      });
      const chipReq = $('[data-chips-required]', f);
      if (chipReq && !$('input:checked', chipReq)) { ok = false; const er = $('.err', chipReq.parentElement); if (er) er.textContent = 'Choose at least one option.'; }
      if (!ok) return;
      const lines = [f.dataset.wa];
      $$('[data-label]', f).forEach(el => {
        let v;
        if (el.matches('.chips')) v = $$('input:checked', el).map(i => i.value).join(', ');
        else v = el.tagName === 'SELECT' ? (el.options[el.selectedIndex] || {}).text : el.value;
        if (v && v.trim()) lines.push(`${el.dataset.label}: ${v.trim()}`);
      });
      openWA(lines.join('\n'));
      const note = $('.handoff', f); if (note) { note.innerHTML = 'Your message is ready. If WhatsApp did not open, <a target="_blank" rel="noopener" style="text-decoration:underline;font-weight:600">tap here to open it</a>, then press send.'; $('a', note).href = wa(lines.join('\n')); }
    });
  });
  $$('[data-wa-item]').forEach(b => b.addEventListener('click', () => openWA(b.dataset.waItem)));

  /* botanica filters */
  const prods = $('.prods');
  if (prods) {
    const label = { hair: 'Haircare', skin: 'Skincare', body: 'Body & Wellness' };
    prods.innerHTML = D.botanica.map(p => `<article class="prod rv" data-cat="${p.cat}"><span class="cat">${label[p.cat]}</span><h3>${p.name}</h3><p class="what">${p.for}${p.line ? `<i>${p.line}</i>` : ''}</p><p class="ing">${p.ing.length ? `<b>Key botanicals</b>${p.ing.join(' · ')}` : ''}</p><button type="button" class="tl-link" style="border:0;background-color:transparent;cursor:pointer" data-wa-item="Hello Monzi Botanica, I'd like to know more about the ${p.name}.">Enquire</button></article>`).join('');
    watch(prods);
    $$('[data-wa-item]', prods).forEach(b => b.addEventListener('click', () => openWA(b.dataset.waItem)));
    $$('.filters button').forEach(b => b.addEventListener('click', () => {
      $$('.filters button').forEach(x => x.setAttribute('aria-pressed', x === b));
      $$('.prod', prods).forEach(p => p.classList.toggle('hide', b.dataset.f !== 'all' && p.dataset.cat !== b.dataset.f));
    }));
  }

  /* living catalogue */
  const cat = $('#catalogue');
  if (cat) {
    cat.innerHTML = D.living.map(c => `<div class="coll rv"><div class="coll-h"><h3>${c.col}</h3><i>${c.tag}</i></div><div class="items ${c.items.length === 3 ? 'three' : ''}">${c.items.map(it => `<article class="item"><figure>${it.best ? '<span class="best">Best seller</span>' : ''}<img loading="lazy" src="assets/img/li-${it.img}.webp" alt="${it.name}"></figure><h4>${it.name}</h4><p>${it.d}</p><span class="dim">${it.dim}</span><button type="button" data-wa-item="Hello Monzi Living, I'm interested in ${it.name} (${it.dim}). Please share pricing and availability.">Enquire</button></article>`).join('')}</div></div>`).join('');
    watch(cat);
    $$('[data-wa-item]', cat).forEach(b => b.addEventListener('click', () => openWA(b.dataset.waItem)));
  }


  /* ---------- Monzi Hills packages + booking ---------- */
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const EXP = { weddings: 'Weddings', proposals: 'Proposals', picnics: 'Picnic Experiences', camping: 'Bush Camping', retreats: 'Day Retreats', corporate: 'Corporate Retreats & Events', kickoff: 'Corporate Kick-Off 2027' };
  $$('[data-pkgs]').forEach(box => {
    const key = box.dataset.pkgs, list = (D.hills && D.hills[key]) || [];
    box.innerHTML = list.map((p, i) => `<article class="pkg rv" style="--d:${(i % 3) * 80}ms">
      ${box.dataset.img && p.img ? `<figure><img loading="lazy" src="${esc(p.img)}" alt="${esc(p.name)} at Monzi Hills"></figure>` : ''}
      <div class="pkg-top"><span class="pkg-no">${String(i + 1).padStart(2, '0')}</span>${p.tag ? `<span class="pkg-tag">${esc(p.tag)}</span>` : ''}</div>
      <h3>${esc(p.name)}</h3>
      <p class="pkg-price">${p.price ? esc(p.price) : (key === 'corporate' || key === 'kickoff' ? 'Tailored quote' : 'Price on enquiry')}${p.guests ? `<span>${esc(p.guests)}</span>` : ''}</p>
      <p class="pkg-desc">${esc(p.desc)}</p>
      ${p.inc.length ? `<ul class="pkg-inc">${p.inc.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}
      ${p.up ? `<p class="pkg-up"><b>Optional upgrades</b>${esc(p.up)}</p>` : ''}
      <button type="button" class="btn solid pkg-btn" data-book="${key}" data-pkg="${esc(p.name)}">Enquire &amp; Reserve <span class="ar">→</span></button>
    </article>`).join('');
    watch(box);
  });
  $$('[data-addons]').forEach(box => {
    const list = (D.hills && D.hills.addons && D.hills.addons[box.dataset.addons]) || [];
    box.innerHTML = list.map(([n, v]) => `<div><b>${esc(n)}</b><span>${esc(v)}</span></div>`).join('');
    if (!list.length) box.parentNode.remove();
  });
  $$('[data-gifts]').forEach(box => {
    box.innerHTML = (D.gifts || []).map((g, i) => {
      const msg = encodeURIComponent(`Hello Monzi Botanica, I'd like to order ${g.name}.`);
      return `<article class="gift rv" style="--d:${(i % 2) * 90}ms"><figure>
        <img loading="lazy" src="${esc(g.img)}" alt="${esc(g.name)} gift box by Monzi Botanica"></figure>
        <div class="gift-body"><p class="pkg-no">${esc(g.line)}</p><h3>${esc(g.name)}</h3><p class="pkg-desc">${esc(g.desc)}</p>
        <ul class="pkg-inc">${g.inc.map(x => `<li>${esc(x)}</li>`).join('')}</ul>
        <a class="btn solid" href="https://wa.me/${D.whatsapp}?text=${msg}" target="_blank" rel="noopener">Enquire on WhatsApp <span class="ar">→</span></a></div></article>`;
    }).join('');
    watch(box);
  });
  const dlg = $('#book');
  if (dlg) {
    const f = $('form', dlg), selExp = $('#b-exp', f), selPkg = $('#b-pkg', f);
    selExp.innerHTML = Object.entries(EXP).map(([k, v]) => `<option value="${k}">${v}</option>`).join('');
    const fillPkgs = (k, pick) => { selPkg.innerHTML = (D.hills[k] || []).map(p => `<option${p.name === pick ? ' selected' : ''}>${esc(p.name)}${p.price ? ' · ' + esc(p.price) : ''}</option>`).join('') + '<option>Not sure yet, please advise</option>'; };
    selExp.addEventListener('change', () => fillPkgs(selExp.value));
    const open = (k = 'picnics', pick) => { selExp.value = k; fillPkgs(k, pick); $('.handoff', f).textContent = ''; dlg.showModal(); lenis && lenis.stop(); setTimeout(() => $('#b-date', f).focus(), 50); };
    document.addEventListener('click', e => { const b = e.target.closest('[data-book]'); if (!b) return; e.preventDefault(); open(b.dataset.book || 'picnics', b.dataset.pkg); });
    $$('[data-close]', dlg).forEach(b => b.addEventListener('click', () => dlg.close()));
    dlg.addEventListener('close', () => lenis && lenis.start());
    dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
    const today = new Date(); const pad = n => String(n).padStart(2, '0');
    $('#b-date', f).min = `${today.getFullYear()}-${pad(today.getMonth() + 1)}-${pad(today.getDate())}`;
  }
  /* gallery filter */
  $$('.gfilters button').forEach(b => b.addEventListener('click', () => {
    $$('.gfilters button').forEach(x => x.setAttribute('aria-pressed', x === b));
    $$('.gallery figure').forEach(fg => fg.hidden = b.dataset.g !== 'all' && fg.dataset.g !== b.dataset.g);
  }));

  /* mobile booking button appears after the hero */
  const fab = $('.wa-fab');
  if (fab) { const f = () => fab.classList.toggle('on', scrollY > innerHeight * .6); addEventListener('scroll', f, { passive: true }); f(); }

  /* newsletter */
  $$('.nl').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault(); const i = $('input', f);
    if (!/^\S+@\S+\.\S+$/.test(i.value)) { i.setCustomValidity('Enter a valid email'); i.reportValidity(); i.setCustomValidity(''); return; }
    openWA(`Hello Monzi Collection, please add me to the Monzi community list: ${i.value}`);
  }));

  $$('[data-year]').forEach(y => y.textContent = new Date().getFullYear());
})();
