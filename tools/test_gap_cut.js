// Run both finite calculations without a browser.
'use strict';
const assert=require('node:assert/strict');
const vm=require('node:vm');
const page=require('node:fs').readFileSync(require('node:path').join(__dirname,'../calendar/gaps/index.html'),'utf8');
const ctx={};
vm.runInNewContext(page.split('<script>')[1].split('// DOM')[0],ctx);
const points=ctx.sample();
assert.equal(points.length,150);
assert.equal(points[0].p,11);
assert.equal(points[1].p,13);
for (const [i,v] of points.entries()) {
  assert(v.x>0 && v.y>0 && v.x+v.y<5);
  if(i) assert.equal(points[i-1].r,v.q);
}
for (const [d,K,n] of [[2,300,880],[3,35990,141890],[4,6210820,30720404]]) {
  const first=ctx.share(d,0);
  assert.equal(first.den,(d+1)*K);
  assert(first.exact);
  const chosen=ctx.share(d,1000);
  assert(chosen.goal && chosen.improved);
  assert.equal(chosen.den,n);
  if (d===2) assert.equal(chosen.top*78300n,chosen.bot*89n);
  for(let i=0;i<=1600;i++) {
    const {den,inverse,top,bot,goal,radius}=ctx.share(d,i);
    assert(den>=n && BigInt(den)*top>=bot && BigInt(den-1)*top<bot);
    assert.equal(goal,top*BigInt(n)>bot);
    const lower=(1/K-radius**(d+1))/((d+1)*(1-radius));
    assert(Math.abs(inverse*lower-1)<1e-13);
  }
}
console.log('Checked 150 prime triples and 4,803 cuts using exact integer comparisons.');
