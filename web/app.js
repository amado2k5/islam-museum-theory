// The theory of Islam, played from its roots. Everything on the stage is a function of one number, the time `t`, so the
// play can be stopped, scrubbed, run at any speed, and rendered frame by frame for the film. Nothing is sent anywhere.
import { TREE, BARK, rings } from './layout.js';

const DATA = JSON.parse(document.getElementById('data').textContent);
const { parts, readings } = DATA;
const steps = Object.fromEntries(DATA.steps.map(s => [s.id, s]));
const order = parts.flatMap(p => p.steps);
const $ = id => document.getElementById(id);
const stage = $('stage'), ctx = stage.getContext('2d');
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const film = new URLSearchParams(location.search).has('film');
const LANG = document.documentElement.lang, RTL = document.documentElement.dir === 'rtl', BASE = LANG === 'en' ? '' : '/' + LANG;

/* ---- what the stage says by itself: data/words/<lang>.yaml ---- */
const SAY = DATA.say, plural = new Intl.PluralRules(LANG);
const say = (text, n, k) => (typeof text === 'string' ? text : text['=' + n] ?? text[plural.select(n)] ?? text.other).replace('{n}', n).replace('{x}', n).replace('{k}', k);
const [SANS, SERIF, SIZE] = RTL ? ['"Noto Naskh Arabic", Inter, sans-serif', 'Amiri, "Source Serif 4", serif', 23] : ['Inter, system-ui, sans-serif', '"Source Serif 4", Georgia, serif', 21];

const HUE = {
  ground: '#c9935a', maker: '#e3bd68', follows: '#efd08b', text: '#7cc3cc', hinge: '#fff3d6',
  says: '#a9d6b0', asks: '#8cc9a5', messenger: '#79b9c9', life: '#e8a987', aim: '#ffffff',
};
const KEY = ['ground', 'maker', 'follows', 'text', 'hinge', 'says', 'asks', 'messenger', 'life', 'aim'];
const partOf = {}, colorOf = {};
parts.forEach((p, k) => p.steps.forEach(s => { partOf[s] = k; colorOf[s] = HUE[KEY[k]]; }));

/* ---- time ---- */
// Each scene stays as long as its words take to read without hurry, for someone meeting the idea for the first time.
const count = (...texts) => texts.join(' ').split(/\s+/).filter(Boolean).length;
const read = (...texts) => 3.2 + count(...texts) * (RTL || LANG === 'tr' ? .5 : .4); // a look at the picture, then about 150 words a minute; where a word carries more, 120
let OPENING = film ? 5.2 : 8; const GROW = 1.15;
const at = {}, cards = [];
let clock = OPENING;
parts.forEach((p, k) => {
  const card = film ? 2.6 : read(p.title, p.about) + 1;
  cards.push({ k, from: clock, to: clock + card });
  clock += card;
  for (const s of p.steps) {
    at[s] = clock;
    const first = steps[s].routes[0];
    clock += film ? Math.min(6, 1.9 + count(steps[s].statement) * .15) : read(steps[s].name, steps[s].statement) + (first ? count(...first.needs.map(d => steps[d].name)) * .2 : 0); // names already met take half as long
  }
});
let GROWN = clock, END = clock + (film ? 7 : 20);

/* ---- places ---- */
const RINGS = rings(steps, order);
const spot = {};
for (const id of order) spot[id] = [...TREE[id]];
let shape = 'tree', morph = 1, from = null;
const place = id => spot[id];
function settle(dt) {
  if (morph >= 1) return false;
  morph = calm ? 1 : Math.min(1, morph + dt / 1.4);
  const to = shape === 'tree' ? TREE : RINGS, e = ease(morph);
  for (const id of order) spot[id] = [from[id][0] + (to[id][0] - from[id][0]) * e, from[id][1] + (to[id][1] - from[id][1]) * e];
  return true;
}
const ease = x => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
const out = x => 1 - (1 - Math.min(1, Math.max(0, x))) ** 3;

/* ---- the logic: routes, what falls, what is needed ---- */
let reading = 'argument';
const routes = s => s.routes.filter(r => !r.readings || r.readings.includes(reading));
function reach(without) {
  const have = new Set(DATA.steps.filter(s => !s.routes.length && s.id !== without && held(s)).map(s => s.id));
  for (let grew = true; grew;) {
    grew = false;
    for (const s of DATA.steps) {
      if (have.has(s.id) || s.id === without || !held(s)) continue;
      if (routes(s).some(r => r.needs.every(d => have.has(d)))) { have.add(s.id); grew = true; }
    }
  }
  return have;
}
const held = s => !(s.not_held_in || []).includes(reading);
function falls(id) { const all = reach(null), left = reach(id); return [...all].filter(i => i !== id && !left.has(i)); }
function beneath(id) {
  const seen = new Set(), todo = [id];
  while (todo.length) for (const r of routes(steps[todo.pop()])) for (const d of r.needs) if (!seen.has(d)) { seen.add(d); todo.push(d); }
  return seen;
}

/* ---- the camera ---- */
let W = 0, H = 0, dpr = 1;
const cam = { x: 0, y: 1500, z: 0.5 };
let follow = true, target = null;
const inset = () => {
  const side = $('detail').hidden ? 0 : (W > 760 ? $('detail').offsetWidth : 0);
  const words = !film && !side && W > 980 ? Math.min(590, W * .4) : 0; // room for the words on the left
  if (film) return { t: 60, b: 60, l: window.theory?.left ?? 60, r: window.theory?.right ?? 60 };
  const [l, r] = RTL ? [side, words] : [words, side]; // words stand where reading begins, the chosen step where it ends
  return { t: 66, b: W > 980 ? 118 : side || W > 760 ? 150 : $('detail').hidden ? 330 : H * .62 + 10, l: 16 + l, r: 16 + r };
};
function frame(ids, pad = 170, most = 1.05) {
  const pts = ids.map(place), i = inset();
  const x0 = Math.min(...pts.map(p => p[0])) - pad, x1 = Math.max(...pts.map(p => p[0])) + pad;
  const y0 = Math.min(...pts.map(p => p[1])) - pad * 0.7, y1 = Math.max(...pts.map(p => p[1])) + pad;
  const w = Math.max(200, W - i.l - i.r), h = Math.max(160, H - i.t - i.b);
  const z = Math.min(w / (x1 - x0), h / (y1 - y0), most);
  return { x: (x0 + x1) / 2 + (i.r - i.l) / 2 / z, y: (y0 + y1) / 2 + (i.b - i.t) / 2 / z, z };
}
const whole = () => frame(order, 150, 1);
// Where the camera wants to be at time t: on the new step, the ones just before it, and what it rests on nearby.
function wish(t) {
  if (t >= GROWN || t < 0.01) return whole();
  let i = order.findIndex(s => at[s] > t);
  i = i < 0 ? order.length - 1 : i - 1;
  if (i < 0) return frame(['Q02'], 320, 1.1);
  const id = order[i], near = [id, ...order.slice(Math.max(0, i - 2), i).filter(s => partOf[s] === partOf[id])];
  const r = routes(steps[id])[0];
  if (r) near.push(...r.needs.filter(d => Math.hypot(place(d)[0] - place(id)[0], place(d)[1] - place(id)[1]) < 900));
  return frame(near, W < 700 ? 130 : 230, W < 700 ? 0.8 : 1.05);
}
function glide(to, dt, speed = 1.7) {
  const k = calm ? 1 : 1 - Math.exp(-dt * speed);
  cam.x += (to.x - cam.x) * k; cam.y += (to.y - cam.y) * k; cam.z *= (to.z / cam.z) ** k;
}

/* ---- drawing ---- */
const rgba = (hex, a) => { const n = parseInt(hex.slice(1), 16); return `rgba(${n >> 16},${n >> 8 & 255},${n & 255},${a})`; };
const grown = (id, t) => out((t - at[id]) / GROW);
let fallen = new Map(), fallClock = 0, needed = new Set(), chosen = null, hover = null, now = 0, links = 1;

function curve(a, b) {
  const [x0, y0] = place(a), [x1, y1] = place(b), dx = x1 - x0, dy = y1 - y0;
  if (shape === 'rings') return [x0, y0, x0 + dx * .5 - dy * .09, y0 + dy * .5 + dx * .09, x1, y1];
  return [x0, y0, x0 + dx * .22, y0 + dy * .72, x1, y1];
}
const on = (c, u) => { const v = 1 - u; return [v * v * c[0] + 2 * v * u * c[2] + u * u * c[4], v * v * c[1] + 2 * v * u * c[3] + u * u * c[5]]; };
function trace(c, u) { // the first part of a quadratic, up to u
  const m = [c[0] + (c[2] - c[0]) * u, c[1] + (c[3] - c[1]) * u], e = on(c, u);
  ctx.beginPath(); ctx.moveTo(c[0], c[1]); ctx.quadraticCurveTo(m[0], m[1], e[0], e[1]); ctx.stroke();
}
const drop = id => {
  if (!fallen.has(id)) return 0;
  return calm ? 1 : ease((fallClock - fallen.get(id)) / 1.5);
};

function bark(t, alpha) {
  if (alpha <= 0) return;
  for (const b of BARK) {
    const pts = b.pts, line = [];
    for (let i = 1; i < pts.length; i++) {
      const g = grown(pts[i], t);
      if (g <= 0) break;
      const p = [pts[Math.max(0, i - 2)], pts[i - 1], pts[i], pts[Math.min(pts.length - 1, i + 1)]].map(place), N = 16;
      for (let k = i === 1 ? 0 : 1; k <= N; k++) {
        const u = Math.min(g, k / N);
        line.push([...[0, 1].map(d => {
          const a = p[0][d], q = p[1][d], c = p[2][d], e = p[3][d];
          return q + .5 * u * (c - a + u * (2 * a - 5 * q + 4 * c - e + u * (3 * (q - c) + e - a)));
        }), b.w[i - 1] + (b.w[i] - b.w[i - 1]) * u]);
        if (k / N >= g) break;
      }
      if (g < 1) break;
    }
    if (line.length < 2) continue;
    if (grown(pts[pts.length - 1], t) < 1) line.slice(-9).reverse().forEach((q, i) => { q[2] *= Math.sqrt(i / 9); }); // a growing tip is a point
    for (const [k, a] of [[1.5, .1], [.8, .13], [.3, .16]]) { // one ribbon, laid three times, brighter at the heart
      const L = [], R = [];
      line.forEach((q, i) => {
        const m = line[Math.max(0, i - 1)], n = line[Math.min(line.length - 1, i + 1)], d = Math.hypot(n[0] - m[0], n[1] - m[1]) || 1;
        const ox = -(n[1] - m[1]) / d * q[2] * k / 2, oy = (n[0] - m[0]) / d * q[2] * k / 2;
        L.push([q[0] + ox, q[1] + oy]); R.unshift([q[0] - ox, q[1] - oy]);
      });
      ctx.beginPath(); [...L, ...R].forEach((q, i) => i ? ctx.lineTo(...q) : ctx.moveTo(...q)); ctx.closePath();
      ctx.fillStyle = rgba(HUE[b.color], a * alpha * (1 - .75 * Math.max(...pts.slice(1).map(drop)))); ctx.fill();
    }
  }
}

function wrap(text, width) {
  const lines = ['']; ctx.font = LABEL;
  for (const w of text.split(' ')) {
    const l = lines[lines.length - 1], next = l ? l + ' ' + w : w;
    if (l && ctx.measureText(next).width > width) lines.push(w); else lines[lines.length - 1] = next;
  }
  return lines;
}
const LABEL = `600 ${SIZE}px ${SANS}`;
let labels = null;

function draw(t) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, W * dpr, H * dpr);
  const z = cam.z * dpr;
  ctx.setTransform(z, 0, 0, z, W * dpr / 2 - cam.x * z, H * dpr / 2 - cam.y * z);
  labels ??= Object.fromEntries(order.map(id => [id, wrap(steps[id].name, 215)]));

  const tree = shape === 'tree' ? ease(morph) : 1 - ease(morph);
  if (tree < 1) {
    ctx.lineWidth = 1.5;
    for (let l = 1; l <= 8; l++) {
      ctx.strokeStyle = `rgba(230,213,184,${.11 * (1 - tree)})`;
      const r = l * 235 + (l === 8 ? 90 : 0); ctx.beginPath(); ctx.ellipse(0, 0, r * 1.12, r, 0, 0, 7); ctx.stroke();
    }
  }
  bark(t, tree);

  const focus = chosen || hover;
  const near = new Set(focus ? [focus, ...routes(steps[focus]).flatMap(r => r.needs), ...order.filter(i => routes(steps[i]).some(r => r.needs.includes(focus)))] : []);
  // the links
  ctx.lineCap = 'round';
  for (const id of order) {
    const g = grown(id, t);
    if (g <= 0 || !held(steps[id])) continue;
    const list = routes(steps[id]), done = new Set();
    list.forEach((r, k) => r.needs.forEach(d => {
      if (done.has(d) || !(t >= at[d])) return;
      done.add(d);
      const lost = Math.max(drop(id), drop(d)), touch = focus && (id === focus || d === focus);
      let a = k ? .2 : .46;
      if (focus && !fallen.size) a = touch ? .95 : needed.has(d) && (needed.has(id) || id === focus) ? .5 : .07;
      a *= (1 - lost * .94) * links;
      ctx.lineWidth = Math.max(touch ? 5 : k ? 2 : 3, (touch ? 2 : k ? .6 : 1) / cam.z);
      ctx.setLineDash(k ? [3, 11] : []);
      const c = curve(d, id);
      ctx.strokeStyle = lost ? rgba('#d9694a', a) : rgba(colorOf[d], a);
      trace(c, g);
      if (g < 1 && !k) {
        const [x, y] = on(c, g); ctx.setLineDash([]);
        const glow = ctx.createRadialGradient(x, y, 0, x, y, 26);
        glow.addColorStop(0, 'rgba(255,250,235,.95)'); glow.addColorStop(1, 'rgba(255,250,235,0)');
        ctx.fillStyle = glow; ctx.beginPath(); ctx.arc(x, y, 26, 0, 7); ctx.fill();
      }
    }));
  }
  ctx.setLineDash([]);

  // the steps
  const px = 21 * cam.z, show = Math.min(1, Math.max(0, (px - 6.4) / 2.6));
  let latest = null;
  for (const id of order) if (at[id] <= t) latest = id;
  for (const id of order) {
    const g = out((t - at[id] - .35) / .8);
    if (g <= 0) continue;
    const s = steps[id], f = drop(id), off = !held(s);
    let [x, y] = place(id); y += f * f * 260;
    const big = ['Q10', 'Q08', 'Q43', 'Q24', 'Q02', 'Q40'].includes(id), r = Math.max(big ? 21 : 14, (big ? 7 : 4.6) / cam.z) * (.4 + .6 * g);
    let a = g * (1 - f * .72) * (off ? .25 : 1);
    if (focus && !fallen.size && !near.has(id) && !needed.has(id)) a *= .22;
    const c = f > 0 ? '#d9694a' : colorOf[id];
    if (id === latest && t < GROWN && !focus || id === focus) {
      const pulse = calm ? 1 : 1 + .12 * Math.sin(now * 3);
      const halo = ctx.createRadialGradient(x, y, r * .6, x, y, r * 4.2 * pulse);
      halo.addColorStop(0, rgba(c, .5)); halo.addColorStop(1, rgba(c, 0));
      ctx.fillStyle = halo; ctx.beginPath(); ctx.arc(x, y, r * 4.2 * pulse, 0, 7); ctx.fill();
    }
    ctx.fillStyle = rgba('#0a2533', Math.min(1, a * 1.4)); ctx.beginPath(); ctx.arc(x, y, r * 1.3, 0, 7); ctx.fill();
    ctx.globalAlpha = a;
    if (s.layer === 'quran') { ctx.fillStyle = c; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); }
    else if (s.layer === 'hadith') { ctx.fillStyle = c; ctx.save(); ctx.translate(x, y); ctx.rotate(Math.PI / 4); ctx.fillRect(-r * .82, -r * .82, r * 1.64, r * 1.64); ctx.restore(); }
    else { ctx.strokeStyle = c; ctx.lineWidth = r * .36; ctx.beginPath(); ctx.arc(x, y, r * .84, 0, 7); ctx.stroke(); }
    const la = focus && (near.has(id)) ? Math.max(show, px > 4 ? .9 : 0) : show;
    if (la > 0) {
      ctx.font = LABEL; ctx.textAlign = 'center'; ctx.globalAlpha = a * la;
      ctx.lineWidth = 7; ctx.lineJoin = 'round'; ctx.strokeStyle = 'rgba(7,27,39,.86)'; ctx.fillStyle = off ? '#8fa3ab' : '#f9f8f6';
      labels[id].forEach((line, i) => { const ly = y + r + 27 + i * 25; ctx.strokeText(line, x, ly); ctx.fillText(line, x, ly); });
    }
    ctx.globalAlpha = 1;
  }

  // names of the great parts, when the camera is too far away to read the steps
  const far = 1 - show;
  if (far > 0 && tree > .5 && !focus) {
    ctx.font = `600 ${Math.min(150, 17 / cam.z)}px ${SERIF}`; ctx.textAlign = 'center';
    for (const [name, x, y, k, id] of [[0, 0, 1960, 0, 'Q02'], [1, -1130, 1085, 1, 'Q10'], [2, 1010, 1010, 3, 'Q08'], [3, 330, 60, 4, 'Q43'], [4, -1180, -760, 5, 'Q25'], [5, 1240, -760, 8, 'H03']]) {
      const g = ease((t - at[id]) / 1.2) * far; if (g <= 0) continue;
      ctx.globalAlpha = g * (fallen.size ? .4 : 1); ctx.lineWidth = 8 / cam.z; ctx.strokeStyle = 'rgba(7,27,39,.75)'; ctx.fillStyle = HUE[KEY[k]];
      ctx.strokeText(SAY.names[name], x, y); ctx.fillText(SAY.names[name], x, y);
    }
    ctx.globalAlpha = 1;
  }
  behind(tree, z);
}
// Last of all, under what is drawn: where words stand on the picture it is faded out, and then the soil and the sky are laid beneath.
let shade = 0;
function behind(tree, z) {
  if (shade > 0) {
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    const w = shadeWidth() * dpr, g = RTL ? ctx.createLinearGradient(W * dpr, 0, W * dpr - w, 0) : ctx.createLinearGradient(0, 0, w, 0);
    g.addColorStop(0, `rgba(0,0,0,${.97 * shade})`); g.addColorStop(.66, `rgba(0,0,0,${.97 * shade})`); g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.globalCompositeOperation = 'destination-out'; ctx.fillStyle = g; ctx.fillRect(RTL ? W * dpr - w : 0, 0, w, H * dpr);
  }
  ctx.globalCompositeOperation = 'destination-over';
  ctx.setTransform(z, 0, 0, z, W * dpr / 2 - cam.x * z, H * dpr / 2 - cam.y * z);
  if (tree > 0) { // the soil line under which the roots lie
    const g = ctx.createLinearGradient(0, 1370, 0, 2100);
    g.addColorStop(0, 'rgba(120,78,40,0)'); g.addColorStop(.3, `rgba(120,78,40,${.17 * tree})`); g.addColorStop(1, `rgba(60,36,20,${.42 * tree})`);
    ctx.fillStyle = g; ctx.fillRect(-9000, 1370, 18000, 6000);
  }
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  const sky = ctx.createLinearGradient(0, 0, 0, H * dpr);
  sky.addColorStop(0, '#0c2c3c'); sky.addColorStop(1, '#071b27');
  ctx.fillStyle = sky; ctx.fillRect(0, 0, W * dpr, H * dpr);
  ctx.globalCompositeOperation = 'source-over';
}
const shadeWidth = () => film ? 1060 : W < 981 ? 0 : Math.min(704, W * .46);

/* ---- the words that go with the picture ---- */
let said = null;
function caption(t) {
  const card = cards.find(c => t >= c.from && t < c.to);
  let i = order.findIndex(s => at[s] > t); i = (i < 0 ? order.length : i) - 1;
  const key = t < OPENING ? 'open' : card ? 'part' + card.k : t >= GROWN ? 'end' : 'step' + i;
  document.body.dataset.scene = key === 'open' ? 'open' : key === 'end' ? 'end' : 'play';
  if (key === said) return;
  said = key;
  const box = $('words');
  box.classList.remove('in'); void box.offsetWidth; box.classList.add('in');
  const set = (k, title, body, rest = '') => { $('w-k').textContent = k; $('w-t').textContent = title; $('w-b').textContent = body; $('w-r').textContent = rest; };
  if (key === 'open') return set('', '', '');
  if (key === 'end') return set(...SAY.end);
  if (card) return set(say(SAY.part, parts.length, card.k + 1), parts[card.k].title, parts[card.k].about);
  const s = steps[order[i]], r = routes(s)[0];
  box.style.setProperty('--c', colorOf[s.id]);
  set(`${s.id} · ${parts[partOf[s.id]].title}`, s.name, s.statement[0].toUpperCase() + s.statement.slice(1), r ? SAY.rests + r.needs.map(d => steps[d].name).join(' · ') : SAY.bare);
}

/* ---- the player ---- */
let t = 0, playing = !calm, rate = 1, last = 0;
if (calm) t = END;
function press(state) {
  if (state && t >= END) { t = 0; follow = true; clear(); }
  playing = state;
  $('play').setAttribute('aria-label', playing ? SAY.pause : SAY.play); $('play').dataset.on = playing;
}
function seek(to, stop = true) { t = Math.max(0, Math.min(END, to)); follow = true; clear(); if (stop && calm) playing = false; }
const bounds = [0, ...order.map(s => at[s] + GROW), END];
function hop(d) {
  const i = order.filter(s => at[s] + .01 < t).length - 1;
  const j = Math.max(0, Math.min(order.length - 1, i + d));
  seek(at[order[j]] + (d < 0 ? .02 : .02)); press(false); t = at[order[j]] + GROW + .3;
}
function tick(ms) {
  const dt = Math.min(.05, (ms - last) / 1000 || 0); last = ms; now += dt; fallClock += dt;
  if (playing) { t += dt * rate; if (t >= END) { t = END; press(false); } }
  settle(dt);
  if (target) { glide(target(), dt, 2.6); } else if (follow) glide(wish(t), dt, t < OPENING ? 1.1 : 1.5 * Math.max(1, rate * .8));
  const wordy = W > 980 && follow && !chosen && t >= OPENING && t < GROWN;
  shade = calm ? +wordy : Math.max(0, Math.min(1, shade + (wordy ? dt : -dt) / .8));
  caption(t);
  draw(t);
  $('seek').value = t / END * 1000; $('seek').style.setProperty('--p', t / END * 100 + '%');
  const left = Math.ceil((END - t) / rate / 60), text = t >= END ? '' : left > 1 ? say(SAY.left, left) : SAY.last;
  if ($('left').textContent !== text) { $('left').textContent = text; $('seek').setAttribute('aria-valuetext', text || SAY.over); }
  $('follow').hidden = follow || !!chosen || t >= GROWN;
  if (!film) requestAnimationFrame(tick);
}

/* ---- choosing a step ---- */
const el = (tag, text, cls) => { const e = document.createElement(tag); if (text) e.textContent = text; if (cls) e.className = cls; return e; };
const link = d => { const b = el('button', steps[d].name, 'chip'); b.style.setProperty('--c', colorOf[d]); b.onclick = () => choose(d); return b; };
function choose(id, quiet) {
  clear(true);
  chosen = id; needed = beneath(id); press(false);
  if (t < at[id] + GROW) t = at[id] + GROW + .1;
  t = Math.max(t, ...order.filter(i => needed.has(i)).map(i => at[i] + GROW));
  const s = steps[id], box = $('detail'), body = $('d-body'), list = routes(s), down = falls(id), direct = order.filter(i => routes(steps[i]).some(r => r.needs.includes(id)));
  box.hidden = false; body.replaceChildren(); body.style.setProperty('--c', colorOf[id]);
  body.append(el('p', `${id} · ${parts[partOf[id]].title}`, 'kicker'), el('h2', s.name), el('p', s.statement, 'claim'));
  if (!held(s)) body.append(el('p', say(SAY.notHeld, readings[reading]), 'note'));
  const go = el('a', SAY.chapter, 'read'); go.href = `${BASE}/steps/${id.toLowerCase()}/`; body.append(go);
  if (held(s)) {
    const label = down.length ? say(SAY.away, down.length) : SAY.stands;
    const away = el('button', label, 'away');
    away.disabled = !down.length;
    away.onclick = () => {
      if (fallen.size) { fallen = new Map(); away.textContent = label; target = near; return; }
      t = Math.max(t, GROWN); fallClock = 0; fallen = new Map([[id, 0]]);
      order.filter(i => down.includes(i)).forEach((i, k) => fallen.set(i, .5 + k * 1.6 / down.length * 1.0));
      away.textContent = SAY.back;
      target = whole; $('live').textContent = say(SAY.without, down.length);
      if (W < 760) box.classList.add('low');
    };
    body.append(away);
  }
  body.append(el('h3', say(SAY.ways, list.length)));
  for (const r of list) {
    const p = el('div', '', 'route'); p.append(el('p', r.by + '.' + (r.partial ? say(SAY.partial, r.partial) : '')));
    const c = el('div', '', 'chips'); r.needs.forEach(d => c.append(link(d))); p.append(c); body.append(p);
  }
  if (direct.length) { body.append(el('h3', SAY.uses)); const c = el('div', '', 'chips'); direct.forEach(d => c.append(link(d))); body.append(c); }
  if (s.note) { body.append(el('h3', SAY.note), el('p', s.note, 'note')); }
  box.classList.remove('low'); box.scrollTop = 0;
  target = near;
  function near() { return frame([id, ...routes(s).flatMap(r => r.needs), ...direct.slice(0, 5)], 190, .95); }
  document.body.dataset.detail = 'on'; $('live').textContent = s.name + '. ' + s.statement;
  if (!quiet) history.replaceState(null, '', '#' + id);
}
function clear(keep) {
  chosen = null; needed = new Set(); fallen = new Map(); target = null;
  if (!keep && !$('detail').hidden) { $('detail').hidden = true; delete document.body.dataset.detail; history.replaceState(null, '', location.pathname + location.search); }
}

/* ---- hands ---- */
const spots = new Map(); let moved = 0, pinch = 0;
const toWorld = (x, y) => [(x - W / 2) / cam.z + cam.x, (y - H / 2) / cam.z + cam.y];
function under(x, y) {
  const [wx, wy] = toWorld(x, y); let best = null, d0 = Math.max(46, 20 / cam.z);
  for (const id of order) if (at[id] <= t) { const p = place(id), d = Math.hypot(p[0] - wx, p[1] + (cam.z > .38 ? 22 : 0) - wy); if (d < d0) { d0 = d; best = id; } }
  return best;
}
function zoom(f, x = W / 2, y = H / 2) {
  const [wx, wy] = toWorld(x, y); cam.z = Math.min(3, Math.max(.06, cam.z * f));
  cam.x = wx - (x - W / 2) / cam.z; cam.y = wy - (y - H / 2) / cam.z; follow = false; target = null;
}
stage.addEventListener('pointerdown', e => { stage.setPointerCapture(e.pointerId); spots.set(e.pointerId, [e.clientX, e.clientY]); moved = 0; });
stage.addEventListener('pointermove', e => {
  const p = spots.get(e.pointerId);
  if (!p) { if (e.pointerType === 'mouse' && !chosen) { hover = t > OPENING ? under(e.clientX, e.clientY) : null; stage.style.cursor = hover ? 'pointer' : 'grab'; if (playing) hover = null; } return; }
  const dx = e.clientX - p[0], dy = e.clientY - p[1]; moved += Math.abs(dx) + Math.abs(dy);
  spots.set(e.pointerId, [e.clientX, e.clientY]);
  if (spots.size === 1) { if (moved > 6) { cam.x -= dx / cam.z; cam.y -= dy / cam.z; follow = false; target = null; stage.style.cursor = 'grabbing'; } return; }
  const [a, b] = [...spots.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]);
  if (pinch) zoom(d / pinch, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); pinch = d;
});
const lift = e => {
  if (spots.has(e.pointerId) && spots.size === 1 && moved <= 6 && e.type === 'pointerup') {
    const id = under(e.clientX, e.clientY);
    if (id) choose(id); else if (chosen) { clear(); follow = t < GROWN; if (!follow) target = whole; } else press(!playing);
  }
  spots.delete(e.pointerId); pinch = 0; stage.style.cursor = 'grab';
};
stage.addEventListener('pointerup', lift); stage.addEventListener('pointercancel', lift);
stage.addEventListener('wheel', e => {
  e.preventDefault();
  if (e.ctrlKey || e.metaKey || Math.abs(e.deltaY) >= 40 && !e.deltaX && e.deltaMode === 0 && Number.isInteger(e.deltaY)) zoom(Math.exp(-e.deltaY * (e.ctrlKey ? .012 : .0022)), e.clientX, e.clientY);
  else { cam.x += e.deltaX / cam.z; cam.y += e.deltaY / cam.z; follow = false; target = null; }
}, { passive: false });

const fit = () => { clear(); follow = false; target = whole; };
$('play').onclick = () => { if (chosen) { clear(); follow = true; } press(!playing); };
$('prev').onclick = () => hop(-1); $('next').onclick = () => hop(1);
$('in').onclick = () => zoom(1.35); $('out').onclick = () => zoom(1 / 1.35); $('fit').onclick = fit;
$('follow').onclick = () => { follow = true; target = null; };
$('close').onclick = () => { clear(); follow = t < GROWN; if (!follow) target = whole; };
$('seek').oninput = e => seek(e.target.value / 1000 * END);
$('rate').onclick = () => { rate = { 1: 2, 2: 4, 4: .5, .5: 1 }[rate]; $('rate').textContent = rate + '×'; $('rate').setAttribute('aria-label', say(SAY.speed, rate)); };
$('shape').onclick = () => {
  from = Object.fromEntries(order.map(i => [i, [...spot[i]]])); morph = 0; shape = shape === 'tree' ? 'rings' : 'tree';
  $('shape').textContent = shape === 'tree' ? SAY.rings : SAY.tree; $('shape').setAttribute('aria-label', shape === 'tree' ? SAY.asRings : SAY.asTree);
  if (!chosen && t >= GROWN) target = whole;
};
const wide = $('wide');
if (!document.documentElement.requestFullscreen) wide.hidden = true;
wide.onclick = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();
const pick = $('reading');
for (const [k, v] of Object.entries(readings)) pick.add(new Option(v, k));
pick.onchange = () => { reading = pick.value; said = null; if (chosen) choose(chosen); };
$('list').onclick = () => $('index').showModal(); $('index-x').onclick = () => $('index').close();
$('index').onclick = e => { if (e.target === $('index')) $('index').close(); const a = e.target.closest('[data-step]'); if (a) { e.preventDefault(); $('index').close(); choose(a.dataset.step); } };
$('find').oninput = e => { const q = e.target.value.trim().toLowerCase(); for (const a of document.querySelectorAll('#index [data-step]')) a.parentElement.hidden = q && !(a.dataset.step.toLowerCase() + ' ' + a.textContent.toLowerCase() + ' ' + steps[a.dataset.step].statement.toLowerCase()).includes(q); };
addEventListener('keydown', e => {
  if (e.target.closest('input[type=search], select, dialog') || e.metaKey || e.ctrlKey || e.altKey) return;
  const k = { ' ': () => { if (e.target.tagName === 'BUTTON' || e.target.tagName === 'A') return 1; $('play').click(); }, ArrowRight: () => hop(1), ArrowLeft: () => hop(-1), '+': () => zoom(1.35), '=': () => zoom(1.35), '-': () => zoom(1 / 1.35), 0: fit, f: () => wide.click(), r: () => $('shape').click(), l: () => $('list').click(), Escape: () => $('close').click() }[e.key];
  if (k && e.target.id !== 'seek' && k() !== 1) e.preventDefault();
});
function size() { W = innerWidth; H = innerHeight; dpr = film ? 1 : Math.min(2, devicePixelRatio || 1); stage.width = W * dpr; stage.height = H * dpr; if (target || !follow) return; if (calm) Object.assign(cam, whole()); }
addEventListener('resize', size);

/* ---- begin ---- */
size();
$('segs').append(...parts.map((p, k) => { const s = el('i'); const a = cards[k].from, b = k + 1 < cards.length ? cards[k + 1].from : END; s.style.cssText = `left:${a / END * 100}%;width:${(b - a) / END * 100}%;--c:${HUE[KEY[k]]}`; s.title = p.title; return s; }));
Object.assign(cam, whole());
press(playing);
const first = location.hash.slice(1).toUpperCase();
document.fonts.ready.then(() => { labels = null; });
if (RTL) for (const f of [LABEL, '700 40px Amiri']) document.fonts.load(f, 'نظرية').then(() => { labels = null; }); // the canvas does not wait for a font by itself
if (film) {
  // For the film: put the stage at an exact moment. The camera's glide is run in fixed steps, so frames repeat exactly.
  document.body.dataset.film = 'on'; playing = false;
  let struck = 0;
  window.theory = {
    order, parts, steps, falls, whole, frame, cam, words: false,
    get grown() { return GROWN; }, get end() { return END; },
    // v is the place in the theory's own time, clock the time in the film: they part when the growth is shown faster or held.
    set(v, clock = v) {
      now = clock; fallClock = clock - struck; t = v; settle(1 / 30);
      glide(this.look ? this.look() : wish(t), 1 / 30, this.pace ?? 1.9);
      if (this.words) caption(t);
      draw(t);
    },
    // Give every scene the length of what is said in it: opening, then for each part when its card and each of its steps begin.
    retime(open, cardTimes, stepTimes, grownAt, end) { OPENING = open; cardTimes.forEach((c, k) => Object.assign(cards[k], { from: c[0], to: c[1] })); Object.assign(at, stepTimes); GROWN = grownAt; END = end; },
    fall(id, clock) { struck = clock; fallen = new Map([[id, 0]]); const list = falls(id); order.filter(i => list.includes(i)).forEach((i, k) => fallen.set(i, .5 + k * 1.8 / list.length)); },
    restore() { fallen = new Map(); },
    pick(id) { chosen = id; needed = id ? beneath(id) : new Set(); },
    links(a) { links = a; },
    shade(a) { shade = a; },
  };
} else {
  if (steps[first]) choose(first, true);
  requestAnimationFrame(tick);
}
addEventListener('hashchange', () => { const id = location.hash.slice(1).toUpperCase(); if (steps[id] && id !== chosen) choose(id, true); });
