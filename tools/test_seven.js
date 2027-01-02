'use strict';
const assert = require('node:assert/strict');
const vm = require('node:vm');
const page = require('node:fs').readFileSync(require('node:path').join(__dirname,'../calendar/seven/index.html'),'utf8');
const script = {};
vm.runInNewContext(page.split('<script>')[1].split('// DOM')[0],script);
for(let g=0;g<=9;g++) {
  const v = script.groupLabels(g);
  assert.equal(new Set(v).size,49);
  assert.equal(v[0],g===9?732:48*g);
  assert.equal(v[48],g===9?780:432);
  for(let seat=0;seat<49;seat++) {
    const visited = new Set();
    for(let r=0;r<8;r++) {
      const table=script.seats(seat,r);
      assert.ok(table.includes(seat));
      assert.equal(new Set(table).size,7);
      for (const i of table) {
        assert.ok(i>=0 && i<49);
        if (i===seat) continue;
        assert.ok(!visited.has(i));
        assert.equal(script.meeting(i,seat),r);
        visited.add(i);
      }
    }
    assert.equal(visited.size,48);
  }
}
assert.deepEqual(Array.from(script.seats(0,script.meeting(0,48)),i=>script.groupLabels(0)[i]),[0,8,16,24,32,40,432]);
for (let k=0;k<=9;k++) {
  const {small,large,tables,visits}=script.counts(k);
  assert.equal(small+large+1,tables);
  assert.equal(small*21+large*1176+171,101475);
  assert.equal(large+8*k+1,visits);
}
console.log('All pairs, eight rounds and ten groups of 49 passed.');
