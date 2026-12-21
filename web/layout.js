// Where each step stands. Two drawings of the same steps: a tree (roots, two trunks, hinge, crown) and rings by level.
// The tree is placed by hand up to the hinge, because the shape is the finding; the crown is spread by angle.

const T = {
  // the ground: roots
  Q02: [0, 2260],
  Q06: [-1240, 1960], Q51: [-1010, 2010], Q05: [-790, 1960], Q45: [-575, 2020], Q04: [-370, 1950], Q03: [-150, 2010], Q01: [330, 1990],
  Q07: [-1020, 1750], Q49: [-790, 1700], Q52: [-240, 1760], O01: [540, 1800], O03: [760, 1900],
  // the first trunk
  O10: [-590, 1770], O09: [-600, 1520], O04: [-330, 1540],
  Q10: [-460, 1320], Q13: [-330, 1130], Q42: [-590, 1110], Q34: [-840, 1290],
  Q39: [-260, 900], Q50: [-470, 910], Q46: [-690, 890], Q11: [-540, 690], Q12: [-770, 680],
  // what follows from the Maker: boughs on the left
  Q14: [-960, 850], Q19: [-1190, 1120], Q17: [-1240, 1330], Q15: [-1000, 620], Q16: [-790, 460], Q20: [-1230, 730], Q18: [-1230, 480], Q22: [-1030, 330],
  // the second trunk
  Q08: [440, 1560], O02: [760, 1650], O08: [930, 1430], Q36: [690, 1410], Q33: [330, 1340], Q23: [600, 1190], Q47: [420, 1130], Q37: [340, 910], Q38: [570, 900],
  // the hinge
  Q09: [-300, 490], Q44: [-70, 520], Q24: [80, 270], Q48: [400, 400], Q43: [0, 0],
  // the acceptance of reports: a bough on the right
  H15: [1010, 860],
};
for (const k in T) T[k] = [T[k][0] * 1.28, T[k][1] * 0.8];

const fan = (ids, from, to, radii) => ids.forEach((id, i) => {
  const a = (from + (to - from) * i / Math.max(1, ids.length - 1)) * Math.PI / 180;
  const r = radii[i % radii.length];
  T[id] = [Math.cos(a) * r * 1.5, -Math.sin(a) * r * 0.86 - 40];
});
fan(['Q25', 'Q35', 'Q26', 'Q41', 'Q21', 'Q30', 'Q31', 'Q32', 'Q27', 'Q53', 'Q28', 'Q29', 'H02', 'H09', 'H16', 'H12', 'H17', 'H01'], 184, -4, [510, 790]);
fan(['H13', 'H08', 'H07', 'H03', 'H11', 'O05', 'H10', 'H05', 'H06', 'H04', 'H14', 'H18', 'O06', 'O11'], 180, 0, [1080, 1230]);
T.Q40 = [0, -1520];

export const TREE = T;

// Rings: the first step in the middle, each level a ring. A step stands near the middle direction of what it rests on.
export function rings(steps, order) {
  const by = {}, out = {}, angle = {};
  for (const id of order) (by[steps[id].levels.argument] ??= []).push(id);
  const last = Math.max(...Object.keys(by).map(Number));
  for (let level = 0; level <= last; level++) {
    const ids = by[level] ?? [], want = {};
    ids.forEach((id, i) => {
      const needs = (steps[id].routes.find(r => r.needs.every(d => d in angle)) ?? { needs: [] }).needs.filter(d => d !== 'Q02');
      const x = needs.reduce((s, d) => s + Math.cos(angle[d]), 0), y = needs.reduce((s, d) => s + Math.sin(angle[d]), 0);
      want[id] = needs.length ? Math.atan2(y, x) : Math.PI * (.5 + 2 * (i + .5) / ids.length);
    });
    const near = a => ((a % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI);
    ids.sort((a, b) => near(want[a]) - near(want[b]) || order.indexOf(a) - order.indexOf(b));
    // even spacing, turned so that the ring as a whole sits as close as it can to what each step wants
    const gap = 2 * Math.PI / ids.length, turn = Math.atan2(ids.reduce((s, id, i) => s + Math.sin(want[id] - i * gap), 0), ids.reduce((s, id, i) => s + Math.cos(want[id] - i * gap), 0));
    ids.forEach((id, i) => {
      const a = angle[id] = turn + i * gap, r = level * 235 + (level === last ? 90 : 0) + (level === last - 1 && ids.length > 14 ? (i % 2) * 130 - 65 : 0);
      out[id] = level ? [Math.cos(a) * r * 1.12, Math.sin(a) * r] : [0, 0];
    });
  }
  return out;
}

// The bark: one soft stroke behind each trunk, and the line of nodes that carries it upward as they appear.
export const BARK = [
  { color: 'maker', pts: ['Q02', 'Q04', 'Q10', 'Q13', 'Q39', 'Q09', 'Q43'], w: [16, 46, 78, 70, 60, 48, 40] },
  { color: 'text', pts: ['Q02', 'Q01', 'Q08', 'Q33', 'Q37', 'Q24', 'Q43'], w: [16, 46, 78, 70, 60, 48, 40] },
];
