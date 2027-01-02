'use strict';

const zeros = ordinates.map(x => x / 1e9);
const {PI,log,exp,sin,cos,sqrt} = Math;
const powers = new Map([[2,2],[3,3],[4,2],[5,5],[7,7],[8,2],[9,3],[11,11],[13,13],[16,2]]);
const names = {6:'2 × 3',8:'2³',9:'3²',12:'2² × 3',13:'prime',16:'2⁴'};

function limitAt(q, c = 0) {
  const p = powers.get(q);
  const scale = c ? (sin(c/2)/(c/2))**2 : 1;
  return p ? scale*log(p)/sqrt(q) : 0;
}
function wave(T, q, c = 0) {
  let s = 0;
  const x = log(q)+c/T;
  for (const z of zeros) {
    if (z>=T) break;
    s += (1-z/T)*cos(z*x);
  }
  return -4*PI/T*s;
}

// On a uniform log grid each zero contributes a sinusoid at constant phase steps.
// Rotate the unit vector to draw that curve. Readouts always use a fresh direct sum.
function series(T, q, near) {
  const left = near ? log(q)-4*PI/T : log(1.84);
  const span = near ? 8*PI/T : log(16.50)-left;
  const n = near ? 1024 : Math.max(1600,Math.ceil(0.72*T*span));
  const values = new Float64Array(n+1);
  let count = 0;
  for (const z of zeros) {
    if (z>=T) break;
    const dx = z*span/n;
    const a = cos(dx), b = sin(dx);
    const weight = (-4*PI/T)*(1-z/T);
    let x = cos(z*left), y = sin(z*left);
    for (let i=0; i<=n; i++) {
      values[i] += x*weight;
      const old = x;
      x = x*a-y*b;
      y = old*b+y*a;
    }
    count++;
  }
  return {values,left,span,n,count};
}

// DOM
const el = id => document.getElementById(id);
const buttons = [...document.querySelectorAll('.picks button')];
const fmt = x => (Math.abs(x)<0.000005 ? '0.00000' : x.toFixed(5)).replace('-', '−');
let T=500, q=8, near=false, k=0;
let lastKey='', data;
const plot=el('plot');
function draw() {
  const {width:W,height:H}=plot.getBoundingClientRect();
  if (W<90) return;
  const key=String(T)+'/'+(near?q:'all');
  if (lastKey!==key) {
    data=series(T,q,near);
    lastKey=key;
  }
  const {values,left,span,n,count}=data;
  const c=k*PI;
  const value=wave(T,q,c), target=limitAt(q,c);
  const x0=44, x1=W-11, y0=16, y1=H-44;
  const ratio=near ? (k+4)/8 : (log(q)-left)/span;
  let low=Math.min(0,...values), high=Math.max(near?limitAt(q):.75,...values);
  const step = high-low>.54 ? .2 : high-low>.22 ? .1 : high-low>.10 ? .05 :
               high-low>.03 ? .02 : high-low>.009 ? .005 : .001;
  low=Math.min(-step*.36,Math.floor(low/step)*step);
  high=Math.max(step*.5,Math.ceil(high/step)*step);
  const x=i=>x0+i*(x1-x0), y=v=>y0+(high-v)/(high-low)*(y1-y0);
  const px=x(ratio);
  let s='';
  function line(a,b,u,v,stroke='#396075',extra=''){
    s+='<line x1="'+a+'" y1="'+b+'" x2="'+u+'" y2="'+v+'" stroke="'+stroke+'" '+extra+'/>';
  }
  function text(a,b,t,color='#c1d9e1',anchor='middle'){
    s+='<text fill="'+color+'" text-anchor="'+anchor+'" x="'+a+'" y="'+b+'">'+t+'</text>';
  }
  function dot(a,b,r,color,extra=''){
    s+='<circle cx="'+a+'" cy="'+b+'" r="'+r+'" fill="'+color+'" '+extra+'/>';
  }
  function tick(v){
    if (Math.abs(v)<step/100) return '0';
    return Number(v.toFixed(3)).toString().replace('-', '−').replace('0.', '.');
  }
  for(let i=Math.ceil(low/step-1e-9); i<=Math.floor(high/step+1e-9);i++){
    const level=y(i*step);
    line(x0,level,x1,level,i===0?'#91aeba':'#395564');
    text(x0-7,level+4,tick(i*step),'#c1d9e1','end');
  }
  const gold='#ffcc7d', sea='#79e3cc';
  if (near) {
    for (let i=-4;i<=4;i++) {
      const u=x((i+4)/8);
      line(u,y0,u,y1,'#406071','stroke-dasharray="2 4"');
      if(W>450||i%2===0)text(u,y1+18,i===0?'0':(i<0?'−':'')+(Math.abs(i)===1?'':Math.abs(i))+'π',i===k?gold:undefined);
    }
    text(x(.5),H-3,'Offset c from '+q);
  } else {
    // Keep the selected integer readable on small screens.
    const labels=[px];
    for(let i=2;i<=16;i++){
      const u=x((log(i)-left)/span);
      line(u,y1,u,y1+4,'#a5c4cf');
      if(i===q || labels.every(other=>Math.abs(u-other)>(i<10?16:21))){
        text(u,y1+18,i,i===q?gold:undefined);
        labels.push(u);
      }
    }
    text(x(.5),H-3,'x on a logarithmic scale');
  }
  line(px,y0,px,y1,gold,'stroke-opacity=".75" stroke-dasharray="3 4"');
  function path(get,stroke,attrs){
    let d='';
    for (let i=0; i<=n; i++) d+=(i?'L':'M')+x(i/n).toFixed(2)+' '+y(get(i)).toFixed(2);
    s+='<path fill="none" d="'+d+'" stroke="'+stroke+'" stroke-linejoin="round" '+attrs+'/>';
  }
  path(i=>values[i],sea,'stroke-width="2"');
  if (near) path(i=>limitAt(q,(i/n-.5)*8*PI),gold,'stroke-width="2" stroke-dasharray="6 5"');
  else for (const p of powers.keys()) {
    dot(x((log(p)-left)/span),y(limitAt(p)),3.5,gold);
  }
  dot(px,y(value),4.5,sea,'stroke="#112d3a" stroke-width="1.5"');
  dot(px,y(target),6,'none','stroke="'+gold+'" stroke-width="2"');
  plot.setAttribute('viewBox','0 0 '+W+' '+H);
  plot.innerHTML=s;
  const point=q*exp(c/T);
  el('probe').textContent=near?'x = '+point.toFixed(5):'At x = '+q;
  el('factor').textContent=q+(q===13?' is ':' = ')+names[q];
  el('finite').textContent=fmt(value);
  el('atlimit').textContent=fmt(target);
  el('total').textContent=count.toLocaleString('en-US')+' zeros';
  el('theory').textContent=near?'Limiting shape':'Limiting heights';
  el('expected').classList.toggle('curve',near);
  el('offsets').hidden=!near;
  el('modes').lastElementChild.textContent='Zoom in on '+q;
  const why=!powers.has(q)
    ? q+' has two distinct prime factors. The sum tends to zero here, even if we follow a fixed offset as we zoom in.'
    : Math.abs(k)===3
    ? 'At '+(k<0?'−':'+')+'3π we are past the first dip. The limit is positive, about 4.5% of the central height. '+(value<0?'This cutoff still gives a negative sum.':'The finite sum here is already positive.')
    : k!==0
    ? 'This is the first zero of the limiting shape. With a finite cutoff the sum can dip below zero.'
    : 'The base prime is '+powers.get(q)+'. The predicted height is log '+powers.get(q)+' divided by √'+q+'. '+(near?'Try ±2π, then ±3π.':'Choose '+(q===8?'6 to see the missing peak.':'8 to compare.'));
  el('why').textContent=why;
  plot.setAttribute('aria-label',(near?'Close-up of '+q+' at offset '+k+' times pi. ':'Range from 1.84 to 16.50. ')+count+' zeros. At '+point.toFixed(5)+' the sum is '+fmt(value)+', approaching '+fmt(target)+'.');
  for (const b of buttons) {
    const d=b.dataset;
    const active= d.t ? T===+d.t : d.q ? q===+d.q : d.view ? (d.view==='near')===near : k===+d.k;
    b.setAttribute('aria-pressed',String(active));
  }
}
for (const button of buttons) button.addEventListener('click',()=>{
  const d=button.dataset;
  if(d.t) T=+d.t;
  if(d.q){q=+d.q; k=0;}
  if(d.view){near=d.view==='near'; k=0;}
  if(d.k) k=+d.k;
  draw();
});
el('try').addEventListener('click',()=>{
  T=500;q=8;near=true;k=3;
  draw();
  el('cutoffs').querySelector('[data-t="2000"]').focus({preventScroll:true});
  document.querySelector('figure').scrollIntoView({block:'start'});
});
new ResizeObserver(draw).observe(plot);
draw();
