// Run the reader's arithmetic and filters without a browser or a network request.
const assert=require('node:assert/strict');
const {readFileSync}=require('node:fs');
const {join}=require('node:path');
const vm=require('node:vm');
const html=readFileSync(join(__dirname,'../calendar/tensor-curve/index.html'),'utf8');
const definitions=html.split('<script>')[1].split('// DOM')[0];
const papers=JSON.parse(html.split('id="papers" type="application/json">')[1].split('</script>')[0]);
const {primes,reading,selectPapers,levels}=vm.runInNewContext(
  definitions+'\n({primes,reading,selectPapers,levels})');
for(let n=2;n<=12;n++){
  const rho=(n-1)/2;
  const expected=[];
  for(let s=rho;s>0;s--)expected.push(rho**2-s**2);
  assert.deepEqual(Array.from(levels(n)),expected);
}
assert.deepEqual([...levels(7)],[0,5,8]);
const powers={2:1,3:1,4:2,5:1,7:1,8:3,9:2,11:1,13:1,16:4};
for(let n=1;n<=16;n++){
  let hits=0;
  for(const p of primes){
    const {k,laps,part}=reading(n,p);
    assert.ok(part>=0&&part<1);
    assert.ok(Math.abs(p**laps-n)<1e-12);
    if(!k)continue;
    hits++;
    assert.equal(p**k,n);
    assert.equal(k,powers[n]);
    assert.equal(part,0);
  }
  assert.equal(hits,Number(n in powers));
}
for(const [group,n] of Object.entries({all:39,start:5,zeros:7,gamma:5})){
  assert.equal(selectPapers(papers,group,'').length,n);
}
for(const [id] of papers){
  assert.deepEqual(selectPapers(papers,'all',' '+id.toLowerCase()+' ').map(p=>p[0]),[id]);
}
assert.equal(selectPapers(papers,'zeros','XXIX').length,0);
assert.ok(selectPapers(papers,'all','Langlands').length>=2);
console.log('Checked prime returns through 16, all paper numbers and four filters.');
