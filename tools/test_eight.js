'use strict';
const assert = require('node:assert/strict');
const vm = require('node:vm');
const page = require('node:fs').readFileSync(require('node:path').join(__dirname,'../calendar/eight/index.html'),'utf8');
const math = {};
vm.runInNewContext(page.split('<script>')[1].split('// DOM')[0],math);
const cases = math.cases();
const rows = new Map(cases.map(c=>[math.label(c),c]));
assert.equal(rows.size,54);
const frequency={}, movements=[];
for (const c of cases) {
  const {d,n}=math.matches(c);
  frequency[[n,d]]=(frequency[[n,d]]||0)+1;
  for(let bits=0;bits<16;bits++){
    let z=c;
    for(let i=0;i<4;i++)if(bits&(1<<i))z=math.flip(z,4+i);
    for(const k of [0,1]){
      const row=z.map(col=>col[k]);
      assert.equal(row.reduce((s,x)=>s+x*x,0),8);
      assert.equal(Math.abs(row.reduce((s,x)=>s+x,0))%4,0);
      assert.ok(row.every(x=>Math.abs(x)%2===Math.abs(row[0])%2));
    }
    assert.equal(z.reduce((s,[x,y])=>s+x*y,0),-4);
    const rep=rows.get(math.label(z));
    assert.ok(rep);
    const score=math.matches(z);
    assert.equal(score.n,math.matches(rep).n);
    assert.equal(score.d,d);
    assert.equal(score.d,math.matches(rep).d);
    movements.push([z,math.label(z)]);
  }
}
assert.deepEqual(frequency,{'3,0':1,'3,2':6,'3,3':2,'4,3':6,'5,2':6,'6,3':2,'6,6':9,'7,6':12,'12,12':10});
for(const i of [5,6]){
  const plus=math.flip(math.puzzle(),i),minus=math.flip(plus,7);
  for (const c of [plus,minus]){
    assert.equal(math.matches(c).d,3);
    assert.equal(math.matches(c).a,0);
  }
  assert.equal(math.label(plus),math.label(math.solution(1)));
  assert.equal(math.label(minus),math.label(math.solution(-1)));
  assert.notEqual(math.label(plus),math.label(minus));
}
if(process.argv.includes('--json'))console.log(JSON.stringify(movements));
else console.log('54 classes and all 864 sign choices passed.');
