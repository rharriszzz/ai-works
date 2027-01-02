// Compare the browser's arithmetic to literal game trees, without using the
// rectangle lemma, a source archive or the page's move generator as the oracle.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const page = fs.readFileSync(path.join(__dirname,'../calendar/flatten/index.html'),'utf8');
const {legalMoves,trap,twoTrace,twoTrap,restrictedDeals} = vm.runInThisContext(
  '(()=>{'+page.split('<script>')[1].split('const $=')[0]+
  '\nreturn {legalMoves,trap,twoTrace,twoTrap,restrictedDeals}})()');

function* boards(n, cap=n, heights=new Set()){
  if(!n) yield [];
  for(let h=Math.min(cap,n);h>=1;h--){
    if(heights.size===2 && !heights.has(h))continue;
    const used=new Set([...heights,h]);
    for(const rest of boards(n-h,h,used))yield [h,...rest];
  }
}

function legal(start,end){
  const k=start.length, b=start.at(-1);
  return end.length>k && start.every((x,i)=>x>=end[i]) &&
    end.slice(k-1,-1).every(x=>x===b) && (end.at(-1)>=b || end[0]===b);
}
const changed=[];
let positions=0,moves=0,losses=0;
for(let n=1;n<=100;n++){
  const list=[...boards(n)].sort((a,b)=>b.length-a.length);
  const lost=new Set();
  for(const x of list){
    const options=list.filter(y=>legal(x,y));
    const loss=!options.some(y=>lost.has(y));
    if(loss)lost.add(x);
    if(loss!==trap(x))changed.push({n,x,loss});
    assert.equal(twoTrap(x),loss,x.join(','));
    if(n<=22||restrictedDeals.some(y=>y.join()===x.join())){
      assert.deepEqual(legalMoves(x).filter(y=>new Set(y).size<=2).map(y=>y.join()).sort(),
        options.map(y=>y.join()).sort());
    }
    positions++;
    moves+=options.length;
    losses+=Number(loss);
  }
  if(n===55)assert.deepEqual([positions,losses],[9201,946]);
}
assert.deepEqual(changed.filter(c=>c.n<=40),[
  {n:40,x:[11,11,11,7],loss:true},
  {n:40,x:[18,11,11],loss:false}
]);
assert.equal(twoTrap([13,13,7,7]),false);
assert.deepEqual(twoTrace([30,17]).map(t=>t.b),[17,13,8,7,5]);
const seen=new Set();
function play(x){
  if(seen.has(x.join()))return;
  seen.add(x.join());
  const options=legalMoves(x).filter(y=>new Set(y).size<=2);
  assert.deepEqual(options.map(y=>y.join()).sort(),
    [...boards(x.reduce((a,b)=>a+b,0))].filter(y=>legal(x,y)).map(y=>y.join()).sort());
  for(const y of options)play(y);
}
restrictedDeals.forEach(play);
assert.deepEqual([positions,moves,losses,changed.length,seen.size],[41700,796645,3309,66,48]);
console.log('Two heights', {positions,moves,losses,changed:changed.length,playable:seen.size});
