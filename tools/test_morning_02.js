// Use the same functions as the pages. No network or external modules.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

function load(name, exports){
  const html=fs.readFileSync(path.resolve(__dirname,'../calendar',name,'index.html'),'utf8');
  const src=html.split('<script>')[1].split('</script>')[0];
  new vm.Script(src);
  return vm.runInThisContext('(()=>{'+src.split('const $=')[0]+'\nreturn {'+exports+'}})()');
}
const {restore,crossing,sequence}=load('digit','restore,crossing,sequence');
assert.equal(restore(0),0);
assert.equal(restore(1),1);
assert.equal(restore(.99).toFixed(6),'0.996975');
const r=crossing();
assert.equal(r.toFixed(9),'0.961243927');
// Compare Φ(x) with x in integer arithmetic for the two bounding rationals.
const sign=(n,d)=>4n*n**4n*d**12n-n**16n-3n*n*d**15n;
assert.ok(sign(9612439269n,10000000000n)<0n);
assert.ok(sign(9612439270n,10000000000n)>0n);
for(let n=0;n<=1000;n++){
  const a=sequence(n/1000);
  assert.equal(a.length,17);
  assert.ok(a.every(x=>x>=0 && x<=1));
  assert.equal(Math.round(a.at(-1)),Number(n>=962));
  assert.ok(a.slice(1).every((x,j)=>n>=962?x>=a[j]-1e-15:x<=a[j]+1e-15));
}
const {solve,point,pick}=load('leak','solve,point,pick');
function same(a,b){assert.ok(Math.abs(a-b)<1e-12,String([a,b]))}
for(const p of [1,2]){
  const seen=new Set();
  for(let i=0;i<=300;i++){
    const t=i/100,m=solve(t,p);
    same(m.x+m.y,t===0||t===3?0:1);
    same(m.local,t*m.x**p);
    same(m.local,(3-t)*m.y**p);
    same(m.a,Math.min(m.x**p,2*m.y**p));
    same(m.b,Math.min(2*m.x**p,m.y**p));
    const key=[m.a.toFixed(4),m.b.toFixed(4)].join();
    if(i<300)assert.ok(!seen.has(key),key);
    seen.add(key);
    const hit=pick(...point(t,false),false);
    same(hit.t,i===300?0:t);
  }
  assert.equal(seen.size,300);
  const b=solve(2,p);
  for(let i=0;i<=100;i++){
    const m=solve(i/100,p,true);
    same(b.a,m.a); same(b.b,m.b); same(m.local,b.b+i/100);
    const hit=pick(...point(i/100,true),true);
    if(i){assert.ok(hit.branch);same(hit.t,i/100)}
  }
}
console.log('Restoring polynomial and both networks passed.');
