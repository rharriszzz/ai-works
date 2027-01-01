// Exercise both finite examples from the January 1 afternoon report, offline.
'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');

function load(page, symbols) {
  const html=fs.readFileSync(path.join(__dirname,'../calendar',page,'index.html'),'utf8');
  const source=html.split('<script>')[1].split('// DOM')[0];
  return vm.runInNewContext(source+'\n({'+symbols+'})');
}

const {search,witnesses,example}=load('schur','search,witnesses,example');
const rows=search(13,3);
assert.equal(rows.length,18);
assert.equal(new Set(rows.map(r=>r.join(''))).size,18);
for(const r of rows) {
  for(let x=1;x<=13;x++) for(let y=1;x+y<=13;y++)
    assert.ok(r[x]!==r[y]||r[x]!==r[x+y]);
  for(let c=0;c<3;c++) {
    const blocks=witnesses(r,c);
    assert.ok(blocks.length>0);
    for(const [x,y] of blocks) {
      assert.equal(x+y,14);
      assert.equal(r[x],c);
      assert.equal(r[y],c);
    }
  }
}
assert.equal(rows.filter(r=>r[1]===0&&r[2]===1).length,3);
assert.equal(search(14,3).length,0);
assert.equal(search(4,2).length,2);
assert.equal(search(5,2).length,0);
for(const [m,a,q,k] of [[2,1,25,4],[2,2,121,6],[3,1,125,6]]) {
  const ex=example(m,a);
  assert.equal(ex.q,q);
  assert.equal(ex.cells[0].c,-1);
  assert.equal(ex.pairs,(q-1)*q/2);
  assert.equal(ex.bad,0);
  assert.equal(new Set(ex.cells.slice(1).map(v=>v.c)).size,k);
  for(const {x,c,digits} of ex.cells.slice(1)) {
    assert.ok(digits.every(t=>t>=1-ex.b && t<2*ex.b));
    const value=digits.reduceRight((v,t)=>v*ex.d+t,0);
    assert.equal(((value%q)+q)%q,x);
    for(let y=1;y<q;y++)
      if(c===ex.cells[y].c) assert.notEqual(ex.cells[(x+y)%q].c,c);
  }
}
const {product,coefficients,paths,info}=load('checks','product,coefficients,paths,info');
assert.equal(info.length,14);
assert.ok(Math.abs(product(3).value-25/16)<1e-14);
assert.equal(product(100).primes.at(-1),541);
assert.ok(product(100).value>1.644 && product(100).value<Math.PI**2/6);
assert.deepEqual(Array.from(coefficients(12)),[0,1,-24,252,-1472,4830,-6048,-16744,84480,-113643,-115920,534612,-370944]);
const full=fs.readFileSync(path.join(__dirname,'../calendar/checks/index.html'),'utf8');
const data=JSON.parse(full.split('id="records">')[1].split('</script>')[0]);
const links=new Set();
for(const [i,row] of data.rows.entries()) {
  const p=paths(i,row);
  assert.ok(p.src.includes(i<11?'ComparatorChallenges/':i===13?'28-statements/':'24-statements/'));
  for(const tag of row.steps.concat(Object.keys(row.extra))) {
    const url=p.log(tag);
    assert.ok(url.endsWith('/'+row.id+'-'+tag+'/log'));
    links.add(url);
  }
}
assert.equal(links.size,161);
console.log('Schur colorings, all modular pairs, Euler products, tau coefficients and 161 log URLs passed.');
const {replies,state,red,blue}=load('book','replies,state,red,blue');
const free=[];
for(let u=0;u<=6;u++) for(let v=u+1;v<=(u===6?7:6);v++) {
  const key=String(u)+v;
  if(!red.includes(key)&&!blue.includes(key)) free.push(key);
}
assert.deepEqual(Object.keys(replies).sort(),free.sort());
assert.equal(Object.values(replies).filter(v=>v==='T').length,6);
for(const count of [0,1,4,7,100]) for(const win of [false,true]) {
  const {vertices,edges}=state(count,win);
  const triangles=Object.keys(vertices).filter(k=>['X','Y'].every(side=>
    edges.some(([a,b,cls])=>a===side&&b===k&&cls!=='wait'&&cls!=='redline')));
  assert.equal(triangles.length,win?4:3);
}
console.log('The blue threat and all twelve moves at position 370 passed.');
