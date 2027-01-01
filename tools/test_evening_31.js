// Run the actual pure functions from all three December 31 evening exhibits.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

function code(page, end, names) {
  const html = fs.readFileSync(path.join(__dirname, '..', 'calendar', page, 'index.html'), 'utf8');
  const script = html.split('<script>')[1].split(end)[0];
  return vm.runInThisContext('(()=>{' + script + '\nreturn {' + names + '}})()');
}

const {legalMoves, trap, totals} = code('flatten', 'const $=', 'legalMoves,trap,totals');
function* partitions(n, cap=n) {
  if (!n) yield [];
  for (let i=Math.min(n,cap); i>0; i--)
    for (const rest of partitions(n-i,i)) yield [i,...rest];
}
function allowed(start, end) {
  const k = start.length, s = start.at(-1);
  return end.length > k && start.every((x,i)=>x >= end[i])
    && end.slice(k-1,-1).every(x=>x===s) && (end.at(-1)>=s || end[0]===s);
}
for (let n=1; n<=17; n++) {
  const boards = [...partitions(n)].sort((a,b)=>b.length-a.length);
  const losing = new Set();
  for (const start of boards) {
    const options = boards.filter(child=>allowed(start,child));
    const key = b=>b.join();
    assert.deepEqual(legalMoves(start).map(key).sort(), options.map(key).sort());
    if (!options.some(end=>losing.has(end))) losing.add(start);
    assert.equal(trap(start), losing.has(start));
  }
  assert.deepEqual(totals(n), [losing.size,boards.length]);
}
assert.deepEqual(totals(100),[237,190569292]);
assert.deepEqual(legalMoves([11,3,3]).filter(trap),[[5,3,3,3,3]]);

const {cluster,original,edges,excess,dist} = code('cluster','function project','cluster,original,edges,excess,dist');
assert.equal(edges.length,30);
for (let n=1; n<=30; n++) {
  const d=n/1000;
  const turn=cluster(d,true), stretch=cluster(d,false);
  for (const p of [turn,stretch]) {
    const sum=p.reduce((s,x,i)=>s+dist(x,original[i])**2,0);
    assert.ok(Math.abs(sum-d*d)<1e-14);
    let changed=0;
    for (let i=0; i<13; i++) for (let j=0; j<i; j++)
      if (Math.abs(dist(p[i],p[j])-dist(original[i],original[j]))>1e-12) changed++;
    assert.equal(changed,p===turn?25:78);
  }
  assert.ok(Math.abs(excess(stretch)-(287282/6481)*((1+d/Math.sqrt(12))**-6-1)**2)<1e-12);
  assert.ok(excess(turn)>0 && excess(turn)<excess(stretch));
  assert.ok(Math.abs(excess(turn)-excess(cluster(-d,true)))<1e-12);
}
assert.equal((excess(cluster(.02,false))/excess(cluster(.02,true))).toFixed(2),'5.12');

const {points,thresholds,selected} = code('magnets','const $=', 'points,thresholds,selected');
assert.equal(points.length,36);
const originalList=selected(40,thresholds[0]);
assert.equal(originalList.length,13);
assert.equal(originalList.filter(p=>!p.series).length,8);
assert.equal(selected(20,thresholds[0]).length,7);
for (const t of thresholds) {
  for (let e=0; e<=120; e++) {
    const included=new Set(selected(e,t));
    for (const p of points) assert.equal(included.has(p), p.e<=e && p.m>=t);
  }
}
console.log('All three evening exhibits passed.');
