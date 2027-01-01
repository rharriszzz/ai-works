// Exercise the mathematical definitions shared with the browser, offline.
const assert=require('node:assert/strict');
const {createHash}=require('node:crypto');
const {readFileSync}=require('node:fs');
const {join}=require('node:path');
const vm=require('node:vm');

function definitions(page,keys){
  const html=readFileSync(join(__dirname,'../calendar',page,'index.html'),'utf8');
  const source=html.split('<script>')[1].split('// DOM')[0];
  return vm.runInNewContext(source+'\n({'+keys+'})');
}
const {color,triangles,obstruction}=definitions('ramsey','color,triangles,obstruction');
const bytes=[],hist=new Map();
for(let i=0;i<50;i++)for(let j=0;j<50;j++){
  const c=color(i,j);
  assert.equal(c,color(j,i));
  bytes.push(c);
  if(i>=j)continue;
  assert.equal(triangles(i,j,c).length,0);
  for(let t=1;t<=4;t++)if(t!==c){
    const targets=triangles(i,j,t);
    assert.equal(targets.length===0,i<48&&j>=48&&t===4);
    hist.set(targets.length,(hist.get(targets.length)||0)+1);
  }
}
// Compare the browser matrix with the Python reconstruction checked against graph6.
assert.equal(createHash('sha256').update(Buffer.from(bytes)).digest('hex'),
  '7f34b72c403948c6ed870855364d36e3551444cf5fa5655d06d6e8efa52cc184');
assert.deepEqual(Object.fromEntries(hist),{0:96,1:240,2:480,3:960,4:720,5:288,6:840,15:48,16:3});
for(let i=1;i<=4;i++)for(let j=1;j<=4;j++){
  const {point,shade}=obstruction(i,j);
  if(point===51)assert.equal(i===4&&j===4&&shade===4,true);
  else {
    assert.equal(shade,point===49?i:j);
    assert.equal(Array.from({length:50},(_,x)=>color(point-1,x)).filter(c=>c===shade).length,16);
  }
}
const {sample,miss}=definitions('sampling','sample,miss');
let hits=0,total=0;
for(let k=0;k<1024;k++){
  let bit=0;
  const r=sample(1,()=>(k>>(bit++)&1) ? .25 : .75);
  hits+=r.hits;total+=r.mean;
}
assert.equal(hits,1);
assert.equal(total/1024,1034);
assert.equal((100*miss(100)).toFixed(2),'90.69');
assert.equal((100*miss(10000)).toFixed(2),'0.01');
console.log('Verified all single-link changes, 16 extensions and all 1,024 coin sequences.');
