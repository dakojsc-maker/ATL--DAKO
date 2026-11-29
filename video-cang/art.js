/* Hình vẽ (SVG) cho video DAKO – huấn luyện ATVSLĐ cho doanh nghiệp cảng: cảng container, cẩu bờ, tàu, xe, công nhân…
   Mọi chuyển động là hàm thuần của thời gian t (track/fn + hạt trên canvas) → render tất định qua __seek(t). */

/* ---------- dựng chuỗi SVG ---------- */
const A = (o) => Object.entries(o).filter(([, v]) => v !== undefined && v !== null).map(([k, v]) => `${k}="${v}"`).join(' ');
const h = (tag, o = {}, inner) => (inner === undefined ? `<${tag} ${A(o)}/>` : `<${tag} ${A(o)}>${inner}</${tag}>`);
const g = (o, inner) => h('g', o, Array.isArray(inner) ? inner.join('') : inner);
const R = (x, y, w, hh, f, o = {}) => h('rect', { x, y, width: w, height: hh, fill: f, ...o });
const C = (cx, cy, r, f, o = {}) => h('circle', { cx, cy, r, fill: f, ...o });
const P = (d, f, o = {}) => h('path', { d, fill: f, ...o });
const Ln = (x1, y1, x2, y2, s, w = 2, o = {}) => h('line', { x1, y1, x2, y2, stroke: s, 'stroke-width': w, ...o });
const T = (x, y, txt, o = {}) => h('text', { x, y, ...o }, txt);
const svgWrap = (inner, defs = '') => `<svg viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><defs>${defs}</defs>${inner}</svg>`;
const lin = (id, stops, x2 = 0, y2 = 1) => `<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}">${stops.map(([o, c, a]) => `<stop offset="${o}" stop-color="${c}"${a !== undefined ? ` stop-opacity="${a}"` : ''}/>`).join('')}</linearGradient>`;
const rad = (id, stops) => `<radialGradient id="${id}">${stops.map(([o, c, a]) => `<stop offset="${o}" stop-color="${c}"${a !== undefined ? ` stop-opacity="${a}"` : ''}/>`).join('')}</radialGradient>`;
const stripes = (id, a = '#FFC21A', b = '#141414', w = 18) => `<pattern id="${id}" width="${w * 2}" height="${w * 2}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">${R(0, 0, w, w * 2, a)}${R(w, 0, w, w * 2, b)}</pattern>`;

/* ---------- chuyển động: track (khung hình khoá) + fn (hàm theo t) ---------- */
const TRK = [];
const EZ = {
  lin: (v) => v, out: (v) => 1 - Math.pow(1 - v, 3), in: (v) => v * v * v, io: (v) => (v < 0.5 ? 4 * v * v * v : 1 - Math.pow(-2 * v + 2, 3) / 2),
  back: (v) => { const c1 = 1.7, c3 = c1 + 1; return 1 + c3 * Math.pow(v - 1, 3) + c1 * Math.pow(v - 1, 2); },
};
// tr(el, base): base = {x,y,r,s,sx,sy,o}; .to(t, d, {…}, ease) đổi giá trị trong [t, t+d]; .fn(t0, t1, f) cộng thêm f(t) (dao động)
function tr(sel, base = {}) {
  const el = typeof sel === 'string' ? document.querySelector(sel) : sel;
  if (!el) { console.error('tr: thiếu', sel); return { to() { return this; }, fn() { return this; }, set() { return this; } }; }
  const o = { el, base: { x: 0, y: 0, r: 0, s: 1, sx: 1, sy: 1, o: 1, ...base }, keys: [], fns: [], last: '' };
  o.to = (t, d, v, ease = 'io') => { o.keys.push({ t, d: Math.max(d, 1e-4), v, ease: EZ[ease] || ease }); o.keys.sort((a, b) => a.t - b.t); return o; };
  o.set = (t, v) => o.to(t, 1e-4, v, 'lin');
  o.fn = (t0, t1, f) => { o.fns.push({ t0, t1, f }); return o; };
  TRK.push(o);
  return o;
}
function trApply(t) {
  TRK.forEach((o) => {
    const v = { ...o.base };
    o.keys.forEach((k) => {
      if (t < k.t) return;
      const p = k.ease(clamp01((t - k.t) / k.d));
      Object.entries(k.v).forEach(([key, val]) => { const a = k.from?.[key] ?? v[key]; v[key] = a + (val - a) * p; });
    });
    o.fns.forEach((f) => { if (t >= f.t0 && t <= f.t1) Object.entries(f.f(t - f.t0, t) || {}).forEach(([key, val]) => { v[key] += val; }); });
    const s = `translate(${v.x.toFixed(2)} ${v.y.toFixed(2)}) rotate(${v.r.toFixed(2)}) scale(${(v.s * v.sx).toFixed(4)} ${(v.s * v.sy).toFixed(4)})`;
    const key = s + '|' + v.o.toFixed(3);
    if (key !== o.last) { o.el.setAttribute('transform', s); o.el.style.opacity = v.o.toFixed(3); o.last = key; }
  });
}

/* ---------- hạt trên canvas riêng của từng cảnh ---------- */
const PFX = [];
const pfx = (cv, t0, t1, draw) => PFX.push({ cv, g: cv.getContext('2d'), t0, t1, draw });
function pfxApply(t) {
  const dirty = new Set();
  PFX.forEach((p) => { if (!dirty.has(p.cv)) { p.g.clearRect(0, 0, p.cv.width, p.cv.height); dirty.add(p.cv); } });
  PFX.forEach((p) => { if (t >= p.t0 && t <= p.t1) { p.g.save(); p.draw(p.g, t); p.g.restore(); } });
}
// tia lửa hàn: bắn ra từ (x,y) theo góc a ± spread, rơi theo trọng lực
function sparks(cv, x, y, t0, t1, o = {}) {
  const rate = o.rate ?? 70, a0 = o.a ?? -Math.PI / 2, sp = o.spread ?? 1.4, v0 = o.v ?? 420, life = o.life ?? 0.8, gr = o.g ?? 900, seed = o.seed ?? 3;
  pfx(cv, t0, t1 + life, (gx, t) => {
    const n0 = Math.max(0, Math.floor((t - life - t0) * rate)), n1 = Math.floor((Math.min(t, t1) - t0) * rate);
    gx.lineCap = 'round';
    for (let i = n0; i <= n1; i++) {
      const tb = t0 + i / rate, age = t - tb;
      if (age < 0 || age > life * (0.5 + 0.5 * hash(i, seed))) continue;
      const an = a0 + (hash(i, seed + 1) - 0.5) * sp, vv = v0 * (0.4 + 0.8 * hash(i, seed + 2));
      const px = x + Math.cos(an) * vv * age, py = y + Math.sin(an) * vv * age + 0.5 * gr * age * age;
      const vx = Math.cos(an) * vv, vy = Math.sin(an) * vv + gr * age, k = 0.018;
      const al = 1 - age / life;
      gx.strokeStyle = `rgba(255,${180 + Math.floor(70 * hash(i, 9))},${80 + Math.floor(100 * al)},${al})`;
      gx.lineWidth = 2.2;
      gx.beginPath(); gx.moveTo(px, py); gx.lineTo(px - vx * k, py - vy * k); gx.stroke();
    }
    if (o.glow !== false && t <= t1) { // quầng sáng hồ quang nhấp nháy
      const fl = 0.55 + 0.45 * hash(Math.floor(t * 24), seed);
      const gr2 = gx.createRadialGradient(x, y, 0, x, y, 70 * fl);
      gr2.addColorStop(0, `rgba(255,250,230,${0.95 * fl})`); gr2.addColorStop(0.25, `rgba(160,210,255,${0.55 * fl})`); gr2.addColorStop(1, 'rgba(120,180,255,0)');
      gx.fillStyle = gr2; gx.beginPath(); gx.arc(x, y, 70 * fl, 0, 6.283); gx.fill();
    }
  });
}
// nước bắn tung + vòng sóng loang
function splash(cv, x, y, t0, o = {}) {
  const n = o.n ?? 70, life = o.life ?? 1.4, seed = o.seed ?? 5;
  pfx(cv, t0, t0 + life + 1.2, (gx, t) => {
    const age = t - t0;
    for (let i = 0; i < n; i++) {
      const an = -Math.PI / 2 + (hash(i, seed) - 0.5) * 2.2, vv = 300 + 520 * hash(i, seed + 1), a = age * (0.75 + 0.5 * hash(i, 3));
      if (a > life) continue;
      const px = x + Math.cos(an) * vv * a, py = y + Math.sin(an) * vv * a + 0.5 * 1500 * a * a;
      if (py > y + 30) continue;
      const r = 3 + 6 * hash(i, seed + 2);
      gx.fillStyle = `rgba(210,236,255,${0.9 * (1 - a / life)})`;
      gx.beginPath(); gx.arc(px, py, r, 0, 6.283); gx.fill();
    }
    for (let k = 0; k < 3; k++) { // vòng sóng
      const a = age - k * 0.25; if (a < 0) continue;
      const rr = 40 + a * 260, al = Math.max(0, 0.7 - a * 0.35);
      gx.strokeStyle = `rgba(220,240,255,${al})`; gx.lineWidth = 4;
      gx.beginPath(); gx.ellipse(x, y + 10, rr, rr * 0.18, 0, 0, 6.283); gx.stroke();
    }
  });
}
// khói / khí độc: đám tròn mờ bay lên
function puffs(cv, x, y, w, t0, t1, o = {}) {
  const rate = o.rate ?? 10, life = o.life ?? 3, col = o.col ?? '150,160,170', rise = o.rise ?? 80, r0 = o.r ?? 40, seed = o.seed ?? 7, al0 = o.a ?? 0.45;
  pfx(cv, t0, t1 + life, (gx, t) => {
    const n0 = Math.max(0, Math.floor((t - life - t0) * rate)), n1 = Math.floor((Math.min(t, t1) - t0) * rate);
    for (let i = n0; i <= n1; i++) {
      const tb = t0 + i / rate, age = t - tb; if (age < 0 || age > life) continue;
      const k = age / life, px = x + (hash(i, seed) - 0.5) * w + Math.sin(age * 1.5 + i) * 18, py = y - rise * age;
      const r = r0 * (0.6 + 1.2 * k) * (0.7 + 0.6 * hash(i, seed + 1));
      const al = al0 * Math.sin(Math.PI * k);
      const gr2 = gx.createRadialGradient(px, py, 0, px, py, r);
      gr2.addColorStop(0, `rgba(${col},${al})`); gr2.addColorStop(1, `rgba(${col},0)`);
      gx.fillStyle = gr2; gx.beginPath(); gx.arc(px, py, r, 0, 6.283); gx.fill();
    }
  });
}
// mưa chéo
function rain(cv, t0, t1, o = {}) {
  const n = o.n ?? 160, x0 = o.x ?? 0, y0 = o.y ?? 0, w = o.w ?? 1920, hh = o.h ?? 1080;
  pfx(cv, t0, t1, (gx, t) => {
    gx.strokeStyle = 'rgba(190,215,240,0.55)'; gx.lineWidth = 2;
    for (let i = 0; i < n; i++) {
      const sp = 900 + 500 * hash(i, 2), ph = hash(i, 3) * hh;
      const yy = y0 + ((ph + (t - t0) * sp) % hh), xx = x0 + ((hash(i, 4) * w + (t - t0) * sp * 0.35 + (yy - y0) * 0.35) % w);
      gx.beginPath(); gx.moveTo(xx, yy); gx.lineTo(xx - 9, yy - 26); gx.stroke();
    }
  });
}
// cầu lửa nổ
function blast(cv, x, y, t0, o = {}) {
  const R0 = o.r ?? 520, life = o.life ?? 1.6;
  pfx(cv, t0, t0 + life + 1.5, (gx, t) => {
    const a = t - t0, k = clamp01(a / life);
    const r = R0 * (1 - Math.pow(1 - clamp01(a / 0.45), 3));
    const al = a < 0.45 ? 1 : Math.max(0, 1 - (a - 0.45) / (life - 0.2));
    const gr2 = gx.createRadialGradient(x, y, 0, x, y, r);
    gr2.addColorStop(0, `rgba(255,250,220,${al})`); gr2.addColorStop(0.3, `rgba(255,190,60,${al})`);
    gr2.addColorStop(0.65, `rgba(240,90,20,${0.85 * al})`); gr2.addColorStop(1, 'rgba(120,20,0,0)');
    gx.fillStyle = gr2; gx.beginPath(); gx.arc(x, y, r, 0, 6.283); gx.fill();
    for (let i = 0; i < 60; i++) { // mảnh văng
      const an = hash(i, 11) * 6.283, vv = 400 + 900 * hash(i, 12), aa = Math.min(a, 1.2);
      const px = x + Math.cos(an) * vv * aa, py = y + Math.sin(an) * vv * aa + 600 * aa * aa;
      gx.fillStyle = `rgba(255,${120 + Math.floor(100 * hash(i, 13))},40,${Math.max(0, 1 - a / 1.2)})`;
      gx.fillRect(px, py, 5, 5);
    }
    if (a > 0.3) { // khói đen sau nổ
      for (let i = 0; i < 14; i++) {
        const aa = a - 0.3, an = hash(i, 21) * 6.283, d = 120 + 260 * hash(i, 22) * Math.min(1, aa);
        const px = x + Math.cos(an) * d, py = y + Math.sin(an) * d * 0.6 - aa * 120, rr = 120 + 80 * hash(i, 23) + aa * 60;
        const al2 = Math.min(0.55, aa * 0.8) * Math.max(0, 1 - (a - life) / 1.5);
        const g3 = gx.createRadialGradient(px, py, 0, px, py, rr);
        g3.addColorStop(0, `rgba(40,30,30,${al2})`); g3.addColorStop(1, 'rgba(40,30,30,0)');
        gx.fillStyle = g3; gx.beginPath(); gx.arc(px, py, rr, 0, 6.283); gx.fill();
      }
    }
  });
}
// tia hồ quang điện (đường gấp khúc ngẫu nhiên đổi theo khung hình)
function arcs(cv, x0, y0, x1, y1, t0, t1, o = {}) {
  const n = o.n ?? 3;
  pfx(cv, t0, t1, (gx, t) => {
    const f = Math.floor(t * 30);
    if (hash(f, 5) < 0.2) return;
    for (let k = 0; k < n; k++) {
      gx.strokeStyle = k ? 'rgba(150,200,255,0.75)' : 'rgba(240,250,255,1)'; gx.lineWidth = k ? 3 : 5;
      gx.shadowColor = '#8EC5FF'; gx.shadowBlur = 24;
      gx.beginPath(); gx.moveTo(x0, y0);
      const seg = 9;
      for (let i = 1; i < seg; i++) {
        const u = i / seg, jx = (hash(f * 7 + i, k + 1) - 0.5) * 70, jy = (hash(f * 7 + i, k + 9) - 0.5) * 70;
        gx.lineTo(x0 + (x1 - x0) * u + jx, y0 + (y1 - y0) * u + jy);
      }
      gx.lineTo(x1, y1); gx.stroke();
    }
    gx.shadowBlur = 0;
  });
}

/* ---------- nhân vật: công nhân (gốc toạ độ ở giữa hai bàn chân) ---------- */
// các khớp: .j trong g.lg.l / g.lg.r / g.ar.l / g.ar.r — xoay quanh khớp hông, vai
function worker(id, o = {}) {
  const c = { helmet: '#FFC21A', vest: '#F26A1B', shirt: '#2A4A78', pants: '#1B2F4B', skin: '#EDB98F', boot: '#26282C', strip: '#E8F0F2', ...o };
  const leg = (cls, dx) => g({ class: `lg ${cls}`, transform: `translate(${dx} -86)` }, g({ class: 'j' }, [R(-9, 0, 18, 80, c.pants, { rx: 8 }), R(-12, 72, 26, 14, c.boot, { rx: 5 })]));
  const arm = (cls, dx, extra = '') => g({ class: `ar ${cls}`, transform: `translate(${dx} -150)` }, g({ class: 'j' }, [R(-8, 0, 16, 68, c.shirt, { rx: 8 }), C(0, 72, 9.5, c.glove || c.skin), extra]));
  const harness = o.harness ? [P('M-22 -150 L18 -88 M22 -150 L-18 -88', 'none', { stroke: '#1E1E1E', 'stroke-width': 5 }), C(0, -104, 6, '#C9CED6')] : [];
  const mask = o.mask ? [R(-21, -197, 42, 30, '#2E3440', { rx: 6 }), R(-14, -188, 28, 9, '#7FD1FF', { rx: 3, opacity: 0.85 })] : [];
  return g({ id, transform: `translate(${o.x || 0} ${o.y || 0}) scale(${o.s || 1})` }, g({ class: 'bd' }, [
    leg('l', -11), leg('r', 11),
    arm('l', -25),
    R(-27, -162, 54, 84, c.shirt, { rx: 16 }),
    P('M-27 -150 Q-27 -162 -15 -162 L15 -162 Q27 -162 27 -150 L27 -84 L-27 -84 Z', c.vest),
    R(-27, -128, 54, 7, c.strip, { opacity: 0.9 }), R(-27, -108, 54, 7, c.strip, { opacity: 0.9 }),
    ...harness,
    R(-7, -172, 14, 12, c.skin),
    C(0, -184, 19, c.skin),
    P('M-23 -188 A23 23 0 0 1 23 -188 Z', c.helmet), R(-28, -190, 56, 6, c.helmet, { rx: 3 }), R(-3, -210, 6, 18, 'rgba(0,0,0,.12)'),
    ...mask,
    arm('r', 25, o.tool || ''),
  ]));
}
// hình người tối giản (bóng) cho cảnh xa
const tiny = (x, y, s = 1, col = '#0E1A2B', helmet = '#FFC21A') => g({ transform: `translate(${x} ${y}) scale(${s})` }, [R(-6, -30, 12, 30, col, { rx: 4 }), C(0, -36, 6, col), P('M-7 -38 A7 7 0 0 1 7 -38 Z', helmet)]);

/* ---------- vật thể ---------- */
function gantry(x0, x1, top, ground, p, sid) { // cổng trục
  const leg = (x) => g({}, [P(`M${x - 30} ${ground} L${x - 8} ${top + 60} L${x + 8} ${top + 60} L${x + 30} ${ground} Z`, p.crane), R(x - 46, ground - 16, 92, 16, p.craneDark)]);
  return g({}, [leg(x0), leg(x1), R(x0 - 60, top, x1 - x0 + 120, 64, p.crane), R(x0 - 60, top + 50, x1 - x0 + 120, 14, `url(#${sid})`), R(x0 - 60, top - 18, 70, 18, p.craneDark)]);
}

function container(x, y, w, hh, col) {
  const ribs = Array.from({ length: Math.floor(w / 12) }, (_, i) => Ln(x + 6 + i * 12, y + 4, x + 6 + i * 12, y + hh - 4, 'rgba(0,0,0,.18)', 2)).join('');
  return g({}, [R(x, y, w, hh, col, { rx: 2 }), ribs, R(x, y, w, 4, 'rgba(255,255,255,.18)')]);
}

function containers(x, y, cols, rows, w, hh, pal, seed = 1) {
  const out = [];
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    if (r === rows - 1 && hash(c, seed) < 0.3) continue;
    out.push(container(x + c * (w + 6), y - (r + 1) * (hh + 4), w, hh, pal[Math.floor(hash(c + r * 7, seed + 3) * pal.length)]));
  }
  return g({}, out);
}

function bollard(x, y, col = '#2C3440') { return g({}, [R(x - 22, y - 12, 44, 12, col, { rx: 3 }), R(x - 14, y - 40, 28, 30, col, { rx: 6 }), R(x - 20, y - 46, 40, 10, col, { rx: 4 })]); }

function hook(x, y, col = '#FFC21A') { return g({}, [R(x - 26, y, 52, 34, col, { rx: 6 }), P(`M${x} ${y + 34} l0 22 q0 26 -22 26 q-18 0 -18 -18`, 'none', { stroke: '#2C3440', 'stroke-width': 9, 'stroke-linecap': 'round' })]); }

function truck(x, y, col = '#E5484D', cont = '#2F7DB8') { // xe đầu kéo + container (mũi bên phải)
  return g({}, [container(x, y - 150, 440, 120, cont), R(x - 10, y - 32, 470, 16, '#1E2329'),
    P(`M${x + 470} ${y - 30} L${x + 470} ${y - 150} L${x + 560} ${y - 150} L${x + 600} ${y - 100} L${x + 600} ${y - 30} Z`, col),
    R(x + 525, y - 140, 50, 40, '#9FD3F5', { rx: 4 }), R(x + 590, y - 70, 14, 16, '#FFE08A'),
    ...[x + 40, x + 100, x + 380, x + 500, x + 560].map((cx) => g({}, [C(cx, y - 14, 26, '#15181C'), C(cx, y - 14, 11, '#6B7280')]))]);
}

function forklift(x, y, col = '#FFC21A') {
  return g({}, [R(x, y - 110, 130, 80, col, { rx: 10 }), R(x + 20, y - 190, 80, 84, 'none', { stroke: '#2C3440', 'stroke-width': 8, rx: 6 }), R(x + 140, y - 220, 12, 200, '#2C3440'), R(x + 150, y - 30, 80, 10, '#2C3440'),
    C(x + 30, y - 22, 24, '#15181C'), C(x + 110, y - 22, 24, '#15181C'), C(x + 30, y - 22, 9, '#6B7280'), C(x + 110, y - 22, 9, '#6B7280')]);
}

function cylinder(x, y, col, hh = 190) { return g({}, [R(x - 30, y - hh, 60, hh, col, { rx: 28 }), R(x - 12, y - hh - 26, 24, 30, '#9AA3AE', { rx: 4 }), R(x - 30, y - hh + 40, 60, 12, 'rgba(255,255,255,.25)')]); }

function drum(x, y, col) { return g({}, [R(x - 42, y - 120, 84, 120, col, { rx: 8 }), R(x - 42, y - 88, 84, 8, 'rgba(0,0,0,.25)'), R(x - 42, y - 40, 84, 8, 'rgba(0,0,0,.25)'), P(`M${x - 18} ${y - 70} l18 -30 l18 30 z`, '#FFC21A', { stroke: '#111', 'stroke-width': 3 })]); }

const warnTri = (x, y, s = 1, txt = '!') => g({ transform: `translate(${x} ${y}) scale(${s})` }, [P('M0 -70 L64 44 L-64 44 Z', '#FFC21A', { stroke: '#141414', 'stroke-width': 8, 'stroke-linejoin': 'round' }), T(0, 30, txt, { 'text-anchor': 'middle', 'font-size': 76, 'font-weight': 900, fill: '#141414', 'font-family': 'Be Vietnam Pro' })]);

// sóng: cập nhật path theo t
function wavesUpd(root) {
  const ws = [...root.querySelectorAll('.wv')];
  return (t) => ws.forEach((w, i) => {
    const y = +w.dataset.y, a = +w.dataset.a; let d = `M-20 ${y}`;
    for (let x = 0; x <= 1960; x += 40) d += ` L${x} ${(y + Math.sin(x / 90 + t * (1.2 + i * 0.2) + i) * a + Math.sin(x / 37 - t * 2) * a * 0.3).toFixed(1)}`;
    w.setAttribute('d', d);
  });
}

/* ---------- cảng container ---------- */
const NIGHT = { sky0: '#050E1C', sky1: '#16304F', far: '#0B1829', win: '#FFC56B', sea0: '#0D2741', sea1: '#06121F', ground: '#18222F', road: '#121922', quay: '#232F3E', lamp: 1,
  crane: '#C8932B', craneDark: '#7A5A1A', hull: '#2B3F57', red: '#6E2628', deck: '#22344A', super: '#33495F', swin: '#FFC56B',
  cont: ['#2E5D86', '#8C3B33', '#3D6B4E', '#7E6A2C', '#4A4F7A', '#5C6B7A'] };
const DAWN = { sky0: '#4E8FC0', sky1: '#FBCB8E', far: '#7F98B0', win: '#C9D6E2', sea0: '#3A7FAF', sea1: '#1C557F', ground: '#8C95A1', road: '#6F7884', quay: '#A9B3BE', lamp: 0,
  crane: '#F2B632', craneDark: '#B07D14', hull: '#2F4F73', red: '#C4473E', deck: '#3D5C80', super: '#EEF2F5', swin: '#3E6E96',
  cont: ['#2F7DB8', '#D9534F', '#3FA06A', '#E0A526', '#6C6FC4', '#8A99A8'] };
// cẩu bờ STS: chân cổng tại x0 và x0+span trên mặt bãi `ground`, cần (dầm) ở cao độ by kéo dài từ bx0 tới bx1.
// Xe con: g#{id}-tr (dịch theo x) · cụm khung cẩu + cáp: g#{id}-sp (dịch theo y) · container đang cẩu: g#{id}-ld
function sts(id, x0, span, ground, by, bx0, bx1, p, o = {}) {
  const top = by + 34, mid = top + (ground - top) * 0.5, ax = x0 + span * 0.42, ay = by - (o.apex ?? 210);
  const tw = []; for (let x = bx0; x < bx1 - 30; x += 46) tw.push(Ln(x, by + 4, x + 23, by + 26, p.craneDark, 3), Ln(x + 23, by + 26, x + 46, by + 4, p.craneDark, 3));
  const sp = o.sp ?? 140, cw = o.cw ?? 230, ch = o.ch ?? 70;
  const load = g({ id: `${id}-ld` }, container(-cw / 2, 26, cw, ch, o.lc ?? p.cont[1]));
  const spread = g({ id: `${id}-sp`, transform: `translate(0 ${sp})` }, [Ln(-30, -1600, -30, 0, '#9AA6B2', 3), Ln(30, -1600, 30, 0, '#9AA6B2', 3), R(-cw / 2 - 6, 0, cw + 12, 22, p.crane, { rx: 3 }), R(-cw / 2 - 6, 18, 12, 10, p.craneDark), R(cw / 2 - 6, 18, 12, 10, p.craneDark), load]);
  return g({ id }, [
    ...[x0, x0 + span].map((x) => g({}, [R(x - 13, top, 26, ground - top, p.crane), R(x - 44, ground - 16, 88, 16, p.craneDark, { rx: 3 }), C(x - 24, ground - 4, 8, '#222'), C(x + 24, ground - 4, 8, '#222')])),
    R(x0 - 26, top, span + 52, 30, p.crane), R(x0 - 26, mid, span + 52, 18, p.crane),
    Ln(x0, top + 30, x0 + span, mid, p.crane, 7), Ln(x0 + span, top + 30, x0, mid, p.crane, 7),
    P(`M${ax - 22} ${by} L${ax - 6} ${ay} L${ax + 6} ${ay} L${ax + 22} ${by} Z`, p.crane),
    Ln(ax, ay + 6, bx1 - 30, by, p.crane, 5), Ln(ax, ay + 6, bx1 - 260, by, p.crane, 3), Ln(ax, ay + 6, bx0 + 30, by, p.crane, 5),
    R(bx0, by, bx1 - bx0, 30, p.crane), ...tw, R(bx0, by + 26, bx1 - bx0, 4, p.craneDark),
    R(bx0 + 14, by - 64, 150, 64, p.craneDark, { rx: 4 }), R(bx0 + 26, by - 52, 40, 18, p.lamp ? '#FFE3A0' : '#CFE1EE', { opacity: 0.8 }),
    C(ax, ay - 6, 7, p.lamp ? '#FF4D4D' : '#E5484D'),
    g({ id: `${id}-tr`, transform: `translate(${o.tx ?? (bx0 + bx1) / 2} 0)` }, [
      g({ 'clip-path': `url(#${id}-clip)` }, spread),
      R(-46, by + 30, 92, 22, p.craneDark, { rx: 4 }), R(-30, by + 52, 44, 34, p.crane, { rx: 4 }), R(-24, by + 58, 32, 18, p.lamp ? '#FFE9B8' : '#BFE3F7', { rx: 3 }),
    ]),
  ]);
}
const stsClip = (id, by) => `<clipPath id="${id}-clip"><rect x="-400" y="${by + 50}" width="800" height="2000"/></clipPath>`;
// tàu container (mũi bên phải): mớn nước wl, boong ở wl - 120
function ship(x, wl, w, p, seed = 3) {
  const dk = wl - 120, bays = [];
  for (let b = 0; b < Math.floor((w - 240) / 108); b++) {
    const n = 2 + Math.floor(hash(b, seed) * 3);
    for (let k = 0; k < n; k++) bays.push(container(x + 190 + b * 108, dk - (k + 1) * 44, 104, 42, p.cont[Math.floor(hash(b * 5 + k, seed + 1) * p.cont.length)]));
  }
  const wins = []; for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) wins.push(R(x + 46 + c * 26, dk - 210 + r * 40, 14, 12, p.swin, { rx: 2 }));
  return g({}, [
    P(`M${x} ${dk} L${x + w - 70} ${dk} Q${x + w - 10} ${dk} ${x + w} ${dk + 30} L${x + w - 40} ${wl + 60} L${x + 30} ${wl + 60} Q${x} ${wl} ${x} ${dk} Z`, p.hull),
    P(`M${x + 6} ${wl - 10} L${x + w - 22} ${wl - 10} L${x + w - 40} ${wl + 60} L${x + 30} ${wl + 60} Z`, p.red),
    R(x, dk - 6, w - 60, 8, p.deck),
    R(x + 30, dk - 240, 140, 240, p.super), R(x + 22, dk - 262, 156, 26, p.super), R(x + 120, dk - 320, 34, 60, p.deck), ...wins, ...bays,
  ]);
}
// biển hàng nguy hiểm IMDG (hình thoi đỏ, ngọn lửa, số 3)
const placard = (x, y, s = 1) => g({ transform: `translate(${x} ${y}) scale(${s})` }, [P('M0 -50 L50 0 L0 50 L-50 0 Z', '#D7262B', { stroke: '#fff', 'stroke-width': 5 }),
  P('M0 -32 C14 -18 16 -6 8 4 C10 -6 4 -10 0 -14 C-2 -6 -12 -2 -8 8 C-16 0 -14 -18 0 -32 Z', '#fff'), T(0, 38, '3', { 'text-anchor': 'middle', 'font-size': 24, 'font-weight': 900, fill: '#fff', 'font-family': 'Be Vietnam Pro' })]);
// toàn cảnh cảng container: bãi + 2 cẩu bờ + tàu + cổng trục bãi + đường xe chạy
function port(id, p) {
  const sid = `${id}-st`;
  const defs = [lin(`${id}-sky`, [[0, p.sky0], [1, p.sky1]]), lin(`${id}-sea`, [[0, p.sea0], [1, p.sea1]]), stripes(sid), lin(`${id}-cone`, [[0, '#FFE2A8', 0.5], [1, '#FFE2A8', 0]]),
    rad(`${id}-sun`, [[0, '#FFF6D8'], [0.35, '#FFE1A0', 0.9], [1, '#FFD08A', 0]]), stsClip(`${id}-c1`, 300), stsClip(`${id}-c2`, 360)].join('');
  const stars = p.lamp ? Array.from({ length: 80 }, (_, i) => C((hash(i, 1) * 1920).toFixed(0), (hash(i, 2) * 380).toFixed(0), (0.8 + hash(i, 3) * 1.6).toFixed(1), '#DDE8FF', { opacity: (0.3 + hash(i, 4) * 0.6).toFixed(2) })).join('') : '';
  const sun = p.lamp ? '' : g({ id: `${id}-sunwrap` }, [C(420, 470, 280, `url(#${id}-sun)`), C(420, 470, 74, '#FFF3D0')]);
  const city = []; for (let i = 0; i < 26; i++) { const x = i * 76, hh = 40 + hash(i, 8) * 110; city.push(R(x, 690 - hh, 70, hh, p.far)); if (p.lamp) for (let k = 0; k < 5; k++) if (hash(i * 9 + k, 3) > 0.55) city.push(R(x + 10 + (k % 3) * 18, 700 - hh + 12 + Math.floor(k / 3) * 22, 8, 8, p.win, { opacity: 0.55 })); }
  const cones = p.lamp ? [P('M170 260 L40 900 L300 900 Z', `url(#${id}-cone)`, { class: 'cone' }), P('M900 260 L770 900 L1030 900 Z', `url(#${id}-cone)`, { class: 'cone' })].join('') : '';
  const lamps = [170, 900].map((x) => g({}, [R(x - 5, 260, 10, 640, p.craneDark), R(x - 28, 248, 56, 16, p.lamp ? '#FFE9B8' : '#C9D2DC', { rx: 4 })])).join('');
  const waves = Array.from({ length: 3 }, (_, i) => P('', 'none', { class: 'wv', 'data-y': 724 + i * 26, 'data-a': 3 + i * 2, stroke: p.lamp ? 'rgba(150,190,230,.22)' : 'rgba(255,255,255,.3)', 'stroke-width': 2 })).join('');
  return svgWrap(g({ id: `${id}-root` }, [
    R(0, 0, 1920, 1080, `url(#${id}-sky)`), stars, sun, city.join(''),
    R(0, 690, 1920, 130, `url(#${id}-sea)`), g({ class: 'sea' }, waves),
    ship(860, 800, 1080, p),
    sts(`${id}-c2`, 1500, 200, 860, 360, 1300, 1930, { ...p, crane: p.craneDark, craneDark: '#3B2C0E' }, { apex: 170, tx: 1700, sp: 160, cw: 104, ch: 42, lc: p.cont[2] }),
    R(0, 800, 1920, 100, p.quay), R(0, 798, 1920, 10, `url(#${sid})`),
    containers(40, 860, 5, 3, 104, 42, p.cont, 4),
    gantry(30, 620, 560, 860, p, sid),
    sts(`${id}-c1`, 1020, 280, 900, 300, 800, 1900, p, { tx: 1500, sp: 300, cw: 104, ch: 42, lc: p.cont[1] }),
    cones, lamps,
    R(0, 900, 1920, 180, p.road), ...Array.from({ length: 12 }, (_, i) => R(40 + i * 170, 990, 90, 8, '#FFC21A', { opacity: 0.6 })),
    ...[300, 640, 1700].map((x) => bollard(x, 806, p.lamp ? '#141C26' : '#4B5563')),
    g({ id: `${id}-tk`, transform: 'translate(-700 1060) scale(.8)' }, [P('M600 -110 L1050 -200 L1050 20 L600 -50 Z', '#FFF2C4', { opacity: p.lamp ? 0.18 : 0 }), truck(0, 0, '#E5484D', p.cont[0])]),
  ]), defs);
}
