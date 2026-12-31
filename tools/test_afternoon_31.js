// Exercise the actual browser algorithms before any DOM setup.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
function read(page, expression) {
  const html = fs.readFileSync(path.join(__dirname, '..', 'calendar', page, 'index.html'), 'utf8');
  const js = html.split('<script>')[1].split('// DOM')[0];
  return vm.runInNewContext(js + '\n' + expression);
}
const surfaces = read('genus', 'surfaces');
for (const [idx, s] of surfaces.entries()) {
  assert.equal(s.chart.size, 12);
  assert.equal(s.covers.length, 63);
  assert.equal(new Set(s.covers.map(c => c.k)).size, 63);
  assert.deepEqual(Array.from(s.routes, paths => paths.length), [8, 4]);
  assert.deepEqual(['short', 'medium', 'clear'].map(k => s.covers.filter(c => c.kind === k).length),
                   idx === 0 ? [55, 6, 2] : [55, 8, 0]);
  const clear = Array.from(s.covers, (c, k) => c.kind === 'clear' ? [k + 1, c.k] : null).filter(Boolean);
  assert.deepEqual(clear, idx === 0 ? [[13, 1711], [30, 3855]] : []);
}
const clashes = read('earth-moon', 'clashes');
function count(k, row = [0, 1, 2, 3, 4, 5]) {
  if (clashes(row).some(layer => layer.length)) return 0;
  if (row.length === 11) return 1;
  let ways = 0;
  for (let i = 0; i < k; ++i) ways += count(k, row.concat(i));
  return ways;
}
assert.deepEqual([count(8), count(9)], [0, 30]);
console.log('Both maps and all 126 double covers passed.');
