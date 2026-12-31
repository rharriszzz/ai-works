// Verify every dissection displayed by calendar/cubes, including repeated splits.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const code=fs.readFileSync('calendar/cubes/index.html','utf8').split('<script>')[1].split('const $=')[0];
const {make,split,bottom,side,fixed,trialSlice}=vm.runInThisContext(
  '(()=>{'+code+'\nreturn {make,split,bottom,side,fixed,trialSlice}})()');
const seen=[];
for(let base=48;base<=54;base++){
  let solid=make(base);
  for(let step=0;step<=7;step++){
    const {n,c}=solid;
    assert.equal(c.length,base+7*step);
    seen.push(c.length);
    assert.ok(new Set(c.map(p=>p[3])).size<=6);
    const filled=new Uint8Array(n**3);
    for(const [x,y,z,s] of c){
      assert.ok([x,y,z,s].every(Number.isInteger));
      assert.ok(s>0&&[x,y,z].every(t=>t>=0&&t+s<=n));
      for(let a=x;a<x+s;a++)for(let b=y;b<y+s;b++)for(let k=z;k<z+s;k++){
        assert.equal(filled[a+n*(b+n*k)]++,0);
      }
    }
    assert.ok(filled.every(v=>v===1));
    solid=split(solid);
  }
}
assert.deepEqual(seen.sort((a,b)=>a-b),Array.from({length:56},(_,i)=>48+i));
console.log('All 56 layouts from 48 through 103 cover every unit cell exactly once.');
assert.deepEqual([bottom.length,side.length,fixed.length],[10,13,20]);
assert.deepEqual(fixed.filter(([,y])=>!y).map(([x,y,z,s])=>[x,z,s]).sort(),side.slice().sort());
const holes=[];
for(let h=1;h<=8;h++){
  const empty=new Set(Array.from({length:64},(_,i)=>i));
  for(const [x,y,s] of trialSlice(h)){
    assert.ok(x+s<=8&&y+s<=8);
    for(let i=x;i<x+s;i++)for(let j=y;j<y+s;j++)assert.ok(empty.delete(8*j+i));
  }
  holes.push(empty.size);
}
assert.deepEqual(holes,[0,4,8,8,48,48,48,48]);
assert.equal(holes.reduce((a,b)=>a+b),212);
console.log('The first 47-piece candidate fixes 20 cubes and leaves volume 212.');
