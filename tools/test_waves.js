// Compare the browser plot's rotation recurrence with sums at actual log positions.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');

const source = name => fs.readFileSync(path.resolve(__dirname, '../calendar/waves', name), 'utf8');
const ctx = {};
vm.runInNewContext(source('zeros.js') + '\n' + source('waves.js').split('// DOM')[0], ctx);
const {series, wave, limitAt} = ctx;
function close(actual, expected, tolerance = 1e-10) {
  assert(Math.abs(actual - expected) <= tolerance, actual + ' vs ' + expected);
}
for (const [T, count, six, eight, ripple] of [
  [100, 29, -.135413, .075261, .063946],
  [500, 269, -.029905, .210721, -.024461],
  [2000, 1517, -.007650, .236280, .002152],
  [8000, 7830, -.001913, .242849, .008822]
]) {
  close(wave(T, 6), six, 5e-7);
  close(wave(T, 8), eight, 5e-7);
  close(wave(T, 8, 3*Math.PI), ripple, 5e-7);
  for (const near of [true, false]) {
    const samples = series(T, 8, near);
    assert.equal(samples.count, count);
    const {n, left, span, values} = samples;
    assert.equal(values.length, n+1);
    assert(values.every(Number.isFinite));
    for (const i of [0, 1, 73, Math.floor(n/2), n-8, n]) {
      close(values[i], wave(T, Math.exp(left + i*span/n)));
    }
    if (near) {
      close(values[7*n/8], wave(T, 8, 3*Math.PI));
      close(values[n/2], wave(T, 8));
    } else {
      assert(Math.exp(left) < 2 && Math.exp(left+span) > 16);
    }
  }
}
for (const q of [6, 10, 12, 14, 15]) assert.equal(limitAt(q), 0);
for (const [q, p] of [[2, 2], [4, 2], [8, 2], [9, 3], [13, 13], [16, 2]]) {
  const h = Math.log(p)/Math.sqrt(q);
  close(limitAt(q), h);
  close(limitAt(q, 2*Math.PI), 0);
  for (const sign of [-1, 1]) close(limitAt(q, sign*3*Math.PI), h*4/(9*Math.PI**2));
}
console.log('Zeta waves passed at four cutoffs, on both scales and on both sides of each peak.');
