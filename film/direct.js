// The director: what the stage shows at each moment of a film. Everything is a function of the time t, so any frame can be drawn alone.
window.film = (() => {
  const S = window.theory, $ = id => document.getElementById(id), E = x => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
  const show = (id, a) => { const e = $(id); e.style.opacity = a; e.style.visibility = a > .002 ? 'visible' : 'hidden'; };
  const MARK = document.querySelector('.brand svg').outerHTML, HUES = ['#c9935a', '#e3bd68', '#efd08b', '#7cc3cc', '#fff3d6', '#a9d6b0', '#8cc9a5', '#79b9c9', '#e8a987', '#ffffff'];
  let name, rows, length, struck = null, G;
  const within = (t, r, a = .5, b = .5) => E((t - r.from + .25) / a) * (1 - E((t - r.end + b) / b));
  const by = k => rows.find(r => r.key === k);
  function strike(id, at) { if (struck !== id) { struck = id; id ? S.fall(id, at) : S.restore(); } }
  const crown = () => S.order.filter(i => /^(Q2[1-9]|Q3[0-25]|Q4[01]|H\d+|Q53)$/.test(i) && !['Q22', 'Q23', 'Q24'].includes(i));

  function begin(n, timing) {
    name = n; rows = timing.rows; length = timing.length; G = S.grown;
    rows.forEach((r, k) => { r.end = k + 1 < rows.length ? rows[k + 1].from : length; });
    const box = document.createElement('div'); box.id = 'film';
    box.innerHTML = `<div id="f-dim"></div><div id="f-title">${MARK}<b>The Theory of <i>Islam</i></b><span></span></div><div id="f-line"></div><div id="f-sub"></div><div id="f-year"></div><div id="f-who"></div><div id="f-what"></div><div id="f-time"></div><div id="f-bar"></div><div id="f-made">Made by AI models from the sources. No scholar has reviewed it.</div>`;
    document.body.append(box);
    const scrim = document.createElement('div'); scrim.id = 'f-scrim'; $('words').before(scrim); scrim.style.opacity = 0;
    if (name === 'long') {
      const steps = {}, cards = [];
      for (const r of rows) { if (r.key.startsWith('part-')) cards.push([r.from - .4, r.end - .4]); else if (S.steps[r.key]) steps[r.key] = r.from - .4; }
      S.retime(cards[0][0], cards, steps, by('close-0').from - .4, length);
      S.words = true; S.left = 800; S.right = 90; document.body.dataset.words = 'on';
      $('f-bar').innerHTML = S.parts.map((p, k) => `<i style="flex:${cards[k + 1] ? cards[k + 1][0] - cards[k][0] : by('close-0').from - cards[k][0]}"><b style="background:${HUES[k]}"></b></i>`).join('');
      film.cards = cards;
    } else {
      S.left = 800; S.right = 90; S.pace = 1.3;
      const years = rows.filter(r => r.key.startsWith('history-')).map(r => +r.key.slice(8));
      const x = y => (y - 1000) / 1040 * 100; film.x = x;
      $('f-time').innerHTML = '<u></u><i></i>' + years.map(y => `<s data-y="${y}" style="left:${x(y)}%"></s><em style="left:${x(y)}%">${y}</em>`).join('');
    }
  }

  function long(t) {
    const row = rows.findLast(r => t >= r.from - .4) ?? rows[0], k = row.key, close = k.startsWith('close');
    if (k === 'close-1') { const f = by('close-1'), half = f.from + (f.to - f.from) * .5; t < half ? strike('Q10', f.from + 1) : t < f.to + .8 ? strike('Q08', half) : strike(null); } else strike(null);
    S.left = k === 'close-4' ? 60 : 800;
    // While the film explains itself, the whole map stands behind it; then the dark, and the first step.
    const start = film.cards[0][0], intro = t < start;
    S.links(1); S.look = intro ? () => S.whole() : null;
    S.set(intro ? length : t, t);
    const o = by('open-0'), title = 1 - E((t - (o.to + .2)) / 1), last = by('close-4'), bye = E((t - last.from) / 1);
    const words = t < film.cards[0][0] ? 0 : close ? (k === 'close-0' ? 1 : 0) : Math.min(1, E((t - row.from + .4) / .5) * (1 - E((t - row.end + .75) / .35)));
    $('words').style.setProperty('--in', words); $('words').style.visibility = words > .002 ? 'visible' : 'hidden';
    show('f-title', Math.max(title, bye)); show('f-dim', Math.max(title * .8, bye * .75, intro ? E((t - start + 1.6) / 1.4) : 1 - E((t - start - .1) / 1)));
    $('f-scrim').style.opacity = words;
    $('f-title').querySelector('span').textContent = bye > 0 ? 'theory.islam.museum' : '81 connected ideas, from the first to the last';
    const note = rows.find(r => r.key.startsWith('open') && r.key !== 'open-0' && t >= r.from - .4 && t < r.end - .4);
    $('f-line').textContent = note ? { 'open-1': 'To know this, what must be known first?', 'open-2': 'A description, not a sermon', 'open-3': 'The ground' }[note.key] ?? '' : k === 'close-1' ? (t < (row.from + row.to) / 2 ? 'Take away the Maker' : 'Take away the text') : k === 'close-2' ? 'Where it is weakest' : k === 'close-3' ? 'Not a proof. Every line is open.' : '';
    show('f-line', note ? within(t, note) : k === 'close-1' || k === 'close-2' || k === 'close-3' ? within(t, row) : 0);
    ['f-year', 'f-who', 'f-what', 'f-time'].forEach(i => show(i, 0));
    const lost = struck ? S.falls(struck).length : 0, since = struck === 'Q10' ? t - row.from - 1 : t - (row.from + row.to) / 2;
    $('f-sub').textContent = struck ? `${Math.round(lost * E(since / 2.4))} others lose every route` : ''; show('f-sub', struck ? 1 : 0);
    const bars = $('f-bar').querySelectorAll('b'); film.cards.forEach((c, i) => { const e = film.cards[i + 1]?.[0] ?? by('close-0').from; bars[i].style.transform = `scaleX(${Math.max(0, Math.min(1, (t - c[0]) / (e - c[0])))})`; });
    show('f-bar', 1 - bye); show('f-made', 1);
  }

  function short(t) {
    const n = rows.findLastIndex(r => t >= r.from - .35), row = rows[Math.max(0, n)], k = row.key, into = t - row.from, history = k.startsWith('history-') && k !== 'history-2026' || k === 'history-2026';
    // the growth of the map, shown while it is explained
    const g = by('grow'); let v = G;
    if (k === 'opening') v = G; else if (k === 'grow') v = 5.2 + E((t - g.from + .35) / (g.end - g.from)) * (G - 5.2);
    S.links(k === 'opening' ? 0 : 1);
    if (k === 'grow' && into < 1) S.links(E(into));
    const fall = k.startsWith('fall-') ? k.slice(5) : null;
    fall ? strike(fall, row.from + 1.2) : strike(null);
    const focus = S.steps[k] ? k : null;
    S.pick(focus);
    S.left = k === 'opening' || k === 'end' ? 60 : k === 'Q24' ? 980 : 800;
    S.look = () => {
      if (k === 'opening') { const w = S.whole(), z = w.z * (2.1 - .9 * E(t / 11)); return { x: w.x + 260 * (1 - t / 14), y: w.y - 200, z }; }
      if (focus) return S.frame([focus, ...S.steps[focus].routes.flatMap(r => r.needs)], 260, .8);
      if (fall === 'O09' && into < 4) return S.frame(['O09', 'Q10', 'Q04', 'Q03'], 300, .7);
      if (k === 'crown') return S.frame(crown(), 60, 1);
      return S.whole();
    };
    S.set(v + (k === 'grow' ? 0 : 1), t);
    const lose = fall && S.falls(fall).length, [a, b, c] = (row.show ?? '').split(' | ');
    const o = by('opening'), mark = 1 - E((t - 4.2) / 1.1), end = k === 'end' ? E((into + .3) / 1) : 0, past = history ? within(t, row, .6, .5) : 0, anyPast = history ? 1 : 0;
    const h0 = by('history-1012'), h1 = by('history-2026'), veil = E((t - h0.from + .6) / .8) * (1 - E((t - h1.end + .4) / .9));
    show('f-title', Math.max(mark, end)); show('f-dim', Math.max(mark * .8, end * .75, veil * .84));
    $('f-title').querySelector('span').textContent = end ? 'theory.islam.museum' : 'What rests on what';
    $('f-line').textContent = history ? '' : a; show('f-line', history || !row.show ? 0 : within(t, row));
    $('f-sub').textContent = fall ? (lose ? `${Math.round(lose * E((into - 1.4) / 2.4))} others lose every route` : 'Nothing else moves') : '';
    show('f-sub', fall ? within(t, row) * (lose ? E((into - 1.2) / .4) : E((into - 5.2) / .5)) : 0);
    $('f-year').textContent = history ? a : ''; $('f-who').textContent = b ?? ''; $('f-what').textContent = c ?? '';
    ['f-year', 'f-who', 'f-what'].forEach(i => show(i, past)); show('f-time', veil);
    const past0 = rows.filter(r => r.key.startsWith('history-') && t >= r.from - .35), y1 = +(past0.at(-1)?.key.slice(8) ?? 1000), y0 = +(past0.at(-2)?.key.slice(8) ?? 1000), at = past0.length ? y0 + (y1 - y0) * E((t - past0.at(-1).from + .35) / 1.2) : 1000;
    $('f-time').querySelector('i').style.width = film.x(at) + '%';
    $('f-time').querySelectorAll('s').forEach(e => { const on = +e.dataset.y <= at + 1; e.style.opacity = on ? 1 : .25; e.nextElementSibling.style.opacity = on ? 1 : .45; });
    show('f-bar', 0); show('f-made', 1);
  }
  const film = { begin, at: t => (name === 'long' ? long : short)(t) };
  return film;
})();
