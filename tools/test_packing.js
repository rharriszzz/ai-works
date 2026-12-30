// Run from the repository root with node tools/test_packing.js.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const scripts=['catalog','solve'].map(f=>fs.readFileSync('calendar/packing/'+f+'.js','utf8')).join('\n');
const {catalog,costs,place}=vm.runInThisContext('(()=>{'+scripts+'\nreturn {catalog,costs,place}})()');
function check(s,i,L){
  const boxes=place(s,i);
  let width=0;
  for(const [a,[x,y,l]] of boxes.entries()){
    assert.equal(l,s[a]);
    assert(x>=0&&y>=0);
    width=Math.max(width,x+l,y+l);
    for(let b=0;b<a;b++){
      const [u,v,m]=boxes[b];
      assert(x+l<=u||u+m<=x||y+l<=v||v+m<=y);
    }
  }
  assert.equal(width,L);
}
for(const [n,count] of [[9,150],[10,1116],[11,8218]]){
  const rows=catalog[n];
  assert.equal(rows.length,count);
  let ties=0;
  for(const [i,row] of rows.entries()){
    const s=row[2], scores=costs(s), best=Math.min(...scores);
    assert.equal(scores[i],best);
    if(scores.indexOf(best)!==scores.lastIndexOf(best))ties++;
    check(s,i,best);
  }
  const equal=Array(n).fill(10);
  assert.equal(Math.min(...costs(equal)),n===9?30:40);
  for(const s of [equal,Array.from({length:n},(_,i)=>20-i),[100,...Array(n-1).fill(1)]]){
    const scores=costs(s);
    rows.forEach((row,i)=>check(s,i,scores[i]));
  }
  console.log(n,count,'catalogue examples, ties',ties);
}
