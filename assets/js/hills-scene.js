/* Monzi hills at dusk: an illustrated, code-drawn hero scene (no photos). */
(() => {
  const cv = document.querySelector('canvas.scene'); if (!cv) return;
  const ctx = cv.getContext('2d');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let W = 0, H = 0, dpr = 1, layers = [], stars = [], flies = [], birds = [];
  let mx = 0, tmx = 0, sy = 0, visible = true;
  // seeded random so the landscape is the same on every visit
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

  const LAYERS = [
    { base: .60, amp: .050, col: '#8C8452', haze: .55, speed: .010 },
    { base: .66, amp: .060, col: '#6A6A3C', haze: .35, speed: .022 },
    { base: .73, amp: .055, col: '#4E5330', haze: .18, speed: .040, tree: true },
    { base: .82, amp: .045, col: '#363B22', haze: .06, speed: .065 },
    { base: .92, amp: .035, col: '#22261A', haze: 0, speed: .095 }
  ];

  function ridge(L, x) { // smooth layered sines per layer
    let y = 0; for (const w of L.waves) y += Math.sin(x * w.f + w.p) * w.a;
    return H * L.base + y * H * L.amp;
  }
  function build() {
    dpr = Math.min(2, window.devicePixelRatio || 1);
    W = cv.clientWidth; H = cv.clientHeight;
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    seed = 7;
    layers = LAYERS.map(L => ({ ...L, waves: [1, 2.3, 5.1].map((m, i) => ({ f: (m * 2.2 + rnd()) / W, p: rnd() * 6.28, a: [1, .45, .18][i] })) }));
    stars = Array.from({ length: 70 }, () => ({ x: rnd() * W, y: rnd() * H * .42, r: rnd() * 1.1 + .3, p: rnd() * 6.28 }));
    flies = Array.from({ length: Math.round(W / 40) }, () => ({ x: rnd() * W, y: H * (.72 + rnd() * .26), p: rnd() * 6.28, s: .3 + rnd() * .7 }));
    birds = Array.from({ length: 4 }, (_, i) => ({ x: -100 - i * 260 - rnd() * 200, y: H * (.18 + rnd() * .14), s: 14 + rnd() * 10, v: .25 + rnd() * .2 }));
  }

  function tree(x, y, s, t) { // minimal acacia, matching the Collection mark
    ctx.save(); ctx.translate(x, y); ctx.fillStyle = ctx.strokeStyle = '#2E3220';
    ctx.lineWidth = s * .045; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(-s * .03, 0); ctx.quadraticCurveTo(s * .02, -s * .45, s * .05, -s * .78); ctx.lineTo(s * .09, -s * .78); ctx.quadraticCurveTo(s * .07, -s * .4, s * .05, 0); ctx.fill();
    ctx.rotate(Math.sin(t * .0006) * .012);
    const br = [[-.55, -1.02], [-.28, -1.12], [.07, -1.18], [.42, -1.12], [.68, -.98]];
    br.forEach(([bx, by]) => { ctx.beginPath(); ctx.moveTo(s * .07, -s * .76); ctx.quadraticCurveTo(s * (bx * .5 + .05), -s * .86, s * bx, s * by); ctx.stroke(); });
    const tufts = [[-.55, -1.05, .26], [-.27, -1.16, .3], [.07, -1.22, .32], [.42, -1.16, .3], [.68, -1.01, .24]];
    tufts.forEach(([tx, ty, w]) => { ctx.beginPath(); ctx.ellipse(s * tx, s * ty, s * w, s * .075, 0, Math.PI, 0); ctx.ellipse(s * tx, s * ty, s * w, s * .03, 0, 0, Math.PI); ctx.fill(); });
    ctx.restore();
  }

  function frame(t) {
    mx += (tmx - mx) * .04;
    // sky
    const g = ctx.createLinearGradient(0, 0, 0, H);
    g.addColorStop(0, '#1C2113'); g.addColorStop(.38, '#3A4026'); g.addColorStop(.58, '#9C8A4E'); g.addColorStop(.7, '#E3C487'); g.addColorStop(1, '#E3C487');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    // stars
    stars.forEach(s => { ctx.globalAlpha = .25 + .35 * (.5 + .5 * Math.sin(t * .0012 + s.p)); ctx.fillStyle = '#FAF6EE'; ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, 6.28); ctx.fill(); });
    ctx.globalAlpha = 1;
    // sun + glow
    const sx = W * (W < 700 ? .5 : .62) - mx * 6, sun = H * (.585 + Math.sin(t * .00008) * .006);
    const glow = ctx.createRadialGradient(sx, sun, 0, sx, sun, Math.max(W, H) * .55);
    glow.addColorStop(0, 'rgba(255,232,180,.75)'); glow.addColorStop(.12, 'rgba(240,200,130,.35)'); glow.addColorStop(1, 'rgba(240,200,130,0)');
    ctx.fillStyle = glow; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#FFF1CF'; ctx.beginPath(); ctx.arc(sx, sun, Math.min(W, H) * .055, 0, 6.28); ctx.fill();
    // birds
    ctx.strokeStyle = 'rgba(28,32,20,.75)'; ctx.lineWidth = 1.4; ctx.lineCap = 'round';
    birds.forEach(b => {
      if (!reduce) { b.x += b.v; if (b.x > W + 120) b.x = -160; }
      const f = Math.sin(t * .006 + b.x * .02) * b.s * .22;
      ctx.beginPath(); ctx.moveTo(b.x - b.s * .5, b.y - f); ctx.quadraticCurveTo(b.x - b.s * .2, b.y - b.s * .12, b.x, b.y); ctx.quadraticCurveTo(b.x + b.s * .2, b.y - b.s * .12, b.x + b.s * .5, b.y - f); ctx.stroke();
    });
    // hills, far to near, with mist between
    layers.forEach((L, i) => {
      const off = mx * L.speed * W * .5 + sy * L.speed * 2.2;
      ctx.beginPath(); ctx.moveTo(-20, H + 20);
      for (let x = -20; x <= W + 20; x += 8) ctx.lineTo(x, ridge(L, x + off) + sy * L.speed * 6);
      ctx.lineTo(W + 20, H + 20); ctx.closePath();
      ctx.fillStyle = L.col; ctx.fill();
      if (L.haze) { ctx.globalAlpha = L.haze; ctx.fillStyle = '#E8CF98'; ctx.fill(); ctx.globalAlpha = 1; }
      if (L.tree) { const tx = W * (W < 700 ? .8 : .84); tree(tx, ridge(L, tx + off) + sy * L.speed * 6 + 2, Math.min(W, H) * (W < 700 ? .2 : .17), t); }
      if (i < 3) { // drifting mist band
        const my = H * (L.base + .03), drift = (t * .006 * (i + 1)) % (W * 2);
        const mg = ctx.createLinearGradient(0, my - 30, 0, my + 40);
        mg.addColorStop(0, 'rgba(240,226,190,0)'); mg.addColorStop(.5, `rgba(240,226,190,${.16 - i * .04})`); mg.addColorStop(1, 'rgba(240,226,190,0)');
        ctx.fillStyle = mg; ctx.save(); ctx.translate(-drift * .1 % 200, 0); ctx.fillRect(-200, my - 30, W + 400, 70); ctx.restore();
      }
    });
    // fireflies
    flies.forEach(f => {
      const x = f.x + Math.sin(t * .0005 * f.s + f.p) * 18, y = f.y + Math.cos(t * .0007 * f.s + f.p) * 10;
      const a = Math.max(0, Math.sin(t * .0015 * f.s + f.p)); if (a < .05) return;
      const fg = ctx.createRadialGradient(x, y, 0, x, y, 7); fg.addColorStop(0, `rgba(255,226,150,${.9 * a})`); fg.addColorStop(1, 'rgba(255,226,150,0)');
      ctx.fillStyle = fg; ctx.beginPath(); ctx.arc(x, y, 7, 0, 6.28); ctx.fill();
    });
  }

  let raf = 0; const loop = t => { if (visible) frame(t); raf = requestAnimationFrame(loop); };
  build();
  if (reduce) frame(8000); else raf = requestAnimationFrame(loop);
  addEventListener('resize', () => { build(); if (reduce) frame(8000); });
  addEventListener('pointermove', e => { tmx = (e.clientX / innerWidth - .5) * 2; }, { passive: true });
  addEventListener('scroll', () => { sy = Math.min(scrollY, H); }, { passive: true });
  new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(cv);
})();
