// Test every prefix and continuation of the in-page solver against the raw rule.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const src=fs.readFileSync('calendar/pinwheel/index.html','utf8').split('<script>')[1].split('const $=')[0];
const {solve,trace,solution,swap,memo,advance}=vm.runInThisContext(
  '(()=>{'+src+'\nreturn {solve,trace,solution,swap,memo,advance}})()');
assert.equal(memo.size,222);
assert.equal([...memo.keys()].reduce((n,k)=>n+k.split(',').filter(d=>d==='0').length,0),325);
assert.throws(()=>advance(trace([3]).state,3));
const counts=Array(36).fill(0), longest=new Set();
function visit(word,fork=-1){
  const n=word.length;
  counts[n]++;
  if(n===34)longest.add(word.join(''));
  assert.ok(n<=34);
  const actual=trace(word);
  assert.equal(actual.fork,fork);
  const options=[];
  for(let p=3;p<=7;p++){
    const last=word.lastIndexOf(p);
    const wait=last<0?0:Math.max(0,last+p-n);
    assert.equal(actual.state[p-3],wait);
    if(!wait){
      const child=visit([...word,p],fork>=0||actual.best.includes(p)?fork:n);
      options.push({p,length:child.length+1,count:child.count});
    }
  }
  const length=Math.max(0,...options.map(o=>o.length));
  const top=options.filter(o=>o.length===length);
  const count=top.reduce((s,o)=>s+o.count,0)||1;
  assert.equal(actual.length,length);
  assert.equal(actual.count,count);
  assert.equal((fork===-1),n+length===34);
  assert.deepEqual(actual.best,top.map(o=>o.p));
  return {length,count};
}
assert.deepEqual(visit([]),{length:34,count:8});
assert.deepEqual(counts.slice(-4),[1688,216,8,0]);
assert.equal(counts.reduce((a,b)=>a+b),40672);
assert.deepEqual([3,4,5,6,7].map(p=>1+trace([p]).length),[34,33,33,33,29]);
let variants=[solution()];
assert.equal(variants[0].join(''),'3453673453643753463573463543763453');
for(const i of [2,17,32])variants.push(...variants.map(w=>swap(w,i)));
assert.deepEqual(new Set(variants.map(w=>w.join(''))),longest);
console.log('Checked 40,672 prefixes, all hints, three swaps and all eight solutions.');
