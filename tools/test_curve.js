// Run from the repository root with node tools/test_curve.js.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const code=fs.readFileSync('calendar/curve/index.html','utf8').split('<script>')[1].split('const $=')[0];
const {results,product,solutions}=vm.runInThisContext('(()=>{'+code+'\nreturn {results,product,solutions}})()');
assert.deepEqual(results.map(r=>r.p),[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]);
assert.deepEqual(solutions(7),[[1,3],[2,2],[2,4],[4,1],[4,5],[5,1],[5,5],[6,1],[6,5]]);
// Compute the entire series independently using Euler's pentagonal number theorem.
// Each product (1-q^k) for k >= 1 contributes a sparse signed series.
const N=97;
function euler(scale){
  const a=Array(N+1).fill(0);
  for(let j=-N;j<=N;j++){
    const i=scale*j*(3*j-1)/2;
    if(i<=N)a[i]=(-1)**j;
  }
  return a;
}
function convolution(a,b){
  const c=Array(N+1).fill(0);
  for(let i=0;i<=N;i++)for(let j=0;i+j<=N;j++)c[i+j]+=a[i]*b[j];
  return c;
}
const single=convolution(euler(1),euler(11));
const expected=[0,...convolution(single,single).slice(0,N)];
// LMFDB 11.a2 displays these terms through q^19.
assert.deepEqual(expected.slice(0,20),[0,1,-2,-1,2,1,2,-2,0,-2,-2,1,-2,4,4,-1,-4,-2,4,0]);
for(const {p,points,coeff} of results){
  assert.equal(p-points.length,expected[p]);
  assert.equal(coeff,expected[p]);
  assert.deepEqual(product(p),expected.slice(0,p+1));
  for(let i=0;i<p;i++){
    const part=product(p,i);
    assert.ok(part.every(Number.isSafeInteger));
    assert.deepEqual(part.slice(0,i+2),expected.slice(0,i+2));
  }
}
console.log('All 25 primes through 97 agree with the independent series, including 11.');
