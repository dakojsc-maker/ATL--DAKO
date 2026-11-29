/* DAKO – Hồ sơ năng lực & khoá huấn luyện ATVSLĐ cho doanh nghiệp cảng (video animation có thuyết minh).
   Kịch bản: cảng container về đêm → 6 nguy cơ tai nạn (nhịp dồn dập) → hình ảnh thực tế + yêu cầu của Luật ATVSLĐ →
   DAKO xuất hiện → hồ sơ năng lực → pháp lý → 5 loại hình cảng → 6 nhóm huấn luyện → ma trận đào tạo → giấy tờ & nhắc hạn →
   quy trình 5 bước → thực hành tại hiện trường → văn phòng, liên hệ. Nội dung theo hồ sơ "DAKO – Đào tạo an toàn cảng".
   Hình vẽ ở art.js; chữ, thẻ, ảnh thật, chuyển cảnh trên GSAP timeline dừng sẵn; render tất định qua window.__seek(t). */
gsap.ticker.lagSmoothing(0);
gsap.defaults({ ease: 'power3.out' });

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const master = gsap.timeline({ paused: true });
const MARKS = [];
const UPD = [];
const FX = [];
const cue = (t, type) => MARKS.push({ t: +t.toFixed(3), type });
const mark = (t, type) => MARKS.push({ t: +t.toFixed(3), type });
const clamp01 = (v) => Math.max(0, Math.min(1, v));
const inOut2 = (v) => { v = clamp01(v); return v < 0.5 ? 2 * v * v : 1 - Math.pow(-2 * v + 2, 2) / 2; };
let VO = null;

function rng(seed) {
  return () => {
    seed |= 0; seed = (seed + 0x6D2B79F5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const hash = (a, b) => { let h = Math.imul(a + 1, 374761393) ^ Math.imul(b + 7, 668265263); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
function div(cls, parent, html = '') { const d = document.createElement('div'); d.className = cls; d.innerHTML = html; if (parent) parent.appendChild(d); return d; }
const el = (x) => (typeof x === 'string' ? $(x) : x);
const els = (x) => (typeof x === 'string' ? $$(x) : [].concat(x));

/* ---------- lời đọc: lịch từng câu ---------- */
function voice(sc, t, o = {}) {
  const lead = o.lead ?? 0.5, gap = o.gap ?? 0.35;
  let x = t + lead;
  const B = [];
  VO.scenes[sc].forEach((b) => {
    B.push({ t: x, d: b.dur, say: b.say });
    MARKS.push({ t: +x.toFixed(3), type: 'vo', id: b.id });
    x += b.dur + gap;
  });
  B.end = x - gap;
  // thời điểm (ước lượng) cụm từ `p` được đọc trong câu i
  B.at = (i, p) => { const s = B[i].say.indexOf(p); if (s < 0) console.error(`thiếu cụm "${p}" trong ${sc}[${i}]`); return B[i].t + B[i].d * (s < 0 ? 0 : s / B[i].say.length); };
  return B;
}
let VEND = 0; // thời điểm kết thúc câu đọc gần nhất – câu sau không bao giờ chồng lên câu trước
function say(sc, t, o = {}) {
  const want = t + (o.lead ?? 0.5), lead = Math.max(want, VEND + (o.minGap ?? 0.45)) - t;
  const B = voice(sc, t, { ...o, lead });
  VEND = B.end;
  return B;
}

/* ---------- chữ ---------- */
function splitWords(node0) {
  const out = [];
  const walk = (node) => {
    [...node.childNodes].forEach((ch) => {
      if (ch.nodeType === 3) {
        const frag = document.createDocumentFragment();
        ch.textContent.split(/(\s+)/).forEach((p) => {
          if (!p) return;
          if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(' ')); return; }
          const w = document.createElement('span'); w.className = 'w';
          const i = document.createElement('span'); i.className = 'wi'; i.textContent = p;
          w.appendChild(i); frag.appendChild(w); out.push(i);
        });
        node.replaceChild(frag, ch);
      } else if (ch.nodeType === 1 && ch.tagName !== 'BR' && !ch.classList.contains('ic')) walk(ch);
    });
  };
  walk(node0);
  return out;
}
function words(sel, at, o = {}) {
  const ws = splitWords(el(sel));
  master.fromTo(ws, { yPercent: 118, rotate: o.rot ?? 3 },
    { yPercent: 0, rotate: 0, duration: o.dur ?? 0.8, ease: 'power4.out', stagger: o.stagger ?? 0.045 }, at);
  return ws;
}
const GLYPHS = 'ABCDEFGHJKLMNPQRSTUVWXYZ0123456789#$%&*+<>/=';
function scramble(sel, at, dur = 1.0) {
  const root = el(sel), nodes = [];
  const walk = (n) => n.childNodes.forEach((c) => { if (c.nodeType === 3 && c.data.trim()) nodes.push(c); else if (c.nodeType === 1 && !c.classList.contains('ic')) walk(c); });
  walk(root);
  const finals = nodes.map((n) => n.data), total = finals.reduce((s, f) => s + f.length, 0);
  const seedBase = Math.floor(at * 97);
  UPD.push((t) => {
    let idx = 0;
    const f = Math.floor(t * 30);
    nodes.forEach((n, k) => {
      const src = finals[k]; let s = '';
      for (let i = 0; i < src.length; i++, idx++) {
        const ch = src[i];
        const a = at + (idx / total) * dur * 0.6, r = a + dur * 0.4;
        if (t >= r || ch === ' ') s += ch;
        else if (t >= a) s += GLYPHS[Math.floor(hash(idx + seedBase, f) * GLYPHS.length)];
        else s += ' ';
      }
      if (n.data !== s) n.data = s;
    });
  });
  cue(at, 'type');
}

/* ---------- chuyển động ---------- */
function up(sel, at, o = {}) {
  master.fromTo(sel, { y: o.y ?? 36, x: o.x ?? 0, autoAlpha: 0 },
    { y: 0, x: 0, autoAlpha: 1, duration: o.dur ?? 0.75, stagger: o.stagger ?? 0.1, ease: o.ease ?? 'power3.out' }, at);
}
function pop(sel, at, o = {}) {
  master.fromTo(sel, { scale: o.from ?? 0.6, autoAlpha: 0 },
    { scale: 1, autoAlpha: 1, duration: o.dur ?? 0.6, stagger: o.stagger ?? 0.1, ease: o.ease ?? 'back.out(1.8)' }, at);
}
function kicker(sel, at) {
  master.fromTo(sel, { x: -30, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.6 }, at);
  scramble(sel, at, 0.9);
}
const show = (s, at) => master.set(s, { visibility: 'visible' }, at);
const hide = (s, at) => master.set(s, { visibility: 'hidden' }, at);
const gone = (e, at, d = 0.3) => master.fromTo(e, { autoAlpha: 1 }, { autoAlpha: 0, duration: d, ease: 'power1.in', immediateRender: false }, at);
function counter(elm, from, to, at, dur, fmt = (v) => Math.round(v)) {
  const o = { v: from }, e = el(elm);
  master.fromTo(o, { v: from }, { v: to, duration: dur, ease: 'power2.out', onUpdate: () => { e.textContent = fmt(o.v); } }, at);
}
function flashOn(e, t0, t1, cls = 'on') { // bật class trong khoảng [t0, t1)
  els(e).forEach((x) => { const base = x.getAttribute('class'); master.set(x, { attr: { class: `${base} ${cls}` } }, t0); master.set(x, { attr: { class: base } }, t1); });
}
function shake(sel, at, amp = 12) {
  master.fromTo(sel, { x: -amp }, { x: 0, duration: 0.6, ease: 'elastic.out(1.2,0.3)', immediateRender: false }, at);
}

/* ---------- chuyển cảnh ---------- */
// tối → tối: cảnh cũ lao về phía người xem, chớp sáng, cảnh mới hiện ra
function zoomCut(at, prev, next) {
  master.fromTo(prev, { scale: 1, opacity: 1 }, { scale: 1.35, opacity: 0, duration: 0.55, ease: 'power3.in', immediateRender: false }, at);
  master.fromTo('#flash', { opacity: 0 }, { opacity: 0.55, duration: 0.08, yoyo: true, repeat: 1, immediateRender: false }, at + 0.5);
  hide(prev, at + 0.56);
  show(next, at + 0.55);
  cue(at, 'whoosh'); cue(at + 0.5, 'hit');
  return at + 0.55;
}
function cutTo(at, prev, next) { // cắt nhanh giữa các cảnh nguy cơ: lia ngang + chớp
  master.fromTo(prev, { x: 0, opacity: 1 }, { x: -260, opacity: 0, duration: 0.22, ease: 'power2.in', immediateRender: false }, at);
  hide(prev, at + 0.23); show(next, at + 0.12);
  master.fromTo(next, { x: 260 }, { x: 0, duration: 0.32, ease: 'power3.out', immediateRender: false }, at + 0.12);
  cue(at, 'whoosh');
  return at + 0.2;
}
// dải xanh – vàng (màu thương hiệu DAKO) quét chéo qua màn hình; đổi cảnh khi dải che kín
function wipe(at, prev, next, D = 1.1) {
  master.fromTo('#wipe', { x: -2950 }, { x: 2350, duration: D, ease: 'power2.inOut', immediateRender: false }, at);
  hide(prev, at + D * 0.5); show(next, at + D * 0.5);
  master.set('#bgN', { opacity: 1 }, at + D * 0.5);
  cue(at + 0.05, 'whoosh');
  return at + D * 0.5;
}
// cảnh cũ trượt sang trái, cảnh mới trượt vào từ phải
function slide(at, prev, next) {
  master.fromTo(prev, { x: 0, opacity: 1 }, { x: -220, opacity: 0, duration: 0.5, ease: 'power2.in', immediateRender: false }, at);
  hide(prev, at + 0.52); show(next, at + 0.35);
  master.fromTo(next, { x: 220, opacity: 0 }, { x: 0, opacity: 1, duration: 0.6, ease: 'power3.out', immediateRender: false }, at + 0.35);
  cue(at, 'swish');
  return at + 0.4;
}

/* ================= DỰNG CẢNH ================= */
const ICON = (n) => `<i class="ic" data-i="${n}"></i>`;
function sec(id, cls = '') { let s = document.getElementById(id); if (!s) { s = document.createElement('section'); s.id = id; $('#scenes').appendChild(s); } s.className = `scene ${cls}`; return s; }
function camSvg(S, svg) { // khung "camera": hình SVG + canvas hạt, biến đổi cùng nhau
  const cam = div('cam', S, svg); const cv = document.createElement('canvas'); cv.width = 1920; cv.height = 1080; cam.appendChild(cv);
  return { cam, cv, svg: cam.querySelector('svg') };
}
const visible = (S) => S.style.visibility === 'visible';
function wavesOn(S) { const f = wavesUpd(S); UPD.push((t) => { if (visible(S)) f(t); }); }
function shakeCam(cam, at, d = 0.45, amp = 22) {
  master.fromTo(cam, { x: 0, y: 0 }, { keyframes: Array.from({ length: 8 }, (_, i) => ({ x: (hash(i, at * 10) - 0.5) * amp * 2 * (1 - i / 8), y: (hash(i + 9, at * 10) - 0.5) * amp * 2 * (1 - i / 8), duration: d / 9 })).concat([{ x: 0, y: 0, duration: d / 9 }]), ease: 'none', immediateRender: false }, at);
}
function redPulse(at, a = 1, d = 0.9) { master.fromTo('#redv', { opacity: 0 }, { keyframes: [{ opacity: a, duration: 0.08 }, { opacity: 0, duration: d }], ease: 'none', immediateRender: false }, at); }
function whiteFlash(at, a = 0.85, d = 0.5) { master.fromTo('#flash', { opacity: 0 }, { keyframes: [{ opacity: a, duration: 0.05 }, { opacity: 0, duration: d }], ease: 'none', immediateRender: false }, at); }
// đi bộ: chân tay đung đưa trong [t0, t1]
function walk(id, t0, t1, sp = 9, amp = 26) {
  const W = $(`#${id}`);
  [['.lg.l .j', 1], ['.lg.r .j', -1], ['.ar.l .j', -0.8], ['.ar.r .j', 0.8]].forEach(([s, k]) => tr($(s, W)).fn(t0, t1, (u) => ({ r: Math.sin(u * sp) * amp * k })));
  tr(W.querySelector('.bd')).fn(t0, t1, (u) => ({ y: -Math.abs(Math.sin(u * sp)) * 5 }));
}
const J = (id, part) => $(`#${id} .${part.replace(' ', '.')} .j`);
// ảnh thật: phóng chậm (Ken Burns) trong [t0, t1]
function kb(img, t0, t1, s0 = 1.14, s1 = 1.0, x0 = 0, x1 = 0) { master.fromTo(img, { scale: s0, xPercent: x0 }, { scale: s1, xPercent: x1, duration: t1 - t0, ease: 'none', immediateRender: false }, t0); }
function photo(S, src, x, y, w, hh, cap = '') {
  const d = div('photo', S, `<img src="assets/${src}.jpg" alt="">${cap ? `<div class="cap">${cap}</div>` : ''}`);
  d.style.cssText += `left:${x}px;top:${y}px;width:${w}px;height:${hh}px`;
  return d;
}
function lit(sel, at, cls = 'on', off) { // bật trạng thái (class) từ at (tới off nếu có)
  els(sel).forEach((e) => { const base = e.getAttribute('class'); master.set(e, { attr: { class: `${base} ${cls}` } }, at); if (off) master.set(e, { attr: { class: base } }, off); });
}

/* ---------- 1 · MỞ ĐẦU: cảng container về đêm ---------- */
function H(t) {
  const S = sec('h'); show(S, 0);
  const { cam } = camSvg(S, port('pn', NIGHT));
  div('shade', S);
  div('big center l1', S, 'Cảng – nơi hàng hoá <span class="y">không ngừng chuyển động</span>');
  div('big center l2', S, '…và rủi ro rình rập <span class="r">trong từng ca làm việc.</span>');
  wavesOn(S);
  const B = say('h', t, { lead: 1.3, gap: 0.55 });
  const end = B.end + 0.9;
  master.fromTo(cam, { scale: 1.2, xPercent: 3, yPercent: 3 }, { scale: 1.03, xPercent: 0, yPercent: 0, duration: end, ease: 'power1.out' }, 0);
  master.fromTo(S, { opacity: 0 }, { opacity: 1, duration: 1.2, ease: 'none' }, 0);
  // cẩu bờ 1: nhấc container khỏi tàu → chạy về phía bãi → hạ xuống
  tr('#pn-c1-sp', { y: 600 }).to(0.3, 2.3, { y: 420 }, 'io').to(5.4, 2.2, { y: 832 }, 'io');
  tr('#pn-c1-tr', { x: 1560 }).to(2.5, 2.9, { x: 1160 }, 'io');
  tr('#pn-c2-sp', { y: 470 }).to(3.6, 2.4, { y: 590 }, 'io');
  tr('#pn-c2-tr', { x: 1840 }).to(0.6, 3.0, { x: 1660 }, 'io');
  tr('#pn-tk', { x: -700, y: 1060, s: 0.8 }).to(0.2, end, { x: 2100 }, 'lin');
  $$('#h .cone').forEach((c, i) => tr(c).fn(0, end, (u) => ({ o: -0.25 + 0.25 * Math.sin(u * 2.2 + i * 2) })));
  words('#h .l1', B[0].t + 0.1, { stagger: 0.06 });
  words('#h .l2', B[1].t, { stagger: 0.06 });
  cue(0.05, 'waves'); cue(0.5, 'shiphorn'); cue(0.3, 'crane'); cue(2.5, 'crane'); cue(1.6, 'horn'); cue(7.6, 'clang'); cue(B[1].t + 0.2, 'hit');
  return end;
}

/* ---------- 2 · NGUY CƠ (nhịp dồn dập) ---------- */
const HZ = [
  ['NÂNG HẠ', 'Rơi tải · đứt cáp khi nâng hạ hàng hoá'],
  ['XE NÂNG · ĐẦU KÉO', 'Va chạm người đi bộ trong bãi'],
  ['LÀM VIỆC TRÊN CAO', 'Bảo trì cẩu · ngã từ độ cao ≥ 2 m'],
  ['NEO BUỘC', 'Rơi xuống nước nơi mép cầu cảng'],
  ['CHÁY NỔ', 'Kho bãi · hàng nguy hiểm · bến xăng dầu'],
  ['HOÁ CHẤT · KHÍ ĐỘC', 'Hầm hàng, bồn chứa · không gian hạn chế'],
];
function vig(k, inner, defs = '') {
  const S = sec(`r${k}`);
  const ref = camSvg(S, svgWrap(inner, defs));
  div('dim2', S); div('band t', S);
  div('hz', S, `<div class="no">0${k}</div><div><b>${HZ[k - 1][0]}</b><span>${HZ[k - 1][1]}</span></div>`);
  div('hzp', S, Array.from({ length: 6 }, (_, i) => `<i class="${i < k ? 'on' : ''}"></i>`).join(''));
  return { S, ...ref };
}
function hzIn(S, at) {
  master.fromTo($('.hz .no', S), { scale: 0, rotation: -30 }, { scale: 1, rotation: 0, duration: 0.45, ease: 'back.out(2.2)' }, at);
  master.fromTo($('.hz b', S), { x: -40, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.4 }, at + 0.08);
  master.fromTo($('.hz span', S), { x: -30, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.4 }, at + 0.18);
  master.fromTo($('.band', S), { scaleX: 0, transformOrigin: '0% 50%' }, { scaleX: 1, duration: 0.35, ease: 'power2.out' }, at);
  cue(at, 'stamp');
}
const night = (id, a = '#07101D', b = '#1C2E46') => lin(id, [[0, a], [1, b]]);

function R0(t) {
  const S = sec('r0');
  div('big center', S, 'Chỉ một phút <span class="r">lơ là…</span>');
  div('sub center mono', S, '6 NGUY CƠ TAI NẠN THƯỜNG GẶP TẠI CẢNG');
  mark(t, 'downbeat'); mark(t + 0.01, 'sec_tension');
  const B = say('r0', t, { lead: 0.35 });
  words('#r0 .big', t + 0.15, { stagger: 0.08 });
  master.fromTo('#r0 .sub', { autoAlpha: 0, letterSpacing: '0.6em' }, { autoAlpha: 1, letterSpacing: '0.3em', duration: 0.8 }, B.end + 0.1);
  [0.25, 0.75].forEach((k) => { master.fromTo('#r0 .big', { scale: 1 }, { scale: 1.05, duration: 0.09, yoyo: true, repeat: 1, ease: 'power1.out', immediateRender: false }, t + k); redPulse(t + k, 0.55, 0.4); });
  cue(t + 0.25, 'heart'); cue(B.end + 0.1, 'hit');
  return B.end + 1.0;
}
function R1(t) { // cáp đứt, container rơi khỏi khung cẩu
  const truss = []; for (let x = -40; x < 1960; x += 80) truss.push(Ln(x, 112, x + 40, 158, '#8A6A22', 6), Ln(x + 40, 158, x + 80, 112, '#8A6A22', 6));
  const V = vig(1, [R(0, 0, 1920, 1080, 'url(#r1s)'),
    g({ opacity: 0.45 }, containers(-20, 945, 13, 4, 150, 56, NIGHT.cont, 3)),
    R(0, 945, 1920, 135, '#1C2633'), R(0, 943, 1920, 10, 'url(#r1st)'),
    R(-20, 92, 1960, 22, '#C8932B'), R(-20, 156, 1960, 22, '#C8932B'), ...truss,
    R(800, 178, 320, 44, '#7A5A1A', { rx: 6 }), R(900, 222, 120, 50, '#C8932B', { rx: 6 }), R(912, 232, 96, 26, '#FFE9B8', { rx: 4, opacity: 0.85 }),
    h('ellipse', { cx: 960, cy: 985, rx: 420, ry: 42, fill: 'url(#r1st)', opacity: 0.4 }), h('ellipse', { cx: 960, cy: 985, rx: 420, ry: 42, fill: 'none', stroke: '#E5484D', 'stroke-width': 5, 'stroke-dasharray': '18 12' }),
    P('', 'none', { id: 'r1-cl', stroke: '#AEB8C4', 'stroke-width': 7, 'stroke-linecap': 'round' }), P('', 'none', { id: 'r1-cr', stroke: '#AEB8C4', 'stroke-width': 7, 'stroke-linecap': 'round' }),
    g({ id: 'r1-ld', transform: 'translate(1240 520)' }, [container(-560, 0, 560, 210, '#8C3B33'), R(-580, -26, 600, 26, '#F2B632', { rx: 4 }), R(-580, -4, 30, 14, '#7A5A1A'), R(-10, -4, 30, 14, '#7A5A1A')]),
    worker('r1w', { x: 1560, y: 960, s: 1.15 }),
  ].join(''), night('r1s', '#07101D', '#1A2B42') + stripes('r1st', '#FFC21A', '#141414', 14));
  const B = say('r1', t, { lead: 0.35 });
  hzIn(V.S, t + 0.05);
  const snap = Math.max(t + 0.9, B.end - 0.7), fall = snap + 0.42, hit = fall + 0.36;
  const ld = $('#r1-ld'), cl = $('#r1-cl'), crr = $('#r1-cr');
  const st = (tt) => { // vị trí – góc của container theo t
    if (tt < snap) return { x: 1240, y: 520 + Math.sin(tt * 2.2) * 5, r: Math.sin(tt * 2.6) * 1.6 };
    if (tt < fall) { const k = EZ.in(clamp01((tt - snap) / 0.42)); return { x: 1240, y: 520, r: -36 * k }; }
    if (tt < hit) { const k = clamp01((tt - fall) / 0.36); return { x: 1240 + 70 * k, y: 520 + (735 - 520) * k * k, r: -36 + 36 * EZ.out(k) }; }
    const b = tt - hit; return { x: 1310, y: 735 - Math.abs(Math.sin(b * 12)) * 14 * Math.exp(-b * 6), r: -2 * Math.sin(b * 10) * Math.exp(-b * 5) };
  };
  const loc = (s, lx, ly) => { const a = s.r * Math.PI / 180; return [s.x + lx * Math.cos(a) - ly * Math.sin(a), s.y + lx * Math.sin(a) + ly * Math.cos(a)]; };
  UPD.push((tt) => {
    if (!visible(V.S)) return;
    const s = st(tt);
    ld.setAttribute('transform', `translate(${s.x.toFixed(1)} ${s.y.toFixed(1)}) rotate(${s.r.toFixed(2)})`);
    const [lx, ly] = loc(s, -570, -26), [rx, ry] = loc(s, 10, -26);
    if (tt < snap) cl.setAttribute('d', `M880 222 L${lx.toFixed(1)} ${ly.toFixed(1)}`);
    else { const b = tt - snap, wv = Math.sin(b * 30) * 60 * Math.exp(-b * 4); cl.setAttribute('d', `M880 222 Q${(860 + wv).toFixed(1)} 300 ${(830 + wv * 1.5).toFixed(1)} 380`); }
    if (tt < fall) crr.setAttribute('d', `M1040 222 L${rx.toFixed(1)} ${ry.toFixed(1)}`);
    else { const b = tt - fall, wv = Math.sin(b * 28) * 50 * Math.exp(-b * 4); crr.setAttribute('d', `M1040 222 Q${(1060 + wv).toFixed(1)} 300 ${(1080 + wv * 1.4).toFixed(1)} 390`); }
  });
  const w = tr('#r1w', { x: 1560, y: 960, s: 1.15 });
  walk('r1w', t + 0.1, snap, 8, 22); w.to(t + 0.1, snap - t - 0.1, { x: 1330 }, 'lin');
  [['ar l', -160], ['ar r', -150]].forEach(([p, r]) => tr(J('r1w', p)).to(snap + 0.05, 0.2, { r }, 'out'));
  w.to(fall, 0.3, { x: 1520, r: 22 }, 'out').to(hit, 0.35, { x: 1640, r: 78, y: 975 }, 'in');
  puffs(V.cv, 1020, 960, 700, hit, hit + 0.6, { col: '170,160,150', rate: 40, life: 2.2, rise: 60, r: 110, a: 0.5 });
  shakeCam(V.cam, snap, 0.25, 8); shakeCam(V.cam, hit, 0.55, 30); redPulse(hit, 1, 1.0); whiteFlash(hit, 0.3, 0.3);
  cue(t, 'crane'); cue(snap, 'clang'); cue(fall, 'whoosh'); cue(hit, 'clang'); cue(hit + 0.01, 'hit');
  return Math.max(B.end, hit + 0.9) + 0.5;
}
function R2(t) { // xe đầu kéo – xe nâng – người đi bộ
  const V = vig(2, [R(0, 0, 1920, 1080, 'url(#r2s)'),
    containers(60, 780, 5, 3, 150, 52, NIGHT.cont, 5), containers(1180, 780, 5, 3, 150, 52, NIGHT.cont, 9),
    R(0, 780, 1920, 300, '#20262E'), ...Array.from({ length: 12 }, (_, i) => R(i * 170, 880, 90, 8, '#FFC21A', { opacity: 0.8 })),
    ...Array.from({ length: 6 }, (_, i) => R(1020 + i * 36, 790, 20, 280, '#E8EEF4', { opacity: 0.55 })),
    g({ id: 'r2-fk', transform: 'translate(1700 900) scale(.8)' }, forklift(0, 0, '#FFC21A')),
    g({ id: 'r2-tk', transform: 'translate(-1000 1010)' }, [P('M600 -110 L1150 -230 L1150 40 L600 -60 Z', '#FFF2C4', { opacity: 0.22 }), truck(0, 0, '#E5484D', '#2F7DB8')]),
    worker('r2w', { x: 1140, y: 1010, s: 1.2 }),
    g({ id: 'r2-wt', transform: 'translate(1140 560)' }, warnTri(0, 0, 1.3)),
  ].join(''), night('r2s', '#07101D', '#16263A'));
  const B = say('r2', t, { lead: 0.35 });
  hzIn(V.S, t + 0.05);
  const stop = Math.max(t + 1.5, B.end - 0.6);
  tr('#r2-tk', { x: -1000, y: 1010 }).to(stop - 1.5, 1.5, { x: 340 }, 'out');
  tr('#r2-fk', { x: 1700, y: 900, s: 0.8 }).to(t, 2.2, { x: 1450 }, 'io');
  const w = tr('#r2w', { x: 1140, y: 1010, s: 1.2 });
  walk('r2w', t, stop - 0.6, 8, 22); w.to(t, stop - 0.6 - t, { x: 1100 }, 'lin');
  w.to(stop - 0.55, 0.05, { sx: -1 }, 'lin').to(stop - 0.5, 0.3, { x: 1150, r: 10 }, 'out');
  [['ar l', -150], ['ar r', -165]].forEach(([p, r]) => tr(J('r2w', p)).to(stop - 0.5, 0.25, { r }, 'out'));
  tr('#r2-wt', { x: 1140, y: 560, s: 0 }).to(stop - 0.2, 0.4, { s: 1 }, 'back');
  shakeCam(V.cam, stop, 0.35, 12); redPulse(stop, 0.8, 0.7);
  cue(stop - 1.2, 'horn'); cue(stop - 0.65, 'screech');
  return Math.max(B.end, stop + 0.8) + 0.5;
}
function R3(t) { // ngã cao khi bảo trì cần cẩu
  const tw = []; for (let x = -60; x < 1980; x += 130) tw.push(Ln(x, 436, x + 65, 560, '#8A6A22', 10), Ln(x + 65, 560, x + 130, 436, '#8A6A22', 10));
  const posts = []; for (let x = 20; x < 1960; x += 120) if (x < 1000 || x > 1330) posts.push(Ln(x, 330, x, 416, '#AEB8C4', 6));
  const V = vig(3, [R(0, 0, 1920, 1080, 'url(#r3s)'),
    g({ opacity: 0.5 }, containers(0, 1010, 14, 2, 140, 50, NIGHT.cont, 7)), R(0, 1000, 1920, 80, '#1C2633'),
    ...tw, R(-20, 416, 1960, 26, '#C8932B'), R(-20, 556, 1960, 26, '#C8932B'),
    Ln(-20, 336, 1000, 336, '#AEB8C4', 6), Ln(1330, 336, 1960, 336, '#AEB8C4', 6), ...posts,
    P('M1000 336 L1060 360 M1330 336 L1280 366', 'none', { stroke: '#AEB8C4', 'stroke-width': 6 }),
    g({ id: 'r3-dm' }, [Ln(1640, 446, 1640, 998, '#FFC21A', 5, { 'stroke-dasharray': '16 10' }), P('M1640 446 l-16 28 l32 0 z', '#FFC21A'), P('M1640 998 l-16 -28 l32 0 z', '#FFC21A'),
      R(1580, 680, 120, 64, '#FFC21A', { rx: 12 }), T(1640, 724, '≥ 2 m', { 'text-anchor': 'middle', 'font-size': 36, 'font-weight': 900, fill: '#141414', 'font-family': 'Be Vietnam Pro' })]),
    worker('r3w', { x: 640, y: 416, s: 1.1, tool: R(-6, 66, 34, 14, '#3A3F47', { rx: 4 }) }),
  ].join(''), night('r3s', '#081120', '#1B2D46'));
  const B = say('r3', t, { lead: 0.35 });
  hzIn(V.S, t + 0.05);
  const k0 = Math.max(t + 1.1, B.end - 0.9), w = tr('#r3w', { x: 640, y: 416, s: 1.1 });
  walk('r3w', t + 0.1, k0, 8, 24);
  w.to(t + 0.1, k0 - t - 0.1, { x: 1140 }, 'lin');
  w.to(k0, 0.22, { r: 28, x: 1170 }, 'in').to(k0 + 0.22, 0.75, { y: 1320, r: 110, x: 1230 }, 'in');
  [['ar l', -165], ['ar r', -150]].forEach(([p, r]) => tr(J('r3w', p)).to(k0, 0.2, { r }, 'out'));
  master.fromTo('#r3-dm', { opacity: 0 }, { opacity: 1, duration: 0.3 }, t + 0.5);
  shakeCam(V.cam, k0, 0.35, 12); redPulse(k0 + 0.85, 1, 0.9); shakeCam(V.cam, k0 + 0.85, 0.5, 24);
  cue(t + 0.1, 'steps'); cue(k0, 'clang'); cue(k0 + 0.2, 'whoosh'); cue(k0 + 0.85, 'hit');
  return Math.max(B.end, k0 + 1.2) + 0.5;
}
function R4(t) { // rơi xuống nước khi buộc dây tàu
  const V = vig(4, [R(0, 0, 1920, 1080, 'url(#r4s)'),
    P('M0 560 L300 540 L620 556 L900 530 L1200 548 L1920 520 L1920 700 L0 700 Z', '#1B2A40'),
    P('M1120 240 L1960 240 L1960 760 L1180 760 Q1120 520 1120 240 Z', '#2E3F55'), P('M1150 640 L1960 640 L1960 760 L1180 760 Z', '#7A2A2C'), R(1120, 228, 840, 16, '#24354A'), C(1236, 420, 14, '#1A2533'),
    ...[0, 1, 2].map((k) => container(1300 + k * 200, 130, 190, 98, NIGHT.cont[k + 1])),
    R(900, 690, 1020, 390, '#123150'),
    g({ class: 'sea' }, Array.from({ length: 5 }, (_, i) => P('', 'none', { class: 'wv', 'data-y': 720 + i * 70, 'data-a': 7 + i * 2, stroke: 'rgba(150,200,240,.3)', 'stroke-width': 3 })).join('')),
    R(-10, 640, 910, 440, '#5B6675'), R(-10, 640, 910, 14, 'url(#r4st)'), ...[120, 360, 600].map((x) => Ln(x, 660, x, 1080, 'rgba(0,0,0,.18)', 3)),
    bollard(760, 642, '#232B36'),
    P('', 'none', { id: 'r4-rp', stroke: '#E9D9A6', 'stroke-width': 9, 'stroke-linecap': 'round' }),
    worker('r4w', { x: 850, y: 640, s: 1.1 }),
  ].join(''), night('r4s', '#0B1626', '#30405C') + stripes('r4st', '#FFC21A', '#141414', 10));
  wavesOn(V.S);
  const B = say('r4', t, { lead: 0.35 });
  hzIn(V.S, t + 0.05);
  const snap = Math.max(t + 1.05, B.end - 0.9), rp = $('#r4-rp');
  UPD.push((tt) => { if (!visible(V.S)) return; const k = clamp01((tt - snap) / 0.12), wob = tt < snap ? Math.sin(tt * 6) * 14 : Math.sin((tt - snap) * 40) * 18 * Math.exp(-(tt - snap) * 5); const cy = 690 - 200 * k + wob; rp.setAttribute('d', `M760 610 Q1000 ${cy.toFixed(1)} 1236 420`); });
  const w = tr('#r4w', { x: 850, y: 640, s: 1.1 });
  [['ar l', -70], ['ar r', -62]].forEach(([p, r]) => tr(J('r4w', p), { r }).fn(t, snap, (u) => ({ r: Math.sin(u * 6) * 8 })));
  w.to(t, 0.6, { r: -10 }, 'out');
  w.to(snap, 0.35, { r: 38, x: 945 }, 'in').to(snap + 0.35, 0.4, { y: 800, x: 1010, r: 85 }, 'in').to(snap + 0.72, 0.12, { o: 0 }, 'lin');
  [['ar l', -170], ['ar r', -150]].forEach(([p, r]) => tr(J('r4w', p)).to(snap + 0.05, 0.2, { r }, 'out'));
  splash(V.cv, 1010, 700, snap + 0.72, { n: 90 });
  shakeCam(V.cam, snap, 0.3, 10); redPulse(snap + 0.75, 0.8, 0.8);
  cue(t + 0.1, 'waves'); cue(snap, 'whoosh'); cue(snap + 0.72, 'splash');
  return Math.max(B.end, snap + 1.3) + 0.5;
}
function R5(t) { // cháy nổ: hàn cắt cạnh container hàng nguy hiểm, phuy xăng dầu
  const vap = [1450, 1590].map((x, i) => g({ class: 'vap', opacity: 0.5 }, [0, 1, 2].map((k) => P(`M${x - 24 + k * 24} 770 q14 -24 0 -48 q-14 -24 0 -48`, 'none', { stroke: '#B9E07A', 'stroke-width': 5, 'stroke-linecap': 'round' })).join(''))).join('');
  const V = vig(5, [R(0, 0, 1920, 1080, 'url(#r5s)'),
    P('M0 520 L260 520 L260 360 L520 360 L520 520 L1920 520 L1920 900 L0 900 Z', '#141E2C'),
    R(0, 900, 1920, 180, '#2E3B4C'), ...Array.from({ length: 16 }, (_, i) => R(i * 125, 820, 10, 80, '#3B4A5E')), R(0, 816, 1920, 10, '#3B4A5E'),
    R(760, 640, 46, 260, '#7B8FA8'),
    g({ id: 'r5-tg' }, [container(1040, 560, 300, 150, '#8C3B33'), container(1040, 400, 300, 150, '#2E5D86'), placard(1190, 635, 0.9), placard(1190, 475, 0.75), drum(1450, 900, '#3D6B4E'), drum(1590, 900, '#8C6A2C'), drum(1520, 780, '#5C6B7A'), vap]),
    worker('r5w', { x: 600, y: 900, s: 1.15, mask: true, glove: '#5A4632' }),
  ].join(''), night('r5s', '#06090F', '#172133'));
  const B = say('r5', t, { lead: 0.35 });
  hzIn(V.S, t + 0.05);
  [['ar l', -78], ['ar r', -70]].forEach(([p, r]) => tr(J('r5w', p), { r }));
  const boom = Math.max(t + 1.45, B.end - 0.6);
  sparks(V.cv, 770, 760, t, boom - 0.05, { seed: 6, a: -0.25, spread: 1.0, v: 760, rate: 110, life: 0.9, g: 700 });
  $$('#r5 .vap').forEach((v, i) => tr(v, { o: 0.4 }).fn(t, boom, (u) => ({ y: -((u * 40 + i * 20) % 40), o: 0.3 * Math.sin(u * 5 + i) })));
  blast(V.cv, 1380, 760, boom, { r: 1000, life: 1.4 });
  tr('#r5-tg').to(boom + 0.05, 0.3, { o: 0.15 }, 'lin');
  tr('#r5w', { x: 600, y: 900, s: 1.15 }).to(boom, 0.35, { x: 520, r: -20 }, 'out');
  whiteFlash(boom, 0.9, 0.6); shakeCam(V.cam, boom, 0.7, 34); redPulse(boom + 0.2, 0.9, 1.2);
  cue(t, 'weld'); cue(boom, 'boom');
  return Math.max(B.end, boom + 1.1) + 0.5;
}
function R6(t) { // ngạt khí, khí độc trong hầm hàng / bồn chứa
  const rungs = []; for (let y = 290; y < 940; y += 60) rungs.push(Ln(520, y, 600, y, '#8A97A6', 6));
  const rivets = []; for (let x = 40; x < 1920; x += 120) rivets.push(C(x, 150, 5, '#2A3746'), C(x, 1010, 5, '#2A3746'));
  const V = vig(6, [R(0, 0, 1920, 1080, '#1B2633'), ...rivets,
    R(220, 240, 1280, 720, 'url(#r6in)', { rx: 40, stroke: '#3A4A5E', 'stroke-width': 26 }),
    P('M470 240 L650 240 L900 960 L240 960 Z', '#CFE3FF', { opacity: 0.08 }),
    h('ellipse', { cx: 560, cy: 236, rx: 96, ry: 22, fill: '#05080D' }),
    Ln(520, 240, 520, 940, '#8A97A6', 7), Ln(600, 240, 600, 940, '#8A97A6', 7), ...rungs,
    P('M990 820 L1420 700 L1420 950 Z', '#FFF0B8', { id: 'r6-bm', opacity: 0.22 }),
    worker('r6w', { x: 930, y: 960, s: 1.15, tool: R(-6, 66, 30, 14, '#3A3F47', { rx: 4 }) }),
  ].join(''), lin('r6in', [[0, '#0A0F16'], [1, '#141E2A']]));
  const gauge = div('gauge', V.S, h('svg', { viewBox: '-150 -150 300 300' }, [C(0, 0, 140, '#0E1622', { stroke: '#E8EEF4', 'stroke-width': 6 }),
    P('M-99 99 A140 140 0 0 1 -99 -99', 'none', { stroke: '#22C55E', 'stroke-width': 18, transform: 'scale(.8)' }), P('M-99 -99 A140 140 0 0 1 99 -99', 'none', { stroke: '#F5A524', 'stroke-width': 18, transform: 'scale(.8)' }), P('M99 -99 A140 140 0 0 1 99 99', 'none', { stroke: '#E5484D', 'stroke-width': 18, transform: 'scale(.8)' }),
    T(0, 64, 'H₂S', { 'text-anchor': 'middle', 'font-size': 48, 'font-weight': 900, fill: '#fff', 'font-family': 'Be Vietnam Pro' }),
    g({ id: 'r6-nd' }, [P('M-7 0 L0 -112 L7 0 Z', '#FFC21A'), C(0, 0, 14, '#FFC21A')]),
    g({ id: 'r6-lb', opacity: 0 }, [R(-110, 92, 220, 40, '#E5484D', { rx: 10 }), T(0, 120, 'KHÍ ĐỘC', { 'text-anchor': 'middle', 'font-size': 24, 'font-weight': 900, fill: '#fff', 'font-family': 'Be Vietnam Pro' })])].join('')));
  const B = say('r6', t, { lead: 0.35 });
  hzIn(V.S, t + 0.05);
  const z = Math.max(t + 1.9, B.end - 0.4);
  master.fromTo(gauge, { scale: 0.6, autoAlpha: 0 }, { scale: 1, autoAlpha: 1, duration: 0.4, ease: 'back.out(2)' }, t + 0.3);
  puffs(V.cv, 960, 950, 1100, t, z + 1.6, { col: '175,205,70', rate: 16, life: 3.2, rise: 70, r: 90, a: 0.42 });
  tr('#r6-nd', { r: -60 }).to(t + 0.4, z - t - 0.3, { r: 75 }, 'in').fn(z, z + 1.6, (u) => ({ r: Math.sin(u * 30) * 3 }));
  const lb = tr('#r6-lb', { o: 0 }); for (let k = 0; k < 6; k++) lb.set(z - 0.2 + k * 0.3, { o: k % 2 ? 0.25 : 1 });
  tr('#r6-bm', { o: 0.22 }).fn(t, z, (u) => ({ o: 0.06 * Math.sin(u * 13) })).to(z, 0.4, { o: 0 }, 'lin');
  const w = tr('#r6w', { x: 930, y: 960, s: 1.15 });
  tr(J('r6w', 'ar r'), { r: -80 });
  w.to(t + 1.0, 0.4, { r: -6, y: 965 }, 'io').to(z, 0.7, { r: -84, x: 900 }, 'in');
  redPulse(z, 0.7, 0.6); redPulse(z + 0.7, 0.9, 0.9); shakeCam(V.cam, z + 0.7, 0.3, 10);
  cue(t + 0.4, 'heart'); cue(z - 0.2, 'alarm'); cue(z + 0.7, 'hit');
  return Math.max(B.end, z + 1.0) + 0.5;
}
// hình ảnh thực tế + yêu cầu của luật
function RX(t) {
  const S = sec('rx');
  const PH = [['rk_crane', 'Nâng hạ'], ['rk_fork', 'Xe nâng · đầu kéo'], ['rk_height', 'Làm việc trên cao'], ['rk_moor', 'Neo buộc'], ['ph_fire', 'Cháy nổ'], ['rk_chem', 'Hoá chất · khí độc']];
  const phs = PH.map(([f, c], i) => { const d = div('ph', S, `<img src="assets/${f}.jpg" alt=""><b><em>0${i + 1}</em>${c}</b>`); d.style.left = `${60 + (i % 3) * 620}px`; d.style.top = `${150 + Math.floor(i / 3) * 370}px`; return d; });
  div('veil', S);
  div('law', S, `<small>${ICON('scale')}LUẬT AN TOÀN, VỆ SINH LAO ĐỘNG 2015 · ĐIỀU 14</small><h2>Người lao động <span style="color:#FFD36B">phải được huấn luyện</span></h2>`);
  div('tl3', S, '<div class="ln"><i></i></div>' + [['user-plus', 'Khi tuyển dụng'], ['clipboard-check', 'Trước khi giao việc'], ['refresh-cw', 'Định kỳ']].map(([ic, b], i) => `<div class="st" style="left:${i * 600}px"><div class="bx">${ICON(ic)}</div><b>${b}</b></div>`).join(''));
  div('warn', S, `<span class="k">${ICON('gavel')}Thiếu huấn luyện = vi phạm</span><span>${ICON('banknote')}Bị xử phạt</span><span>${ICON('scale')}Tăng trách nhiệm khi có tai nạn</span>`);
  phs.forEach((p, i) => { master.fromTo(p, { scale: 0.7, autoAlpha: 0 }, { scale: 1, autoAlpha: 1, duration: 0.45, ease: 'back.out(1.6)' }, t + 0.1 + i * 0.12); cue(t + 0.1 + i * 0.12, 'tick'); kb($('img', p), t, t + 14, 1.18, 1.02); });
  const B = say('rx', t + 1.4, { lead: 0.4, gap: 0.45 });
  const a = B[0].t - 0.45;
  master.to(phs, { scale: 0.92, filter: 'blur(6px)', duration: 0.6, ease: 'power2.inOut' }, a);
  master.fromTo('#rx .veil', { opacity: 0 }, { opacity: 1, duration: 0.6 }, a);
  master.fromTo('#rx .law', { y: 30, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.6 }, a + 0.2);
  up('#rx .st', a + 0.4, { stagger: 0.12 });
  master.fromTo('#rx .tl3 .ln i', { scaleX: 0 }, { scaleX: 1, duration: B.at(0, 'định kỳ') - B.at(0, 'khi tuyển dụng'), ease: 'none' }, B.at(0, 'khi tuyển dụng'));
  $$('#rx .st').forEach((s, i) => { const k = B.at(0, ['khi tuyển dụng', 'trước khi giao việc', 'định kỳ'][i]) - 0.1; lit(s, k); master.fromTo($('.bx', s), { scale: 1 }, { scale: 1.15, duration: 0.15, yoyo: true, repeat: 1, immediateRender: false }, k); cue(k, 'ding'); });
  $$('#rx .warn span').forEach((s, i) => { const k = B.at(1, ['Thiếu huấn luyện', 'bị xử phạt', 'tăng trách nhiệm'][i]) - 0.15; master.fromTo(s, { scale: 0.6, autoAlpha: 0 }, { scale: 1, autoAlpha: 1, duration: 0.4, ease: 'back.out(2)' }, k); cue(k, 'stamp'); });
  redPulse(B.at(1, 'vi phạm'), 0.5, 0.8);
  return B.end + 1.3;
}

/* ---------- 3 · DAKO xuất hiện ---------- */
function Tn(t) {
  const S = sec('t');
  const ph = div('ph', S, '<img src="assets/hero.jpg" alt="">');
  div('vig', S);
  const cam = div('cam', S); const cv = document.createElement('canvas'); cv.width = 1920; cv.height = 1080; cam.appendChild(cv);
  const ring = div('ring', S); const lg = div('lg', S, '<img src="assets/logo.png" alt="" style="width:100%;height:100%">');
  div('nm center', S, 'DAKO'); div('nm2 center', S, 'CÔNG TY CỔ PHẦN KỸ THUẬT HÀNG HẢI DAKO');
  div('tg center', S, 'Đối tác huấn luyện an toàn <span class="y">của doanh nghiệp cảng</span>');
  const B = say('t', t, { lead: 1.35 });
  const end = B.end + 1.5, hit = t + 0.55;
  mark(hit, 'sec_main');
  kb($('img', ph), t, end, 1.25, 1.04);
  master.fromTo(ph, { opacity: 0 }, { opacity: 1, duration: 0.9, ease: 'none' }, t);
  pfx(cv, t, end, (gx, tt) => { // bụi vàng bay lên
    for (let i = 0; i < 70; i++) {
      const life = 4 + 3 * hash(i, 2), ph0 = hash(i, 3) * life, age = ((tt - t + ph0) % life), k = age / life;
      const x = hash(i, 4) * 1920 + Math.sin(age * 0.8 + i) * 30, y = 1100 - k * 900 * (0.6 + 0.6 * hash(i, 5));
      gx.fillStyle = `rgba(255,214,120,${(0.65 * Math.sin(Math.PI * k)).toFixed(3)})`;
      gx.beginPath(); gx.arc(x, y, 1.5 + 2.5 * hash(i, 6), 0, 6.283); gx.fill();
    }
  });
  master.fromTo(ring, { scale: 0.2, autoAlpha: 0, rotation: -90 }, { scale: 1, autoAlpha: 1, rotation: 0, duration: 0.9, ease: 'expo.out' }, hit - 0.1);
  master.fromTo(lg, { scale: 0.4, autoAlpha: 0 }, { scale: 1, autoAlpha: 1, duration: 0.8, ease: 'back.out(1.7)' }, hit);
  master.fromTo(ring, { boxShadow: '0 0 60px rgba(242,182,50,.6), inset 0 0 40px rgba(242,182,50,.35)' }, { boxShadow: '0 0 160px rgba(242,182,50,.9), inset 0 0 60px rgba(242,182,50,.5)', duration: 0.5, yoyo: true, repeat: 1, immediateRender: false }, hit + 0.2);
  master.fromTo('#t .nm', { autoAlpha: 0, letterSpacing: '0.5em' }, { autoAlpha: 1, letterSpacing: '0.12em', duration: 1.0, ease: 'power3.out' }, hit + 0.35);
  master.fromTo('#t .nm2', { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.6 }, hit + 0.7);
  words('#t .tg', B[0].t + 0.2, { stagger: 0.06 });
  whiteFlash(hit, 0.5, 0.6);
  cue(hit, 'ding');
  return end;
}

/* ---------- 4 · HỒ SƠ NĂNG LỰC ---------- */
function Pf(t) {
  const S = sec('p');
  div('kk', S, 'VỀ DAKO · HỒ SƠ NĂNG LỰC');
  div('hd', S, 'Công ty Cổ phần Kỹ thuật<br>Hàng hải <span class="y">DAKO</span>').style.fontSize = '54px';
  const CAP = [['graduation-cap', 'Huấn luyện ATVSLĐ đủ 6 nhóm', 'Cấp GCN, Thẻ an toàn, sổ theo dõi đúng quy định'], ['flame', 'PCCC, sơ cấp cứu, ứng phó sự cố', 'Lý thuyết gắn thực hành, diễn tập tại hiện trường'],
    ['gauge', 'Kiểm định, quan trắc môi trường lao động', 'Dịch vụ đi kèm cho thiết bị nghiêm ngặt'], ['anchor', 'Nền tảng kỹ thuật hàng hải', 'Am hiểu tàu, thiết bị và quy trình khai thác cảng']];
  div('cap4', S, CAP.map(([ic, b, s]) => `<div class="row">${ICON(ic)}<div><b>${b}</b><span>${s}</span></div></div>`).join('')).style.top = '330px';
  const st = div('stats', S, [['2016', 'năm thành lập'], ['03', 'văn phòng'], ['6/6', 'nhóm ATVSLĐ'], ['05', 'loại hình cảng']].map(([b, s]) => `<div><b>${b}</b><span>${s}</span></div>`).join(''));
  st.style.top = '800px';
  const p1 = photo(S, 'ph_crane', 1010, 110, 800, 520, 'Nền tảng kỹ thuật hàng hải');
  const p2 = photo(S, 'ph_cpr', 1010, 650, 390, 340, 'Thực hành CPR – AED');
  const p3 = photo(S, 'ph_fire', 1420, 650, 390, 340, 'Diễn tập chữa cháy');
  const B = say('p', t, { lead: 0.6, gap: 0.4 });
  const end = B.end + 1.0;
  kicker('#p .kk', t + 0.1); words('#p .hd', t + 0.2);
  [p1, p2, p3].forEach((p, i) => { master.fromTo(p, { y: 60, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.8, ease: 'power3.out' }, t + 0.3 + i * 0.18); kb($('img', p), t, end, 1.16, 1.0, i ? 0 : 3, 0); });
  const sts = $$('#p .stats div'), sk = [B.at(0, 'thành lập'), B.at(0, 'có văn phòng'), B.at(1, 'đủ sáu nhóm'), B.at(1, 'đủ sáu nhóm') + 0.35];
  sts.forEach((d, i) => { master.fromTo(d, { y: 40, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.5, ease: 'back.out(1.6)' }, sk[i] - 0.2); cue(sk[i] - 0.2, 'pop'); });
  counter('#p .stats div:nth-child(1) b', 1990, 2016, sk[0] - 0.2, 1.0);
  counter('#p .stats div:nth-child(2) b', 0, 3, sk[1] - 0.2, 0.6, (v) => `0${Math.round(v)}`);
  const rows = $$('#p .cap4 .row'), rk = [B.at(1, 'tổ chức huấn luyện'), B.at(1, 'phòng cháy'), B.at(2, 'kiểm định'), B.at(2, 'trên nền tảng')];
  rows.forEach((r, i) => { master.fromTo(r, { x: -50, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.55, ease: 'power3.out' }, rk[i] - 0.25); lit(r, rk[i] - 0.25, 'on', i < 3 ? rk[i + 1] - 0.25 : end); cue(rk[i] - 0.25, 'swish'); });
  return end;
}

/* ---------- 5 · PHÁP LÝ ---------- */
function Lg(t) {
  const S = sec('l');
  div('kk', S, 'PHÁP LÝ DOANH NGHIỆP');
  const h1 = div('hd', S, 'Hoạt động <span class="y">đúng giấy phép</span>, đúng ngành nghề');
  const h2 = div('hd', S, 'Sáu trụ cột pháp lý <span class="y">DAKO bám sát</span>');
  const docs = ['doc1', 'doc2', 'doc3'].map((f, i) => { const d = div('doc', S, `<img src="assets/${f}.jpg" alt="">`); d.style.left = `${130 + i * 250}px`; d.style.top = `${330 + (i === 1 ? -20 : 10)}px`; return d; });
  const info = div('pn info', S, `<div class="r"><small>MÃ SỐ DOANH NGHIỆP</small><b>0313642407</b></div><div class="r"><small>ĐĂNG KÝ LẦN ĐẦU</small><b>29/01/2016 · TP. Hồ Chí Minh</b></div>
    <div class="r"><small>NGÀNH NGHỀ</small><b><span class="nn"><em>7490</em>Huấn luyện ATVSLĐ</span><span class="nn"><em>8559</em>Huấn luyện PCCC, sơ cứu</span><span class="nn"><em>8299</em>Kiểm định thiết bị</span></b></div>`);
  const PL = [['shield-check', 'An toàn, vệ sinh lao động', 'Luật ATVSLĐ 2015 · NĐ 44/2016 (sđ 2018, 2023) · TT 06/2020 · TT 36/2019'], ['flame', 'PCCC & cứu nạn, cứu hộ', 'Luật PCCC & CNCH số 55/2024/QH15 · NĐ 105/2025/NĐ-CP'],
    ['heart-pulse', 'Sơ cứu, cấp cứu', 'TT 19/2016/TT-BYT: huấn luyện người lao động và lực lượng sơ cứu'], ['flask-conical', 'Hoá chất', 'Luật Hoá chất số 69/2025/QH15 · NĐ 25/2026/NĐ-CP'],
    ['anchor', 'Hàng hải & cảng biển', 'Bộ luật Hàng hải 2015 · ISPS: TT 27/2011 (sđ TT 03/2024) · Bộ luật IMDG'], ['ship', 'Thuỷ nội địa · ICD · cảng cá', 'NĐ 08/2021 · TT 64/2024 · NĐ 38/2017 · Luật Thuỷ sản 2017']];
  const pil = PL.map(([ic, b, s], i) => { const d = div('pn pil', S, `${ICON(ic)}<b>${b}</b><span>${s}</span>`); d.style.left = `${120 + (i % 3) * 570}px`; d.style.top = `${300 + Math.floor(i / 3) * 290}px`; return d; });
  const B = say('l', t, { lead: 0.6, gap: 0.5 });
  const end = B.end + 1.1;
  kicker('#l .kk', t + 0.1); words(h1, t + 0.2);
  docs.forEach((d, i) => { const r = [-7, 0, 7][i]; master.fromTo(d, { y: 120, rotation: 0, autoAlpha: 0 }, { y: 0, rotation: r, autoAlpha: 1, duration: 0.8, ease: 'power3.out' }, t + 0.3 + i * 0.15); cue(t + 0.3 + i * 0.15, 'swish'); });
  master.fromTo(info, { x: 60, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.7 }, t + 0.6);
  $$('#l .nn').forEach((n, i) => lit(n, B.at(0, ['huấn luyện an toàn', 'phòng cháy', 'kiểm định'][i]) - 0.15));
  const sw = B[1].t - 0.6;
  master.to([...docs, info], { y: -60, autoAlpha: 0, duration: 0.45, stagger: 0.05, ease: 'power2.in' }, sw);
  master.to(h1, { autoAlpha: 0, y: -20, duration: 0.3 }, sw);
  words(h2, sw + 0.3);
  pil.forEach((d, i) => { master.fromTo(d, { y: 50, autoAlpha: 0, scale: 0.94 }, { y: 0, autoAlpha: 1, scale: 1, duration: 0.5, ease: 'back.out(1.5)' }, sw + 0.35 + i * 0.08); });
  const pk = ['an toàn lao động', 'phòng cháy', 'sơ cứu', 'hoá chất', 'hàng hải', 'thuỷ nội địa'].map((p) => B.at(1, p) - 0.15);
  pil.forEach((d, i) => { lit(d, pk[i], 'on', i < 5 ? pk[i + 1] : end); cue(pk[i], 'tick'); });
  return end;
}

/* ---------- 6 · 5 LOẠI CẢNG ---------- */
const PORTS = [
  ['port1', 'CẢNG BIỂN', 'Container, tổng hợp, hàng rời, hàng lỏng', ['Container', 'Tổng hợp', 'Hàng rời', 'Hàng lỏng'],
    [['construction', 'Vận hành cẩu bờ STS, cẩu khung RTG/RMG', '24 giờ', 'cẩu bờ'], ['forklift', 'Xe nâng hàng, reach stacker', '24 giờ', 'xe nâng'], ['link', 'Móc cáp, buộc hàng, tín hiệu cẩu', '24 giờ', 'xếp dỡ'],
      ['container', 'Chằng buộc container (lashing)', '16 giờ', 'chằng buộc'], ['triangle-alert', 'Hàng nguy hiểm IMDG', '16 giờ', 'hàng nguy hiểm'], ['shield', 'An ninh cảng biển (ISPS)', '3 ngày', 'an ninh']]],
  ['port2', 'CẢNG THUỶ NỘI ĐỊA', 'Bến sông, sà lan, VLXD, xăng dầu', ['Hàng tổng hợp, VLXD', 'Container sà lan', 'Xăng dầu, hoá chất', 'Hành khách, phà'],
    [['construction', 'Vận hành cần trục, cẩu nổi, cổng trục', '24 giờ', 'cần trục'], ['anchor', 'Neo buộc, cập bến; an toàn ván cầu', '8 giờ', 'buộc dây'], ['life-buoy', 'Làm việc sát mép nước, cứu đuối', '8 giờ', 'sát mép nước'],
      ['fuel', 'An toàn phương tiện chở xăng dầu', '45 giờ', 'phương tiện'], ['droplets', 'Ứng phó tràn dầu tại bến', '8 giờ', null]]],
  ['port3', 'CẢNG CẠN ICD', 'Bãi container, kho CFS, depot', ['ICD gắn cảng biển', 'ICD đường sắt', 'Kho CFS, ngoại quan', 'Depot container'],
    [['forklift', 'Vận hành reach stacker, xe nâng vỏ', '24 giờ', 'xe nâng'], ['warehouse', 'Xe nâng kho CFS, kho ngoại quan', '24 giờ', 'kho hàng lẻ'], ['package-open', 'Đóng, rút hàng container an toàn', '8 giờ', 'đóng rút'],
      ['wind', 'Container hun trùng: đo khí trước khi mở', '8 giờ', 'kiểm tra khí độc'], ['triangle-alert', 'Hàng nguy hiểm trong container (IMDG)', '16 giờ', null]]],
  ['port4', 'CẢNG CHUYÊN DÙNG', 'Xăng dầu, khí, hoá chất, than', ['Xăng dầu, LPG, LNG', 'Hoá chất', 'Than, quặng, clinker', 'Cảng nhà máy, đóng tàu'],
    [['fuel', 'Cần xuất nhập, bơm, đường ống', '24 giờ', 'xăng dầu'], ['flask-conical', 'Huấn luyện an toàn hoá chất', '≥ 8 giờ', 'hoá chất,'], ['box', 'Không gian hạn chế: bồn, silo, hầm than', '24 giờ', 'không gian'],
      ['flame', 'Làm việc nóng, kiểm soát nguồn lửa', '8 giờ', 'làm việc nóng'], ['siren', 'Ứng phó sự cố hoá chất, tràn dầu', '8 giờ', 'ứng phó']]],
  ['port5', 'CẢNG CÁ', 'Cảng cá, kho lạnh, chợ đấu giá', ['Cảng cá loại I', 'Loại II, III', 'Neo đậu tránh bão', 'Cảng cá chỉ định (IUU)'],
    [['snowflake', 'Vận hành hệ thống lạnh, máy đá NH₃', '24 giờ', 'kho lạnh'], ['fish', 'Bốc xếp thủ công an toàn, chống trơn trượt', '8 giờ', 'bốc xếp'], ['zap', 'An toàn điện trong môi trường ẩm ướt', '24 giờ', 'an toàn điện'],
      ['wind', 'Ứng phó rò rỉ NH₃, cứu người trong kho lạnh', '8 giờ', null], ['life-buoy', 'Làm việc sát mép nước, cứu đuối', '8 giờ', null]]],
];
function Cp(t) {
  const S = sec('c');
  div('kk', S, 'DANH MỤC LOẠI CẢNG');
  div('hd', S, '5 loại hình cảng – <span class="y">5 bộ giải pháp đào tạo</span>');
  const cards = PORTS.map(([f, nm, sub], i) => { const d = div('pc', S, `<img src="assets/${f}.jpg" alt=""><div class="tx"><em>0${i + 1}</em><b>${nm}</b><span>${sub}</span></div>`); d.style.left = `${120 + i * 340}px`; return d; });
  const full = PORTS.map(([f, nm, , ty, cs], i) => div('full', S, `<div class="in"><img src="assets/${f}.jpg" alt=""><div class="gr"></div><div class="no">0${i + 1}</div><div class="kp">LOẠI CẢNG 0${i + 1}</div><div class="nm">${nm}</div>
    <div class="ty">${ty.map((x) => `<span>${x}</span>`).join('')}</div><div class="cs">${cs.map(([ic, b, hh]) => `<div><div class="chip">${ICON(ic)}${b}<em>${hh}</em></div></div>`).join('')}</div></div>`));
  const tabs = div('tabs', S, PORTS.map(([, nm], i) => `<span><em>${i + 1}</em>${['Cảng biển', 'Thuỷ nội địa', 'Cảng cạn ICD', 'Chuyên dùng', 'Cảng cá'][i]}</span>`).join(''));
  const B = say('c', t, { lead: 0.6, gap: 0.55 });
  const end = B.end + 1.2;
  kicker('#c .kk', t + 0.1); words('#c .hd', t + 0.2);
  cards.forEach((c, i) => { master.fromTo(c, { y: 120, autoAlpha: 0, scale: 0.9 }, { y: 0, autoAlpha: 1, scale: 1, duration: 0.8, ease: 'power3.out' }, t + 0.4 + i * 0.12); kb($('img', c), t, B[1].t, 1.2, 1.05); cue(t + 0.4 + i * 0.12, 'tick'); });
  show(tabs, B[1].t - 0.5); master.fromTo(tabs, { y: -30, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.5 }, B[1].t - 0.5);
  const tb = $$('span', tabs);
  full.forEach((F, i) => {
    const a = B[i + 1].t - 0.55, z = i < 4 ? B[i + 2].t - 0.55 : end;
    const L = 120 + i * 340;
    show(F, a);
    // ô ảnh của thẻ nở ra thành toàn màn hình: khung (overflow hidden) lớn dần, nội dung giữ nguyên toạ độ màn hình
    const inr = $('.in', F), bx = { l: L, t: 330, w: 320, h: 560, r: 22 };
    const app = () => { F.style.left = `${bx.l}px`; F.style.top = `${bx.t}px`; F.style.width = `${bx.w}px`; F.style.height = `${bx.h}px`; F.style.borderRadius = `${bx.r}px`; inr.style.left = `${-bx.l}px`; inr.style.top = `${-bx.t}px`; };
    master.fromTo(bx, { l: L, t: 330, w: 320, h: 560, r: 22 }, { l: 0, t: 0, w: 1920, h: 1080, r: 0, duration: 0.75, ease: 'power3.inOut', immediateRender: false, onUpdate: app }, a);
    if (i === 0) hide(cards, a + 0.8);
    master.fromTo($('.gr', F), { opacity: 0 }, { opacity: 1, duration: 0.9, ease: 'power1.in', immediateRender: false }, a);
    if (i > 0) hide(full[i - 1], a + 0.8);
    kb($('img', F), a, z + 0.8, 1.15, 1.0, 0, -3);
    master.fromTo($('.no', F), { x: -60, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.6 }, a + 0.35);
    master.fromTo([$('.kp', F), $('.nm', F)], { x: -40, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.6, stagger: 0.08 }, a + 0.45);
    master.fromTo($$('.ty span', F), { y: 20, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.4, stagger: 0.06 }, a + 0.6);
    const cs = $$('.cs > div', F);
    let last = a + 0.6;
    PORTS[i][4].forEach(([, , , key], k) => {
      const at = key ? Math.max(last + 0.25, B.at(i + 1, key) - 0.2) : last + 0.45;
      master.fromTo(cs[k], { x: -50, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.45, ease: 'back.out(1.6)' }, at);
      cue(at, 'pop'); last = at;
    });
    lit(tb[i], a + 0.2, 'on', i < 4 ? B[i + 2].t - 0.35 : undefined);
    cue(a, 'whoosh');
  });
  return end;
}

/* ---------- 7 · 6 NHÓM HUẤN LUYỆN ---------- */
const GRP = [['Người quản lý phụ trách ATVSLĐ', 'Ban giám đốc, trưởng phòng, trưởng ca', 16, 'briefcase', 'GCN huấn luyện', '2 năm'],
  ['Người làm công tác ATVSLĐ', 'Cán bộ an toàn, giám sát hiện trường', 48, 'clipboard-check', 'GCN huấn luyện', '2 năm'],
  ['Công việc yêu cầu nghiêm ngặt', 'Lái cẩu, xe nâng, móc cáp, thợ hàn, thợ điện', 24, 'id-card', 'Thẻ an toàn', '2 năm'],
  ['Người lao động khác', 'Kiểm đếm, điều độ, giao nhận, văn phòng', 16, 'book-open', 'Sổ theo dõi', 'Huấn luyện lại hằng năm'],
  ['Người làm công tác y tế', 'Nhân viên y tế, sơ cứu của cảng', 16, 'heart-pulse', 'GCN huấn luyện', '2 năm'],
  ['An toàn, vệ sinh viên', 'Mạng lưới an toàn ở tổ, đội, ca', 4, 'users', 'GCN huấn luyện', '2 năm']];
function Gp(t) {
  const S = sec('g');
  div('kk', S, 'HUẤN LUYỆN ATVSLĐ BẮT BUỘC · NĐ 44/2016');
  div('hd', S, 'Đủ <span class="y">6 nhóm</span> – đúng đối tượng, đúng thời lượng');
  const cards = GRP.map(([b, p, hh, ic, d1, d2], i) => {
    const hpx = Math.max(46, hh / 48 * 250);
    const c = div('gc', S, `<div class="gh"><small>NHÓM</small><b>${i + 1}</b><span>${b}</span><p>${p}</p></div>
      <div class="bar"><i style="height:${hpx}px"></i><b style="bottom:${hpx + 8}px">${i === 5 ? '+' : ''}<span class="hn">${hh}</span><small>giờ</small></b></div>
      <div class="doc">${ICON(ic)}<div><b>${d1}</b><span>${d2}</span></div></div>`);
    c.style.left = `${120 + i * 282}px`; return c;
  });
  const B = say('g', t, { lead: 0.6, gap: 0.4 });
  const end = B.end + 1.3;
  kicker('#g .kk', t + 0.1); words('#g .hd', t + 0.2);
  cards.forEach((c, i) => { master.fromTo(c, { y: 80, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.6, ease: 'power3.out' }, t + 0.5 + i * 0.09); master.set($('.bar i', c), { scaleY: 0 }, 0); master.set($('.bar b', c), { autoAlpha: 0 }, 0); });
  const gk = [B.at(1, 'nhóm một'), B.at(1, 'nhóm hai'), B.at(1, 'nhóm ba'), B.at(2, 'nhóm bốn'), B.at(2, 'nhóm năm'), B.at(2, 'nhóm sáu')].map((x) => x - 0.15);
  cards.forEach((c, i) => {
    lit(c, gk[i], 'on', i < 5 ? gk[i + 1] : end);
    master.fromTo($('.bar i', c), { scaleY: 0 }, { scaleY: 1, duration: 0.8, ease: 'power3.out', immediateRender: false }, gk[i]);
    master.fromTo($('.bar b', c), { autoAlpha: 0, y: 20 }, { autoAlpha: 1, y: 0, duration: 0.5, immediateRender: false }, gk[i] + 0.2);
    counter($('.hn', c), 0, GRP[i][2], gk[i], 0.8);
    cue(gk[i], 'tick');
  });
  return end;
}

/* ---------- 8 · MA TRẬN ĐÀO TẠO ---------- */
const MXH = ['ATVSLĐ<br>nhóm 1-2-4', 'Thẻ AT<br>nhóm 3', 'Cẩu bờ<br>RTG', 'Xe nâng<br>reach st.', 'Móc cáp<br>tín hiệu', 'Lashing', 'Hàng<br>IMDG', 'PCCC<br>CNCH', 'Sơ cứu', 'An ninh<br>cảng'];
const MXR = [['Ban giám đốc, trưởng bộ phận', 'd......d.o'], ['Cán bộ an toàn, giám sát', 'd.....dddo'], ['Lái cẩu bờ, RTG', '.dd.o...d.'], ['Lái xe nâng, reach stacker', '.d.d..o.d.'],
  ['Công nhân móc cáp, lashing', '.d..ddo.d.'], ['Kỹ thuật cơ điện, bảo trì', '.d.....od.'], ['Kiểm đếm, giao nhận, điều độ', 'd.....o.d.'], ['Bảo vệ, kiểm soát cổng', 'd......ddd'], ['Đội PCCC, ứng cứu sự cố', 'd.....odd.']];
function Mx(t) {
  const S = sec('m');
  div('kk', S, 'MA TRẬN ĐÀO TẠO THEO VỊ TRÍ · VÍ DỤ CẢNG CONTAINER');
  div('hd', S, 'Từ vị trí công việc đến <span class="y">kế hoạch và báo giá</span>');
  div('pn mx', S, `<table><tr><th>VỊ TRÍ \\ KHOÁ HỌC</th>${MXH.map((x) => `<th>${x}</th>`).join('')}</tr>${MXR.map(([n, s]) => `<tr><td>${n}</td>${[...s].map((c) => `<td>${c === 'd' ? '<i class="d"></i>' : c === 'o' ? '<i class="o"></i>' : ''}</td>`).join('')}</tr>`).join('')}</table>`);
  div('lg2', S, '<span><i style="background:#F2B632"></i>bắt buộc</span><span><i style="border:3px solid #FFD36B"></i>khuyến nghị</span><span>DAKO lập ma trận riêng cho từng cảng sau khảo sát</span>').style.top = '955px';
  div('arr', S, ICON('chevrons-right'));
  const out = div('out', S, [['calendar-days', 'Kế hoạch huấn luyện năm'], ['receipt', 'Báo giá theo khoá, học viên'], ['badge-check', 'Quản lý chứng nhận']].map(([ic, b]) => `<div><div class="chip">${ICON(ic)}${b}</div></div>`).join(''));
  out.style.top = '420px';
  const B = say('m', t, { lead: 0.7 });
  const end = B.end + 1.3;
  mark(t + 0.2, 'sec_soft');
  kicker('#m .kk', t + 0.1); words('#m .hd', t + 0.2);
  master.fromTo('#m .mx', { y: 40, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.6 }, t + 0.3);
  const trs = $$('#m .mx tr').slice(1);
  trs.forEach((r, i) => { const a = t + 0.8 + i * 0.32; master.fromTo($$('td', r), { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.25, stagger: 0.02 }, a); master.fromTo($$('i', r), { scale: 0 }, { scale: 1, duration: 0.35, ease: 'back.out(3)', stagger: 0.05, immediateRender: false }, a + 0.1); lit(r, a, 'on', a + 0.5); cue(a + 0.1, 'tick'); });
  master.fromTo('#m .lg2', { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.5 }, t + 3.6);
  master.fromTo('#m .arr', { x: -30, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.5 }, B.at(0, 'cơ sở') - 0.3);
  $$('#m .out > div').forEach((d, i) => { const a = B.at(0, ['kế hoạch năm', 'báo giá', 'quản lý chứng nhận'][i]) - 0.25; master.fromTo(d, { x: -60, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.5, ease: 'back.out(1.6)' }, a); cue(a, 'pop'); });
  return end;
}

/* ---------- 9 · GIẤY TỜ & NHẮC HẠN ---------- */
function Qc(t) {
  const S = sec('q');
  div('kk', S, 'GIẤY TỜ ĐƯỢC CẤP · QUẢN LÝ CHỨNG NHẬN');
  div('hd', S, 'Đúng mẫu, đúng hạn – <span class="y">sẵn sàng thanh tra</span>');
  div('pn tb', S, [['award', 'Giấy chứng nhận huấn luyện', 'Nhóm 1, 2, 5, 6', '2 năm'], ['id-card', 'Thẻ an toàn lao động', 'Nhóm 3 · ghi rõ công việc', '2 năm'], ['book-open', 'Sổ theo dõi huấn luyện', 'Nhóm 4', 'Hằng năm']]
    .map(([ic, b, s, e]) => `<div class="r">${ICON(ic)}<div><b>${b}</b><span>${s}</span></div><em>${e}</em></div>`).join(''));
  const g1 = div('smp', S, '<img src="assets/gcn.jpg" alt="">'); g1.style.cssText += 'left:1000px;top:300px;width:700px;height:482px';
  const g2 = div('smp', S, '<img src="assets/the.jpg" alt="">'); g2.style.cssText += 'left:1330px;top:540px;width:480px;height:349px';
  div('stamp', S, 'SẴN SÀNG THANH TRA');
  div('pn cal', S, `<small>THEO DÕI HẠN HIỆU LỰC</small><div class="tk"><i></i></div><div class="mk" style="left:30px"></div><div class="mk" style="left:${30 + 760 * 0.88}px;background:#F2B632"></div><div class="mk" style="left:786px;background:#E5484D"></div>
    <div class="lb" style="left:60px">Cấp chứng nhận</div><div class="lb y" style="left:${30 + 760 * 0.88 - 40}px">Nhắc trước 30 ngày</div><div class="lb" style="left:770px;top:230px">Hết hạn</div>`).style.top = '680px';
  div('ts', S, `<i>${ICON('bell-ring')}</i><div><b>Nhắc tái huấn luyện</b><span>Trước 30 ngày hết hạn hiệu lực</span></div>`);
  const B = say('q', t, { lead: 0.6, gap: 0.5 });
  const end = B.end + 1.2;
  kicker('#q .kk', t + 0.1); words('#q .hd', t + 0.2);
  master.fromTo('#q .stamp', { scale: 2.2, autoAlpha: 0, rotation: -18 }, { scale: 1, autoAlpha: 1, rotation: -6, duration: 0.35, ease: 'power4.in' }, B.at(0, 'sẵn sàng') - 0.1);
  cue(B.at(0, 'sẵn sàng') + 0.25, 'stamp');
  master.fromTo('#q .tb', { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.4 }, B.at(0, 'giấy chứng nhận') - 0.35);
  $$('#q .tb .r').forEach((r, i) => { const a = B.at(0, ['giấy chứng nhận', 'thẻ an toàn', 'sổ theo dõi'][i]) - 0.2; master.fromTo(r, { x: -40, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.45 }, a); cue(a, 'pop'); });
  master.fromTo(g1, { y: 80, rotation: 0, autoAlpha: 0 }, { y: 0, rotation: -3, autoAlpha: 1, duration: 0.8, ease: 'power3.out' }, t + 0.5);
  master.fromTo(g2, { y: 80, rotation: 0, autoAlpha: 0 }, { y: 0, rotation: 4, autoAlpha: 1, duration: 0.8, ease: 'power3.out' }, B.at(0, 'thẻ an toàn') - 0.3);
  const c0 = B[1].t - 0.4;
  master.fromTo('#q .cal', { y: 40, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.5 }, c0);
  master.fromTo('#q .cal .tk i', { scaleX: 0 }, { scaleX: 0.88, duration: 1.6, ease: 'power1.inOut' }, c0 + 0.3);
  const n = B.at(1, 'nhắc tái') - 0.1;
  master.fromTo('#q .ts', { x: 60, autoAlpha: 0, scale: 0.9 }, { x: 0, autoAlpha: 1, scale: 1, duration: 0.55, ease: 'back.out(1.6)' }, n);
  master.fromTo('#q .ts > i', { rotation: -18 }, { rotation: 18, duration: 0.12, yoyo: true, repeat: 5, ease: 'sine.inOut', immediateRender: false }, n + 0.3);
  cue(n, 'notif');
  return end;
}

/* ---------- 10 · QUY TRÌNH 5 BƯỚC ---------- */
function Wp(t) {
  const S = sec('w');
  div('kk', S, 'QUY TRÌNH TRIỂN KHAI');
  div('hd', S, 'Năm bước từ <span class="y">khảo sát đến chứng nhận</span>');
  div('ln', S, '<i></i>').style.top = '451px';
  const ST = [['search', 'Khảo sát hiện trạng', 'Loại hình cảng, vị trí, thiết bị, hồ sơ hiện có'], ['layout-grid', 'Kế hoạch & báo giá', 'Ma trận theo vị trí; báo giá theo học viên'], ['hard-hat', 'Huấn luyện tại cảng', 'Thực hành trên thiết bị của chính cảng'],
    ['badge-check', 'Sát hạch, chứng nhận', 'Cấp GCN, Thẻ an toàn, sổ theo dõi'], ['calendar-clock', 'Quản lý & tái huấn luyện', 'Lưu hồ sơ, theo dõi hạn, nhắc định kỳ']];
  const steps = ST.map(([ic, b, s], i) => { const d = div('stp', S, `<div class="bx">${ICON(ic)}<em>0${i + 1}</em></div><b>${b}</b><span>${s}</span>`); d.style.left = `${120 + i * 345}px`; return d; });
  div('hs', S, `<small>HỒ SƠ BÀN GIAO CHO CẢNG</small><div>${[['calendar-days', 'Kế hoạch huấn luyện'], ['layout-grid', 'Ma trận đào tạo theo vị trí'], ['receipt', 'Báo giá theo khoá, học viên'], ['clipboard-list', 'Danh sách, điểm danh'], ['award', 'GCN · Thẻ an toàn · Sổ theo dõi'], ['bell-ring', 'Báo cáo nhắc hạn']].map(([ic, b]) => `<span>${ICON(ic)}${b}</span>`).join('')}</div>`);
  const B = say('w', t, { lead: 0.6 });
  const end = B.end + 2.4;
  kicker('#w .kk', t + 0.1); words('#w .hd', t + 0.2);
  up('#w .stp', t + 0.4, { stagger: 0.08 });
  master.fromTo('#w .ln', { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.4 }, t + 0.4);
  const sk = ['khảo sát', 'lập kế hoạch', 'huấn luyện tại cảng', 'sát hạch', 'quản lý'].map((p) => B.at(0, p) - 0.15);
  master.fromTo('#w .ln i', { scaleX: 0 }, { scaleX: 1, duration: sk[4] - sk[0], ease: 'none' }, sk[0]);
  steps.forEach((s, i) => { lit(s, sk[i]); master.fromTo($('.bx', s), { scale: 1 }, { scale: 1.12, duration: 0.16, yoyo: true, repeat: 1, immediateRender: false }, sk[i]); cue(sk[i], 'ding'); });
  master.fromTo('#w .hs small', { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.4 }, B.end - 0.4);
  master.fromTo('#w .hs span', { y: 24, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.4, stagger: 0.12, ease: 'back.out(1.6)' }, B.end - 0.2);
  for (let i = 0; i < 6; i++) cue(B.end - 0.2 + i * 0.12, 'tick');
  return end;
}

/* ---------- 11 · THỰC HÀNH TẠI HIỆN TRƯỜNG ---------- */
function Fd(t) {
  const S = sec('f');
  div('kk', S, 'THỰC HÀNH TẠI HIỆN TRƯỜNG');
  div('hd', S, 'Huấn luyện <span class="y">gắn với hiện trường cảng</span>');
  const PH = [['ph_fire', 'Diễn tập chữa cháy tại cảng', 'chữa cháy'], ['ph_cpr', 'Thực hành CPR – AED', 'sơ cứu'], ['rk_chem', 'Diễn tập ứng phó hoá chất', 'ứng phó hoá chất'], ['pr_basket', 'Chuyển người bằng giỏ cẩu', 'an toàn nâng hạ'],
    ['pr_signal', 'Tín hiệu, xi nhan cẩu', null], ['pr_weld', 'Hàn cắt an toàn', 'hàn cắt'], ['rk_moor', 'Neo buộc, làm việc sát nước', 'buộc dây tàu'], ['pr_jacket', 'Phao, áo cứu sinh', 'phao áo']];
  const tiles = PH.map(([f, c], i) => photo(S, f, 120 + (i % 4) * 425, 290 + Math.floor(i / 4) * 330, 405, 310, c));
  const B = say('f', t, { lead: 0.6, gap: 0.3 });
  const end = B.end + 1.3;
  kicker('#f .kk', t + 0.1); words('#f .hd', t + 0.2);
  tiles.forEach((d, i) => { const a = B[0].t + 0.1 + i * 0.12; master.fromTo(d, { scale: 0.8, autoAlpha: 0 }, { scale: 0.94, autoAlpha: 0.38, duration: 0.5, ease: 'power3.out' }, a); master.set($('img', d), { filter: 'grayscale(1)' }, 0); kb($('img', d), a, end + 0.5, 1.2, 1.02); cue(a, 'tick'); });
  let last = B[1].t - 0.3;
  tiles.forEach((d, i) => {
    const key = PH[i][2], a = key ? Math.max(last + 0.2, B.at(1, key) - 0.25) : last + 0.3;
    master.fromTo(d, { scale: 0.94, autoAlpha: 0.38 }, { scale: 1, autoAlpha: 1, duration: 0.45, ease: 'back.out(2)', immediateRender: false }, a);
    master.fromTo($('img', d), { filter: 'grayscale(1)' }, { filter: 'grayscale(0)', duration: 0.4, immediateRender: false }, a);
    lit(d, a, 'on', a + 0.9);
    cue(a, 'pop'); last = a;
  });
  return end;
}

/* ---------- 12 · KẾT ---------- */
function E(t) {
  const S = sec('e');
  const ph = div('ph', S, '<img src="assets/hero.jpg" alt="">');
  const vg = div('vig', S);
  const mp = div('map', S, '<img src="assets/map.png" alt="">');
  const PIN = [[346, 832, 'TP.HCM', 'TRỤ SỞ'], [488, 746, 'Nha Trang', 'VĂN PHÒNG'], [293, 225, 'Hà Nội', 'VĂN PHÒNG']];
  const pins = PIN.map(([x, y, b, s]) => { const d = div('pin', S, `<u></u><i></i><b><small>${s}</small>${b}</b>`); d.style.left = `${x}px`; d.style.top = `${y}px`; return d; });
  const isl = [[597, 418, 'QĐ. Hoàng Sa'], [700, 975, 'QĐ. Trường Sa']].map(([x, y, s]) => { const d = div('isl', S, s); d.style.left = `${x}px`; d.style.top = `${y}px`; return d; });
  const side = div('side', S, `<div class="lg"><img src="assets/logo.png" alt=""><div><b>CÔNG TY CỔ PHẦN<br>KỸ THUẬT HÀNG HẢI DAKO</b><small>DAKO MARINE TECHNOLOGY JSC</small></div></div>
    <h2>Sẵn sàng đồng hành cùng<br><span class="y">doanh nghiệp cảng</span></h2>
    <div class="of">${[['Trụ sở TP. Hồ Chí Minh', 'Số 28, đường D9, P. An Khánh, TP. Hồ Chí Minh'], ['Văn phòng Nha Trang', 'B19-03 KĐT An Bình Tân, P. Nam Nha Trang, tỉnh Khánh Hoà'], ['Văn phòng Hà Nội', 'Tầng 12, toà nhà Diamond Flower, 48 Lê Văn Lương, P. Yên Hoà, TP. Hà Nội']].map(([b, s], i) => `<div><em>${i + 1}</em><div><b>${b}</b><span>${s}</span></div></div>`).join('')}</div>`);
  const ct = div('ct', S, [['phone', 'HOTLINE', '0827.695.368'], ['phone', 'HOTLINE', '0968.702.701'], ['mail', 'EMAIL', 'dako.jsc@gmail.com']].map(([ic, k, v]) => `<div>${ICON(ic)}<span><small>${k}</small><b>${v}</b></span></div>`).join(''));
  const tag2 = div('tag2', S, '<img src="assets/logo.png" alt="">');
  div('tag', S, 'An toàn hôm nay –<br><span class="y">phát triển bền vững ngày mai</span>');
  div('cta', S, `<span>${ICON('phone-call')}Liên hệ khảo sát & tư vấn kế hoạch đào tạo</span>`);
  div('ct2', S, [['phone', '0827.695.368'], ['phone', '0968.702.701'], ['mail', 'dako.jsc@gmail.com']].map(([ic, v]) => `<div>${ICON(ic)}<b>${v}</b></div>`).join(''));
  const B = say('e', t, { lead: 0.8, gap: 0.7 });
  const end = B.end + 4.6;
  kb($('img', ph), t, end, 1.18, 1.0);
  master.fromTo(mp, { x: -60, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 1.0, ease: 'power3.out' }, t + 0.1);
  master.fromTo(isl, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.6 }, t + 0.8);
  master.fromTo('#e .side .lg', { y: 30, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.6 }, t + 0.3);
  words('#e .side h2', t + 0.5);
  const pk = [B.at(0, 'Thành phố Hồ Chí Minh'), B.at(0, 'Nha Trang'), B.at(0, 'Hà Nội')].map((x) => x - 0.15);
  pins.forEach((p, i) => {
    master.fromTo($('i', p), { scale: 0 }, { scale: 1, duration: 0.5, ease: 'back.out(3)' }, pk[i]);
    master.fromTo($('b', p), { x: -14, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.4 }, pk[i] + 0.1);
    master.fromTo($('u', p), { scale: 1, opacity: 0.9 }, { scale: 3.2, opacity: 0, duration: 1.4, repeat: 6, ease: 'power1.out' }, pk[i]);
    master.fromTo($$('#e .of > div')[i], { x: 40, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.5 }, pk[i]);
    cue(pk[i], 'pop');
  });
  up('#e .ct > div', B.at(0, 'sẵn sàng khảo sát') - 0.2, { y: 24, stagger: 0.12 });
  // phần chốt: logo + khẩu hiệu
  const fin = B[1].t - 0.8;
  master.to([mp, ...pins, ...isl, side, ct], { autoAlpha: 0, y: -20, duration: 0.5, ease: 'power2.in' }, fin);
  master.to(vg, { opacity: 0.55, duration: 0.8 }, fin);
  mark(B[1].t - 0.2, 'sec_end');
  master.fromTo(tag2, { scale: 0.5, autoAlpha: 0 }, { scale: 1, autoAlpha: 1, duration: 0.8, ease: 'back.out(1.7)' }, fin + 0.4);
  words('#e .tag', B[1].t - 0.1, { stagger: 0.06 });
  pop('#e .cta', B.end + 0.3, { from: 0.8 }); cue(B.end + 0.3, 'ding');
  up('#e .ct2 > div', B.end + 0.6, { y: 24, stagger: 0.12 });
  cue(t + 0.3, 'waves'); cue(t + 0.6, 'shiphorn');
  return end;
}

/* ================= GHÉP CẢNH ================= */
const LOG = [];
const L = (n, f) => (...a) => { const v = f(...a); LOG.push([n, +a[0].toFixed(2), +v.toFixed(2)]); return v; };
function build() {
  ['h', 'r0', 'r1', 'r2', 'r3', 'r4', 'r5', 'r6', 'rx', 't', 'p', 'l', 'c', 'g', 'm', 'q', 'w', 'f', 'e'].forEach((id) => sec(id)); // tạo sẵn để lệnh chuyển cảnh tìm thấy
  gsap.set('#wipe', { x: -2950, skewX: -16 });
  let t, x;
  t = L('H', H)(0);
  x = zoomCut(t, '#h', '#r0'); t = L('R0', R0)(x);
  const RS = [R1, R2, R3, R4, R5, R6];
  let prev = '#r0';
  RS.forEach((fn, i) => { x = cutTo(t, prev, `#r${i + 1}`); t = L(`R${i + 1}`, fn)(x); prev = `#r${i + 1}`; });
  x = cutTo(t, prev, '#rx'); t = L('RX', RX)(x);
  x = zoomCut(t, '#rx', '#t'); t = L('T', Tn)(x);
  x = wipe(t, '#t', '#p'); show('#bug', x); master.fromTo('#bug', { autoAlpha: 0, x: -20 }, { autoAlpha: 1, x: 0, duration: 0.5, immediateRender: false }, x + 0.2); t = L('P', Pf)(x);
  x = slide(t, '#p', '#l'); t = L('L', Lg)(x);
  x = wipe(t, '#l', '#c'); t = L('C', Cp)(x);
  x = slide(t, '#c', '#g'); t = L('G', Gp)(x);
  x = wipe(t, '#g', '#m'); t = L('M', Mx)(x);
  x = slide(t, '#m', '#q'); t = L('Q', Qc)(x);
  x = wipe(t, '#q', '#w'); t = L('W', Wp)(x);
  x = slide(t, '#w', '#f'); t = L('F', Fd)(x);
  master.fromTo('#bug', { autoAlpha: 1 }, { autoAlpha: 0, duration: 0.3, immediateRender: false }, t);
  x = wipe(t, '#f', '#e'); master.set('#bgN', { opacity: 0 }, x); t = L('E', E)(x);
  const FXG = $('#fx').getContext('2d');
  UPD.push((tt) => { FXG.clearRect(0, 0, 1920, 1080); FX.forEach((f) => { if (tt >= f.t0 && tt <= f.t1) f.fn(FXG, tt); }); });
  UPD.push(trApply); UPD.push(pfxApply);
  master.set({}, {}, t);
  return t;
}

async function loadIcons() {
  const list = $$('.ic[data-i]').filter((e) => !e.firstChild), names = [...new Set(list.map((e) => e.dataset.i))], map = {};
  await Promise.all(names.map(async (n) => { const r = await fetch(`node_modules/lucide-static/icons/${n}.svg`); if (!r.ok) throw new Error('missing icon ' + n); map[n] = await r.text(); }));
  list.forEach((e) => { e.innerHTML = map[e.dataset.i]; });
}

(async () => {
  VO = await (await fetch('vo.json')).json();
  await document.fonts.ready;
  await Promise.all(['800', '900'].map((w) => document.fonts.load(`${w} 96px "Be Vietnam Pro"`)));
  const dur = build();
  await loadIcons();
  await Promise.all($$('img').map((i) => (i.complete ? Promise.resolve() : new Promise((r) => { i.onload = i.onerror = r; }))));
  await Promise.all($$('img').map((i) => i.decode().catch(() => {})));
  const seek = (t) => { master.seek(t, false); UPD.forEach((f) => f(t)); };
  seek(0);
  window.__duration = dur;
  window.__marks = MARKS.sort((a, b) => a.t - b.t);
  window.__seek = seek;
  window.__log = LOG;
  window.__ready = true;
  const m = location.search.match(/t=([\d.]+)/);
  if (m) seek(parseFloat(m[1]));
  if (location.search.includes('play')) { const t0 = performance.now(); const loop = () => { const t = (performance.now() - t0) / 1000; if (t < dur) { seek(t); requestAnimationFrame(loop); } }; loop(); }
})().catch((e) => { console.error(e); window.__error = String(e && e.stack || e); });
