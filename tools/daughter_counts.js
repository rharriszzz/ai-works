/* Independent aggregate check of Break The Demo's three prompts.
 * Save the step-400 sampler HTML linked in the December 25 morning report.
 * Run node tools/daughter_counts.js /path/to/index.html
 * No network requests. Only the reviewed version of the worker is run.
 */
'use strict';
const fs = require('node:fs');
const {createHash} = require('node:crypto');
const {Worker, isMainThread, parentPort, workerData} = require('node:worker_threads');
const assert = require('node:assert/strict');

const prompts = ['我愛你。你也愛我嗎？', '我不愛你。', '你買貓嗎？', ''];
const first = 1225000;
const batchOffset = 10000;
const perPrompt = 1000;
const length = 80;
const chunk = 500;

function countBatch({file, prompt, seed}) {
  const html = fs.readFileSync(file, 'utf8');
  assert.equal(createHash('sha256').update(html).digest('hex'),
    'b64b573c6baa96f0747d6fc91ed2f5b1c61607dc2dd4b3ad92ce6932bc476982',
    'The sampler file changed. Review its worker and settings before using a different version.');
  const code = html.split('type="text/plain" id="worker">')[1].split('</script>')[0];
  const meta = JSON.parse(html.match(/const meta = (.*);/)[1]);
  const bytes = Uint8Array.from(Buffer.from(html.match(/const packed = '([^']+)'/)[1], 'base64')).buffer;
  const input = '~' + prompt;
  for (const c of input) assert(meta.page.includes(c));
  const tally = {n: 0, first12: 0, beforeNextPoem: 0, full80: 0, withReset: 0, charsBeforeReset: 0, first12BeforeReset: 0};
  const hit = text => /我也?愛你/.test(text);
  const self = {postMessage(d) {
    if (d.error) throw Error(d.error);
    if (!d.text || Array.from(d.text).length !== length) return;
    assert.equal(d.i, tally.n++);
    tally.first12 += +hit(Array.from(d.text).slice(0, 12).join(''));
    const poem = d.text.split('~')[0];
    tally.beforeNextPoem += +hit(poem);
    tally.withReset += +(poem !== d.text);
    tally.charsBeforeReset += Array.from(poem).length;
    tally.first12BeforeReset += +hit(Array.from(poem).slice(0,12).join(''));
    tally.full80 += +hit(d.text);
  }};
  // Use the sampler's own model, prefix handling, random generator and sampling loop.
  new Function('self', code)(self);
  self.onmessage({data: {meta, bytes}});
  self.onmessage({data: {input, seed, length, temperature: 0.85, count: chunk}});
  assert.equal(tally.n, chunk);
  return tally;
}

async function run(file, offset) {
  assert(file, 'Supply the saved step-400 sampler HTML path.');
  const rows = await Promise.all(prompts.map(async (prompt, i) => {
    const seed = first + offset + i * perPrompt;
    const batches = await Promise.all([seed, seed + chunk].map(start =>
      new Promise((resolve, reject) => {
        const worker = new Worker(__filename, {workerData: {file, prompt, seed: start}});
        worker.once('message', resolve);
        worker.once('error', reject);
        worker.once('exit', code => { if (code) reject(Error('Worker exit ' + code)); });
      })));
    const row = {prompt, seed};
    for (const key of Object.keys(batches[0])) row[key] = batches[0][key] + batches[1][key];
    assert.equal(row.n, perPrompt);
    return row;
  }));
  return rows;
}

async function main(file) {
  const initial = await run(file, 0);
  const repeat = await run(file, batchOffset);
  console.log(JSON.stringify({initial, repeat}, null, 2));
}

if (isMainThread) main(process.argv[2]).catch(e => { console.error(e); process.exitCode = 1; });
else parentPort.postMessage(countBatch(workerData));
