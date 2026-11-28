// Node >=20. Synthetic examples only; no measurements or fitted HEA parameters.
import assert from 'node:assert/strict';

const logIntegral = (path, m) =>
  Math.log(path.reduce((sum, {k, length}) => sum + length * k ** (-m), 0));
const range = (path, q, [lo, hi]) => {
  const logQ = Math.log(q);
  const f = m => logIntegral(path, m) + m * logQ;
  const derivative = m => {
    let weightedX = 0, mass = 0;
    for (const {k, length} of path) {
      const weight = length * k ** (-m);
      weightedX += weight * Math.log(k);
      mass += weight;
    }
    return logQ - weightedX / mass;
  };
  let left = lo, right = hi;
  if (derivative(lo) >= 0) right = lo;
  else if (derivative(hi) <= 0) left = hi;
  else for (let step = 0; step < 55; step++) {
    const mid = (left + right) / 2;
    if (derivative(mid) < 0) left = mid;
    else right = mid;
  }
  return [f((left + right) / 2), Math.max(f(lo), f(hi))];
};
const width = ([lo, hi]) => hi - lo;
const optimum = (path, [lo, hi]) =>
  Math.exp((logIntegral(path, lo) - logIntegral(path, hi)) / (hi - lo));
const paths = [
  {label: 'low-range weighted', segments: [{k: 1, length: .9}, {k: 4, length: .1}]},
  {label: 'high-range weighted', segments: [{k: 1, length: .1}, {k: 4, length: .9}]},
];
const slopes = [1, 3];
const examples = paths.map(({label, segments}) => {
  const q = optimum(segments, slopes);
  const best = width(range(segments, q, slopes));
  const geometricMidpoint = width(range(segments, 2, slopes));
  const fixedCurveLifeRatioBtoA = Math.exp(logIntegral(segments, 2) - logIntegral(segments, 1)) / .8;
  return {label, optimalAnchor: q, optimalLogLifeWidth: best, geometricMidpointLogLifeWidth: geometricMidpoint,
    fixedCurveLifeRatioBtoA};
});
assert(examples[0].fixedCurveLifeRatioBtoA > 1 && examples[1].fixedCurveLifeRatioBtoA < 1);
assert(examples.every(e => e.optimalLogLifeWidth < e.geometricMidpointLogLifeWidth));
assert(Math.abs(examples[0].optimalAnchor - examples[1].optimalAnchor) > .5);

// Check against a direct 2D grid over possible anchors and slopes. The
// independent grid computes N by summing segment lengths / rates.
let profilesChecked = 0, gridAnchorsChecked = 0;
for (const k of [1.5, 2, 4, 10]) for (const w of [.1, .25, .5, .75, .9]) {
  const path = [{k: 1, length: w}, {k, length: 1-w}];
  for (const bounds of [[0, 1], [1, 3], [2, 7]]) {
    const exact = width(range(path, optimum(path, bounds), bounds));
    const [lo, hi] = bounds;
    let sampledBest = Infinity;
    for (let i = 0; i <= 100; i++) {
      const q = k ** (i / 100);
      let lower = Infinity, upper = -Infinity;
      for (let j = 0; j <= 250; j++) {
        const m = lo + (hi - lo) * j / 250;
        const value = Math.log(w / ((1 / q) ** m) + (1 - w) / ((k / q) ** m));
        lower = Math.min(lower, value);
        upper = Math.max(upper, value);
      }
      const sampled = upper - lower;
      const analytical = width(range(path, q, bounds));
      assert(sampled <= analytical + 1e-12);
      assert(analytical - sampled <= (hi - lo) * Math.log(k) / 500 + 1e-12);
      sampledBest = Math.min(sampledBest, sampled);
      gridAnchorsChecked++;
    }
    assert(sampledBest >= exact - (hi - lo) * Math.log(k) / 500 - 1e-12);
    assert(sampledBest <= exact + (hi - lo) * Math.log(k) / 200 + 1e-12);
    profilesChecked++;
  }
}
assert.equal(width(range([{k: 2, length: 1}], 2, slopes)), 0);
console.log(JSON.stringify({examples, profilesChecked, gridAnchorsChecked, slopesPerGridAnchor: 251}, null, 2));
