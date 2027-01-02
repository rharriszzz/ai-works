'use strict';
const $ = id => document.getElementById(id);
const archive = JSON.parse($('data').textContent);
const {reports, items} = archive;
const subjects = {
  mathematics: ['Mathematics','#265db4','#e8effd'],
  science: ['Science','#007462','#def3ee'],
  physics: ['Physics','#3659a1','#e9f0fe'],
  'condensed-matter': ['Condensed matter','#80421c','#fff0d9'],
  electronics: ['Electronics','#006560','#daf3ed'],
  semiconductors: ['Semiconductors','#75408b','#f4eafa'],
  'ai-research': ['AI research','#7244a6','#f1eafb'],
  'ai-society': ['AI and society','#993462','#fbe7f1'],
  'ai-music': ['AI for music','#006783','#dff4fc'],
  arts: ['Creative works','#ad482c','#fcebe3']
};
const stageLabels={product:'Available product',samples:'Limited samples',prototype:'Prototype',research:'Research'};
const isHardware=()=>['electronics','semiconductors'].includes(state.subject);
const roles = {recommendations:'Recommendation', updates:'Research update', readings:'Reading', references:'Reference', studies:'Study', leads:'Lead', resources:'Resource', corrections:'Correction', retrospective:'Retrospective'};
const repo = 'https://github.com/rharriszzz/ai-works/blob/main/';
const escapeHTML = s => String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const icon = name => '<svg class="ico" aria-hidden="true"><use href="#'+name+'"/></svg>';
const link = (url,label,cls='') => '<a class="'+cls+'" target="_blank" rel="noopener noreferrer" href="'+escapeHTML(url)+'">'+escapeHTML(label)+'</a>';
const norm = s => s.normalize('NFKD').replace(/\p{Mark}/gu,'').toLowerCase().replace(/['’]/g,'').replace(/[\p{P}\p{S}]+/gu,' ').trim();
const iso = d => d.toISOString().slice(0,10);
const asDate = s => new Date(s+'T00:00:00Z');
const fmt = (s,opts={month:'short',day:'numeric',year:'numeric'}) => asDate(s).toLocaleDateString('en-US',{timeZone:'UTC',...opts});
const monthLabel = s=>fmt(s+'-01',{year:'numeric',month:'long'});
const lastOf = m=>iso(new Date(Date.UTC(+m.slice(0,4),+m.slice(5),0)));
const plusMonth = (m,n)=>iso(new Date(Date.UTC(+m.slice(0,4),+m.slice(5)-1+n,1))).slice(0,7);
const maxDate = a => a.slice().sort().at(-1);
const latest = maxDate(reports.map(r=>r.date));
const savedKey = 'research-calendar.saved.v1';
let bookmarks;
try{bookmarks=new Set(JSON.parse(localStorage.getItem(savedKey)||'[]'))}catch{bookmarks=new Set()}
let persistent=true;
const state={month:latest.slice(0,7),subject:'',saved:false,day:'',report:null,route:false};
const names = k=>subjects[k][0];
const countText = n=>n+' '+(n===1?'entry':'entries');
const byId = new Map(items.map(item=>[item.id,item]));
const calendarMonths = [...new Set(items.flatMap(i=>i.events.map(e=>e.calendarDate.slice(0,7))))].sort();
const symbols = (n,fn)=>Array.from({length:n},(_,k)=>fn(k)).join('');
const ellipse=(x,y,a,b,r,color='',o=1)=>'<ellipse cx="'+x+'" cy="'+y+'" rx="'+a+'" ry="'+b+'" transform="rotate('+r+' '+x+' '+y+')" opacity="'+o+'" '+(color?'stroke="'+color+'"':'')+'/>';
const circle=(x,y,r,fill)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" stroke="none" fill="'+fill+'"/>';
$('orbit').innerHTML='<g fill="none" stroke-width=".85">'+
 symbols(35,k=>ellipse(277,91,173,51, k*4.05-66, k%6===0?'#f1bd7c':'#85ccc3',k%6===0?.86:.59))+
 ellipse(277,91,255,70,-14,'#f2ce92',.75)+ellipse(277,91,220,55,16,'#9cdad2',.57)+
 circle(74,139,4.9,'#fac885')+circle(474,36,3,'#8dd7cb')+circle(150,23,3.5,'#8dd7cb')+
 circle(394,126,4,'#ffca83')+circle(277,91,6,'#f2bf79')+'</g>';
function tile(k){
  let shape;
  if(k==='science')shape=symbols(3,i=>ellipse(34,34,25,10,60*i+28))+circle(34,34,3,'currentColor')+circle(48,19,2.5,'currentColor');
  if(k==='physics')shape=symbols(5,i=>'<path d="M7 34Q20 '+(3+6*i)+' 34 34T61 34" transform="rotate('+i*12+' 34 34)"/>');
  if(k==='condensed-matter')shape=symbols(4,i=>'<path d="M13 '+(13+14*i)+'h42M'+(13+14*i)+' 13v42"/>')+
    symbols(16,i=>circle(13+14*(i%4),13+14*Math.floor(i/4),2.7,'currentColor'));
  if(k==='electronics')shape='<path stroke-width="2" d="M6 25H22L25 18L30 32L35 18L40 32L45 25H60V47H37M31 47H8V25M31 38V56M37 38V56"/>';
  if(k==='semiconductors')shape='<rect x="18" y="18" width="32" height="32" rx="4"/><rect x="25" y="25" width="18" height="18"/>'+
    symbols(4,i=>'<path transform="rotate('+i*90+' 34 34)" stroke-width="2" d="M22 18V10M30 18V10M38 18V10M46 18V10"/>');
  if(k==='ai-music')shape=symbols(5,i=>'<path opacity=".5" d="M10 '+(23+i*6)+'h48"/>')+
    '<path d="M26 43V19L49 13V37M26 23L49 17" stroke-width="2"/>'+
    '<g fill="currentColor"><ellipse cx="21" cy="44" rx="5" ry="3.5"/><ellipse cx="44" cy="38" rx="5" ry="3.5"/></g>';
  if(k==='mathematics')shape=symbols(15,i=>'<rect x="16" y="16" width="36" height="36" transform="rotate('+i*6+' 34 34) scale('+(1-i*.044)+') translate('+(34/(1-i*.044)-34)+' '+(34/(1-i*.044)-34)+')"/>');
  if(k==='arts')shape=symbols(14,i=>'<path d="M'+(9+3.7*i)+' 34 v-'+(3+17*Math.sin(i/2)**2)+' v'+(6+34*Math.sin(i/2)**2)+'"/>');
  if(k==='ai-research')shape=symbols(8,i=>ellipse(34+10*Math.cos(i*Math.PI/4),34+10*Math.sin(i*Math.PI/4),13,9,45*i));
  if(k==='ai-society')shape=ellipse(27,28,18,14,0)+ellipse(41,40,18,14,0)+
    '<path d="M17 40l-3 8 11-6M51 52l3 8-11-6"/>'+symbols(3,i=>circle(27+i*7,34,1.6,'currentColor'));
  return '<svg class="art" viewBox="0 0 68 68" aria-hidden="true" style="background:'+subjects[k][2]+';color:'+subjects[k][1]+'" fill="none" stroke="currentColor" stroke-width="'+(k==='arts'?2.5:1.25)+'" stroke-linecap="round">'+shape+'</svg>';
}
const tiles = Object.fromEntries(Object.keys(subjects).map(k=>[k,tile(k)]));
for(const i of items){
  i.search=norm([i.id,i.original,i.title,i.creator,i.stage&&stageLabels[i.stage],i.beyondSilicon?'Beyond silicon':'',i.categories.includes('condensed-matter')?'solid state':'',i.format,i.medium,i.summary,i.ai,...i.categories.map(names),...(i.tags||[]),...(i.notes||[]),...(i.evidence||[]),...(i.moments||[]).map(m=>m.label),i.url,...(i.related||[]),...i.events.flatMap(e=>[reports[e.report].title,e.note])].join(' '));
}
$('sub').textContent=Object.keys(subjects).length+' subjects  ·  '+countText(items.length)+'  ·  Since '+fmt(archive.start);
for(const f of [...new Set(items.map(i=>i.format))].sort())$('format').add(new Option(f,f));
function resetDates(){
  const [min,max]=[archive.start,latest];
  for(const field of [$('start'),$('end')]){
    field.min=min; field.max=max;
  }
  $('month').replaceChildren();
  for(let m=min.slice(0,7);m<=max.slice(0,7);m=plusMonth(m,1))$('month').add(new Option(monthLabel(m),m));
  $('start').value=archive.start;
  $('end').value=max;
  state.day='';state.month=max.slice(0,7);
}
function reset(clearHash=true){
  if(clearHash&&/^#(month|published|recorded|subject|search|route)=/.test(location.hash))history.replaceState(null,'',location.href.split('#')[0]);
  Object.assign(state,{saved:false,subject:'',report:null,route:false});
  $('beyond').checked=false;
  $('stage').value=$('kind').value=$('format').value=$('query').value='';
  resetDates();render();
}
function dateOf(e){return reports[e.report].date}
function matching(){
  const query=norm($('query').value);
  const terms=query.split(/\s+/);
  const from=$('start').value, to=$('end').value;
  const kind=$('kind').value, format=$('format').value;
  const days=new Map(),matches=[],counts={'':0};
  for(const item of items){
    if(query==='researcher evaluations'&&!item.tags?.includes('Researcher evaluations'))continue;
    if((state.saved&&!bookmarks.has(item.id))||(format&&item.format!==format)||!terms.every(t=>item.search.includes(t)))continue;
    const valid=item.events.filter(e=>(!kind||kind===e.role)&&(state.report==null||state.report===e.report)&&
      (!state.route||reports[e.report].route?.includes(item.id)));
    if(!valid.length)continue;
    const hardwareMatch=!isHardware()||((!$('stage').value||item.stage===$('stage').value)&&
      (!$('beyond').checked||item.beyondSilicon));
    const subjectMatch=hardwareMatch&&(!state.subject||item.categories.includes(state.subject));
    const dates=new Set(valid.map(e=>e.calendarDate));
    if(subjectMatch)for(const d of dates){
      if(!days.has(d))days.set(d,[]);
      days.get(d).push(item);
    }
    const date=maxDate([...dates].filter(d=>d>=from&&d<=to&&(!state.day||state.day===d)));
    if(!date)continue;
    counts['']++;
    for(const k of item.categories){
      if(hardwareMatch||!['semiconductors','electronics'].includes(k))counts[k]=(counts[k]||0)+1;
    }
    if(!subjectMatch)continue;
    const events=valid.filter(e=>e.calendarDate===date);
    const role=Object.keys(roles).find(r=>events.some(e=>e.role===r));
    // Reports are appended in publication order. Keep a later same-day verdict visible.
    const note=events.slice().reverse().find(e=>e.note)?.note;
    matches.push({item,date,role,note});
  }
  const priority=[...(singleVideo?[singleVideo.id]:[]),'flt-speedrun',
    'flatten-two','a9q-0ERA-_I','liu-yau','leak-two','kiss-841','QDATETClUVg','ramanujan-gln','liu-students','paw-four',
    'acoustic-drop','sodium-chains','simplex-nine','zjpUaWNtD3g','7q2GcU_tW1I','YZYe7pswYWA','another-spin','induction-gln',
    'mawia-gln','cap-simplex','kagome-spin','cactus-spin','liu-groups','rack-optics','g2-transfer','zeta-waves','BvCTX8GfvL0','five-gaussians','prime-gap-pairs','tables-781','-XdAJqlO8vI','israel-power-sums','njl-pure','stadium-overlap','vu-uniform','bhargava-ii','krieger-blowup','E9DJaDxH8mo','HcVmpxyLFwY','stirling-family','twist-orders','dephase-spin','kagome-rectangles','rossby-reflection','latin-duplex','caDSzRgSDPo','multiply-modes','modes-prefix','sparse-rotations','tensor-checks','ramsey-draw','schur-order','gln-bridges','ayDjBYgv9C8','network-capacity','vortex-filament','five-orbits','samarium-zero','ramsey-59','ma-spectrum','yong-histories','eto-curve','ib-mA3sG1bs','bc4-1zymQdU','nitride-depth','hodge-standard','rubinstein-gln','wise-groups','hat-rigidity','loopspice','spin-diode','ace-flash-withdrawn','arithmetic-tensor-curve','WnDyNPVCa5Y','euler-gamma','ns-robust','vacuum-collapse','newtonian-escape','plane-seven','burnett-time','flatten','cluster-13','daley-exits','lost-key','FZfvses7xd4','skills-qwen','cerium-magnets','PMbW2hWV_6k','decagon-four','tables-337','cake-envy','gyro-stuck','song-function-fields','gln-cubic','64XffnoYKFg','lloyd-2d','diamond-tip','erbium-buffer','baiying-abc','spins-interlock','5BOXrBIlmK4','earth-moon','three-handles','cylinder-50','gln-rank-two','3hO_s4Ttd-8','weights-nine','diamond-bulk','MHw9cvxLXxc','xI4yWEsLKu8','round-robin-eight','treewidth-planar','rainbow-five','musense-tag','pinwheel-34','cube-47','baez-p7','big-bang-diamonds','auq3Hl7gzJs','sizBmCIgSzA','hyper-ant','water-moire','abc-gln-282','chem-scientist','groovamusic','alman-dft','llrxFyNHKkw','forest-267','after42-four','tide-svc','tau-depth-one','hadamard-pairs','patch-conductivity','minimax-bernstein','fermi-orbits','perovskite-dot','powerful-lean','XDi64vQ1tCA','raum-gln','wu-gln','vIPKvwG3J8c','baez-replies','pythagorean-all','packing-11','alscn-tin','Wm_ty0r23iU','-1r0foFj3bY','rh-proof-atlas','gln-checks','barton-gln-full','gln-overlap','baez-p6','triangle-17','WxfE5FoTWPQ','inp-photonic','copper-roughness','diamond-charge','2kvJ-I3m5H8','photonbench','stable-nine','barton-rh-subset','AYq0jhQBaRM','billiard-times','layered-pauli','baez-p5','y76dO56uMIs','ias-division','ramanujan-70','chen-closing','barton-gln','degree-game','diamond-echo','X-MrGwSq5x8','plane-420','round-tables','dEVUis_uG-Y','liu-hypersurfaces','bsd-full-checks','liu-function-fields','liu-barton','cube-walk','8aVm6yS70ug','gan-three-channels','diamond-lead','wt6z7ppviBw','graceful-gnang','physics-rh-review','gln-guide','sic-uv-310','sic-vanadium','sic-ageing','nex-two-pins','pma-editable','atiRsVO3Xy8','YhCgvvIt9Ac','8NTg0RBrd8Y','tromino-check','rank32-pair','causal-orders','strain-graphene','smale-six','divisor-window','zeta-joint','wqi0YxhMH84','D95ohiGqzag','hydrogen-mt2','junction-hydrogen','hall-fe3gate2','nuscope-tagging','avnDSz1ae_c','jv14_NHjvjg','P9F8cR078y8','hadamard-7924','polygon-quarter','five-cell-tiling','reverse-196','iQwEl8P-W5g','aldtwin','bose-strips','ga-melt','chiplet-serving','cu-bond-line','HOtfvm7nNnc','hly6nOCzS2s','semiconductor-guide','diamond-nims','spin-spectrometer','graphite-heat',...(featured.route||[]),'cycle-formula','primitive-word','kpz-chain','gvOTlAFORvo','axiom-families','VlRx5INrRS8','erdos-1045','mazur-tower','axiom-higher','adjoint-twist','du-complement','hear-stability','spin-boundary','pouly-factor','lq7cnQjgPxk','guard25','axiom-critical','pouly-cubic','prime-span-16158','dephasing-memory','2qA4DYTzC3o','k0drL5IIkGw','bsd-full','heptagon-56','pouly-52','seam-graph','3M4Hnus-lgU','e6JRZGnanKc','heptagon-60','halving-fails','paired-votes','li-tiny','li-fixed-residue','worm-fifteen','atom-convex','spin-nematic','horton-63','schur-growth','cosmic-charge','borsuk-44','hadamard-64m','heptagon-63','drum-ranks','two-inspiral','magic-finite','triple-ranks','heptagon-65','hanoi-counts','heron-five','hydrogen-sound','octal-losing','kirchhoff-string','rainbow-triangles','heptagon-cap','h-dibaryon','daughter-counts','sardines','heptagon-67','cue-series','helium-sounds','local-euler','goldbach-input','rh-stairs','rh-catch','bin-pairs','diffusion-pairs','gonality-grid','vo-operator','f7pSjHisPMc','sFDsdaEQS3Y','soare-lean','welsh-rings','silent-earth','silent-earth-two','dysprosium-sound','khas6BgINLQ','NjELrBIp_Y0','B-95mZt5ye8','Yit2bcNlpiI','UVQyDIuDayU','lake-fan','eim-sonnet','RJ3zLC-AkdM','FgECThanfZA','chromatic-4618','movie-clock','horizon-local','lean-to-lemmas','triplet-chromium','shifted-duffin','distances-no-three','lhcb-phi-pair','eim1','eto-tensors','hear-surface','euler-445','horizon-arms','guth-katz-planar','price-planar','horizon-loops','ant-18','space-triangles','e-blocks','stellarator-24','maxdet-51','animating-worlds','chromatic-golden','mandelbrot-local','repdigit-threshold','single-spin-squeeze','quantum-grating','five-epsilon','metr-anthropic-dec','proof-handovers','cube-tours','hard-sphere-noise','infinite-tiling','sum-free-third','worm-direct','binary-cube-exceptions','square-suffix','goldfeld-martin','atlas-higgs-muons','Pv1J7eaj8ho','spin-retrodiction','metop-sgb1','smale-thirteen','moser-nine','four-binary-squares','three-binary-squares','ordinal-shares','safety-cases-dec','financial-services-astra','hottest-black-hole','sphere-six','binary-triples','ywGzxi8t8Fw','factorial-families','milne-abelian','design-intent','neptune-desert','k_KzWBDkSM8','pacioli','three-row-pawns','claude-56','00kk7jS36nY','bloch-4528','lens-lines','odd-perfect-abc','q6UwmNPJ2cM','tetris-three','same-edge-counts','octagon-turan','books-28','quanta-bsd','squares-disjoint','cover-16-7-3','hadfield-unique','eto-bsd','squared-697','voyager-ada','ada-cosmos','totally-real-bsd','alpoge-17','sun-seventeen','khawwam','tournament-64','ramsey-cycle-short','iaIAOjUN9uU','packing-strict','refuto','bsd-sutherland','ErM6EZNoC64','baykur-sphere','palindrome-36','elliptic-coefficient','1JvyLGd2Sfs','bsd-rank','sernau-sutherland','liu-zeros','liu-artin-zeros','regular-quadruples','lai-catalan','abc-pr-one','brownian-grh','lavi-bunching','liu-abc','prime-gap-156','grantham-lucas','alpoge-statement','sernau-rewrite','4Agt8OYyZm0','gnOr9TbViPk','y9RlD4GiNHY','alpoge','XLPs89mkHuw','filament','mhs-arm','steiner-xu','beal','gas','decision','gwV6j6MjZtY','5470AZ49V-Y','twEZnlF8jdY','Qltb4iDnizw','AzjjTxkaspg','paths','tilings'];
  function order({item,role}){
    const route=state.report!=null && reports[state.report].route;
    if(state.route&&route)return route.indexOf(item.id);
    const position=priority.indexOf(item.id);
    return position<0?priority.length+Object.keys(roles).indexOf(role):position;
  }
  matches.sort((a,b)=>b.date.localeCompare(a.date)||order(a)-order(b)||a.item.title.localeCompare(b.item.title));
  return {days,matches,counts};
}
function renderDates(days){
  const m=state.month,[min,max]=[archive.start,latest];
  $('month').value=m;
  $('prev').disabled=m<=min.slice(0,7);
  $('next').disabled=m>=max.slice(0,7);
  const offset=asDate(m+'-01').getUTCDay();
  let html='';
  for(let i=1;i<=+lastOf(m).slice(-2);i++){
    const d=m+'-'+String(i).padStart(2,'0'), entries=days.get(d)||[];
    const groups=new Set(entries.flatMap(e=>e.categories));
    const dots=Object.keys(subjects).filter(k=>groups.has(k)).map(k=>'<i class="dot" style="--color:'+subjects[k][1]+'"></i>').join('');
    const selected=state.day===d;
    const title=fmt(d)+' · '+countText(entries.length);
    html+='<button data-day="'+d+'" aria-label="'+title+'" title="'+title+'" aria-pressed="'+selected+'" class="'+(entries.length?'busy ':'')+(selected?'active':'')+'" '+(i===1?'style="grid-column:'+(offset+1)+'" ':'')+(!entries.length?'disabled':'')+'>'+i+'<span class="dots">'+dots+'</span></button>';
  }
  $('days').innerHTML=html;
  $('thismonth').textContent=monthLabel(m).split(' ')[0]+' only';
}
function runtime(seconds){
  const minutes=Math.floor(seconds/60);
  const two=n=>String(n).padStart(2,'0');
  return (minutes>=60?Math.floor(minutes/60)+':'+two(minutes%60):minutes)+':'+two(seconds%60);
}
function meta(i,role){
  const stage=i.stage?'<span class="stage">'+escapeHTML(stageLabels[i.stage])+'</span>':'';
  const tags=i.categories.map(k=>'<strong style="--color:'+subjects[k][1]+'">'+names(k)+'</strong>').join(' ');
  const duration=i.duration?runtime(i.duration):'';
  return '<div class="meta">'+tags+stage+[i.format,duration,roles[role]].filter(Boolean).map(s=>'<span>'+escapeHTML(s)+'</span>').join('')+'</div>';
}
function saveControl(i){
  const marked=bookmarks.has(i.id);
  const label=(marked?'Remove bookmark for ':'Save ')+i.title;
  return '<button class="save" aria-label="'+escapeHTML(label)+'" title="'+escapeHTML(label)+'" data-save="'+escapeHTML(i.id)+'" aria-pressed="'+marked+'">'+icon('mark')+'</button>';
}
function routeLabel(report){
  const seconds=report.route.reduce((s,id)=>s+(byId.get(id).duration||0),0);
  return report.route.length+(report.route.length===1?' pick · ':' picks · ')+runtime(seconds);
}
// Keep the day's digest and viewing route available after a score correction.
const digest=reports.findLastIndex(r=>r.date===latest&&!r.correctionOnly);
const newest=digest>=0?digest:reports.findLastIndex(r=>r.date===latest);
const featured=reports[newest];
const newestItems=items.filter(i=>i.events.some(e=>e.report===newest));
const singleVideo=newestItems.length===1&&newestItems[0].format==='Video'?newestItems[0]:null;
const talk={
  'public lecture':'lecture',
  'podcast interview':'interview',
  'researcher evaluation':'evaluation',
  'year in review':'review'
}[singleVideo?.medium];
if(talk){
  $('latest').innerHTML=link(featured.url,'Read '+talk+' notes')+link(singleVideo.url,'Watch '+talk+' · '+runtime(singleVideo.duration));
}else{
  $('latest').innerHTML=link(featured.feature||featured.url,featured.feature?'Read the essay ↗':'Read '+fmt(latest,{month:'short',day:'numeric'})+' digest ↗')+
    (featured.route?'<button data-report="'+newest+'" data-route="1">'+routeLabel(featured)+'</button>':'');
}

function render(){
  $('hardware').hidden=!isHardware();
  const {days,matches,counts}=matching();
  renderDates(days);
  $('subjects').innerHTML=['',...Object.keys(subjects)].map(k=>'<button class="subject" data-subject="'+k+'" aria-pressed="'+(state.subject===k)+'"><i class="dot" style="--color:'+(k?subjects[k][1]:'#678582')+'"></i>'+(k?names(k):'All subjects')+'<span>'+(counts[k]||0)+'</span></button>').join('');
  $('count').textContent=bookmarks.size||'';
  $('saved').setAttribute('aria-pressed',state.saved);
  const current=state.report==null?'':reports[state.report].title+(state.route?' · '+routeLabel(reports[state.report]):'');
  const limits=state.day?fmt(state.day):fmt($('start').value)+' – '+fmt($('end').value);
  $('dateText').textContent=limits;
  $('summary').textContent=countText(matches.length)+' · '+limits+(current?' · '+current:'')+(persistent?'':' · Bookmarks are temporary in this browser.');
  const query=norm($('query').value);
  const unplaced=query&&!state.saved&&state.report===null&&(!state.subject||state.subject==='arts')&&
    !$('format').value&&['','leads'].includes($('kind').value) ?
      archive.undated.filter(u=>query.split(/\s+/).every(t=>norm(u.title+' '+u.summary).includes(t))):[];
  $('unplaced').innerHTML=unplaced.map(u=>'<p>'+link(u.url,u.title)+' · '+escapeHTML(u.summary)+'</p>').join('');
  let html='';
  for(const date of new Set(matches.map(m=>m.date))){
    const group=matches.filter(m=>m.date===date);
    html+='<div class="heading"><h2>'+fmt(date,{weekday:'long',day:'numeric',month:'long',year:'numeric'})+'</h2><span>'+countText(group.length)+'</span></div>';
    for(const {item:i,role,note} of group){
      const preview=note&&i.events.some(e=>dateOf(e)!==date)&&role!=='recommendations'?note:i.summary;
      html+='<article class="card">'+tiles[i.categories[0]]+'<div>'+meta(i,role)+
      '<h3><button data-id="'+escapeHTML(i.id)+'">'+escapeHTML(i.title)+'</button></h3>'+
      '<p>'+escapeHTML(preview)+'</p><div class="by">'+escapeHTML(i.creator)+(i.warning?' · '+escapeHTML(i.warning):'')+'</div></div>'+saveControl(i)+'</article>';
    }
  }
  $('stream').innerHTML=html||(unplaced.length?'':'<div class="empty panel"><h3>'+(state.saved&&!bookmarks.size?'No bookmarks yet':'No entries match this view')+'</h3><p>'+(state.saved&&!bookmarks.size?'Use the bookmark beside a title to save it on this device.':'Try a broader date range or clear the filters.')+'</p><button id="emptyReset">Show all entries</button></div>');
}

const dialog=document.querySelector('dialog');
function pop(html){
  $('content').innerHTML=html;
  if(!dialog.open)dialog.showModal();
  dialog.scrollTop=0;
}
function lines(texts){
  return texts.filter(Boolean).map(t=>'<p>'+escapeHTML(t)+'</p>').join('');
}
function details(i){
  const events=i.events.slice().sort((a,b)=>dateOf(b).localeCompare(dateOf(a))||b.report-a.report);
  const list=events.map(e=>{
    const r=reports[e.report];
    return '<li>'+fmt(r.date)+' · '+roles[e.role]+' · '+link(r.url,r.title)+(e.note?lines([e.note]):'')+'</li>';
  }).join('');
  const label=i.url?.includes('youtube.com/watch')?'Watch on YouTube':'Open source';
  pop(meta(i)+'<h2 id="dialog-title">'+escapeHTML(i.title)+'</h2>'+
    lines([i.creator,i.published?(i.dateLabel||'Source date')+' · '+fmt(i.published):'Publication date unconfirmed'])+
    '<div class="actions">'+link(i.url||reports[events[0].report].url,i.url?label:'Read checkpoint','primary')+(i.essay?link(i.essay,'Read the essay'):'')+(i.id==='eim-sonnet'?link(i.related[0],'Try the Daughter sampler'):'')+(i.id==='yong-histories'?link('sampling/index.html','Try sampling'):'')+(['tensor-checks','arithmetic-tensor-curve','gln-bridges'].includes(i.id)?link('checks/index.html'+(i.id==='gln-bridges'?'#BridgesPCurvature':''),'Inspect the checks'):'')+(['schur-growth','schur-order','ramsey-59'].includes(i.id)?link('schur/index.html','Try coloring 14'):'')+(i.id==='ramsey-draw'?link('book/index.html','Try the fourth triangle'):'')+(i.id==='ramsey-59'?link('ramsey/index.html','Try point 51'):'')+(['ma-spectrum','eto-curve','hodge-standard'].includes(i.id)?link('tensor-curve/index.html#january','Try the eigenvalues'):'')+(['arithmetic-tensor-curve','WnDyNPVCa5Y','euler-gamma','HcVmpxyLFwY'].includes(i.id)?link('tensor-curve/index.html','Explore the 39 papers'):'')+(i.id==='flt-speedrun'?link('fermat/index.html','Compare 101 proofs'):'')
    +(['zeta-waves','BvCTX8GfvL0','arithmetic-tensor-curve','gln-checks'].includes(i.id)?link('waves/index.html','Add the waves'):'')
    +(['five-gaussians','multiply-modes','modes-prefix'].includes(i.id)?link('modes/index.html','Find twenty peaks'):'')
    +(i.id==='tables-781'?link('seven/index.html','Choose two guests'):'')
    +(i.id==='g2-transfer'?link('eight/index.html','Try the eighth sign')+link(i.related[0],'Read the comparison'):'')
    +(i.id==='prime-gap-pairs'?link('gaps/index.html','Explore the prime gaps'):'')
    +(i.id==='vu-uniform'?link(i.related[0],'Why one threshold works'):'')
    +(['flatten-two','flatten'].includes(i.id)?link('flatten/index.html?two','Play two heights'):'')
    +(i.id==='leak-two'?link('leak/index.html','Move the leak'):'')
    +(['a9q-0ERA-_I','vacuum-collapse'].includes(i.id)?link('digit/index.html','Rescue a digit'):'')
    +(i.id==='kiss-841'?link(i.related[0],'See the closest pair'):'')
    +(i.id==='paw-four'?link(i.related[0],'Count all 840 winners'):'')
    +(i.id==='flatten'?link('flatten/index.html','Play Flatten'):'')+(i.id==='cluster-13'?link('cluster/index.html','Turn thirteen atoms'):'')+(i.id==='cerium-magnets'?link('magnets/index.html','Choose a magnet'):'')+(i.id==='earth-moon'?link('earth-moon/index.html','Colour the two maps'):'')+(i.id==='three-handles'?link('genus/index.html','Compare the surfaces'):'')+(i.id==='cylinder-50'?link('wake/index.html','Explore the wake'):'')+(i.id==='pinwheel-34'?link('pinwheel/index.html','Cover 34 shifts'):'')+(i.id==='cube-47'?link('cubes/index.html','Cut through a cube'):'')+(i.id==='llrxFyNHKkw'?link('curve/index.html','Count both ways'):'')+(i.id==='packing-11'?link('packing/index.html','Pack squares'):'')+(i.id==='triangle-17'?link('triangles/index.html','Pick nine points'):'')+(i.id==='stable-nine'?link('matching/index.html','Try a swap'):'')+(i.id==='ias-division'?link('division/index.html','Try dividing'):'')+(i.id==='degree-game'?link('friends/index.html','Ask about a pair'):'')+(i.id==='round-tables'?link('tables/index.html','Find a table'):'')+(i.id==='cube-walk'?link('cube-walk/index.html','Try four switches'):'')+(i.id==='tromino-check'?link('tromino/index.html','Try the corner puzzle'):'')+(i.id==='cycle-formula'?link('cycles/index.html','Turn the triangle'):'')+(i.id==='erdos-1045'?link('six/index.html','Try six points'):'')+(i.id==='guard25'?link('beeps/index.html','Step through the beeps'):'')+(i.id==='bsd-full'?link('bsd/index.html','Try the two pairs'):'')+(i.id==='paired-votes'?link('districts/index.html','Try all 35 maps'):'')+(['horton-63','heptagon-60'].includes(i.id)?link('empty/index.html','Count the polygons'):'')+(i.id==='drum-ranks'?link('drums/index.html','Compare 40 patterns'):'')+(i.id==='hanoi-counts'?link('hanoi/index.html','Explore four pegs'):'')+(i.id==='sardines'?link('sardines/index.html','Play with the ring'):'')+(i.id==='daughter-counts'?link(i.related[0],'Try the sampler'):'')+(i.id==='hear-surface'?link('hear/index.html','Listen to two surfaces'):'')+(i.id==='ant-18'?link('ant/index.html','Try the two ants'):'')+(i.id==='worm-direct'?link('worm/index.html#flip','Try the mirror test'):'')+(i.id==='moser-nine'?link('worm/index.html','Try fitting a worm'):'')+(i.id==='three-row-pawns'?link('pawns/index.html','Play Three rows'):'')+saveControl(i)+'</div>'+
    (i.warning?'<p class="warning">'+escapeHTML(i.warning)+'</p>':'')+
    lines([i.summary,...(i.notes||[])])+
    (i.tags?.includes('Researcher evaluations')?'<p><a href="#search=Researcher+evaluations">Researcher evaluations across subjects</a></p>':'')+
    (i.moments?.length?'<h3>Jump to a moment</h3><ul>'+i.moments.map(m=>
      '<li>'+link(i.url+'&t='+m.seconds+'s',runtime(m.seconds)+' · '+m.label)+'</li>').join('')+'</ul>':'')+
    (i.ai?'<h3>AI contribution</h3>'+lines([i.ai]):'')+
    (i.evidence?'<h3>Evidence</h3>'+lines(i.evidence):'<h3>Evidence</h3><p>From the linked research checkpoint. No new verification during indexing.</p>')+
    '<h3>In the digest</h3><ul>'+list+'</ul>'+
    (i.related?.length?'<h3>Further sources</h3><ul>'+i.related.map(u=>'<li>'+link(u,new URL(u).hostname+new URL(u).pathname.slice(0,58))+'</li>').join('')+'</ul>':'')+
    '<div class="actions"><button id="copyLink">Copy entry link</button></div>');
  $('copyLink').onclick=()=>copyText(location.href,$('copyLink'));
}
async function copyText(value,b){
  try{await navigator.clipboard.writeText(value);b.textContent='Copied'}
  catch{
    let el=$('prompt');
    if(!el){el=document.createElement('textarea');el.value=value;b.after(el)}
    el.select();b.textContent='Selected · copy manually';
  }
}
function resume(){
  const prompt='Continue my on-demand digest from the latest main branch of https://github.com/rharriszzz/ai-works. Read HANDOFF.md, OBJECTIVES.md, PROGRESS.md and the most recent dated checkpoint, including corrections. Use reports/history/README.md and data/digest.json for what was already covered and check the linked reports. Include mathematics, science, physics, condensed matter, electronics, semiconductor R&D with emphasis beyond silicon, AI research and releases, creative works about AI, AI and society, and AI for music. Check the source guide in reports/sources-2026-12-28.md. Distinguish available products, limited samples, prototypes and research. Look for expert evaluations of AI tools across fields, especially first-hand tests that show methods, errors and practical limits. Look for firsthand accounts of how AI changes work, education and research. Tell me the strongest changes since the last report, using New York dates and original sources. Distinguish earlier finds, announcements, new checks and corrections. Never infer that I watched or liked a recommendation.';
  pop('<h2 id="dialog-title">Resume in ChatGPT</h2><p>Paste this into a new conversation with access to GitHub. The repository holds the latest research.</p><textarea id="prompt" aria-label="Continuity prompt" readonly>'+escapeHTML(prompt)+'</textarea><div class="actions"><button class="primary" id="copyPrompt">Copy prompt</button>'+link('https://chatgpt.com/','Open ChatGPT')+'</div>'+link(repo+'HANDOFF.md','Read the current handoff'));
  $('copyPrompt').onclick=()=>copyText(prompt,$('copyPrompt'));
}
function reportList(){
  let html='<h2 id="dialog-title">Research reports</h2><p>Choose a collection or read its full notes on GitHub.</p>'+
    link(repo+'OBJECTIVES.md','Combined goals')+' · '+link(repo+'PROGRESS.md','Progress')+' · '+link(repo+'HANDOFF.md','Handoff');
  html+=' · '+link(repo+'reports/history/README.md','History and gaps')+'<div class="actions">'+
    calendarMonths.map(m=>'<button data-month="'+m+'">'+monthLabel(m)+'</button>').join('')+'</div>';
  for(const u of archive.undated)html+='<p>'+link(u.url,u.title)+' · '+escapeHTML(u.summary)+'</p>';
  reports.map((r,i)=>({...r,i})).reverse().sort((a,b)=>b.date.localeCompare(a.date)||Number(!!b.route)-Number(!!a.route)).forEach(r=>{
    html+='<h3>'+escapeHTML(r.title)+'</h3>'+fmt(r.date)+' · '+link(r.url,'Read report')+'<div class="actions"><button class="primary" data-report="'+r.i+'">Browse entries</button>'+
      (r.route?'<button data-report="'+r.i+'" data-route="1">'+routeLabel(r)+'</button>':'')+'</div>';
  });
  pop(html);
}
function showReport(index,route,clearHash=true){
  if(dialog.open)dialog.close();
  reset(clearHash);state.report=index;state.route=route;
  state.month=reports[index].date.slice(0,7);render();
  $('results').scrollIntoView({block:'start'});
}
function hash(){
  const params=new URLSearchParams(location.hash.slice(1));
  const id=params.get('entry');
  // A report filename stays stable when an older date is added to the archive.
  const route=params.get('route');
  if(route){
    const index=reports.findIndex(r=>r.route&&r.url.endsWith('/reports/'+route+'.md'));
    if(index>=0){showReport(index,true,false);return}
  }
  const search=params.get('search');
  if(search){
    if(dialog.open)dialog.close();
    reset(false);$('query').value=search;render();return;
  }
  const subject=params.get('subject');
  if(subject&&Object.hasOwn(subjects,subject)){
    if(dialog.open)dialog.close();
    reset(false);state.subject=subject;
    if(isHardware()){
      const stage=params.get('stage');
      if(Object.hasOwn(stageLabels,stage))$('stage').value=stage;
      $('beyond').checked=params.get('beyond')==='1';
    }
    render();return;
  }
  // Keep links shared before the two calendars were combined.
  const month=params.get('month')||params.get('recorded')||params.get('published');
  if(month&&/^\d{4}-(0[1-9]|1[0-2])$/.test(month)&&month>=archive.start.slice(0,7)&&month<=latest.slice(0,7)){
    if(dialog.open)dialog.close();
    reset(false);setMonth(month);return;
  }
  if(byId.has(id))details(byId.get(id));
  else if(dialog.open)dialog.close();
}
window.addEventListener('hashchange',hash);
dialog.addEventListener('close',()=>{
  if(location.hash.startsWith('#entry='))history.replaceState(null,'',location.href.split('#')[0]);
});
dialog.onclick=e=>{if(e.target===dialog)dialog.close()};
$('close').onclick=()=>dialog.close();
$('resume').onclick=resume;
$('sources').onclick=reportList;
$('toggleDates').onclick=()=>{
  const b=$('toggleDates');
  b.setAttribute('aria-expanded',b.getAttribute('aria-expanded')!=='true');
};
function setMonth(month){
  state.month=month;
  $('thismonth').click();
}
$('month').onchange=e=>setMonth(e.target.value);
$('prev').onclick=()=>setMonth(plusMonth(state.month,-1));
$('next').onclick=()=>setMonth(plusMonth(state.month,1));
$('entire').onclick=()=>{state.day='';$('start').value=archive.start;$('end').value=latest;render()};
$('thismonth').onclick=()=>{
  state.day='';
  const [min,max]=[archive.start,latest];
  $('start').value=[min,state.month+'-01'].sort()[1];
  $('end').value=[max,lastOf(state.month)].sort()[0];
  render();
};
for(const f of ['start','end'])$(f).onchange=()=>{
  const [min,max]=[archive.start,latest];
  const d=$(f).value;
  if(!d||d<min||d>max)$(f).value=f==='start'?min:max;
  if($('start').value>$('end').value)$(f==='start'?'end':'start').value=$(f).value;
  state.day='';state.month=$(f).value.slice(0,7);render();
};
$('reset').onclick=reset;
$('query').oninput=()=>{
  if(location.hash.startsWith('#search='))history.replaceState(null,'',location.href.split('#')[0]);
  render();
};
$('format').onchange=render;
$('stage').onchange=$('beyond').onchange=()=>{
  history.replaceState(null,'','#subject='+state.subject+($('stage').value?'&stage='+$('stage').value:'')+($('beyond').checked?'&beyond=1':''));
  render();
};
$('kind').onchange=render;
$('saved').onclick=()=>{state.saved=!state.saved;render()};
document.addEventListener('keydown',e=>{
  if(e.key==='/'&&!dialog.open&&!['INPUT','SELECT','TEXTAREA'].includes(document.activeElement.tagName)){
    e.preventDefault();$('query').focus();
  }
});
document.addEventListener('click',e=>{
  const b=e.target.closest('button');
  if(!b)return;
  const d=b.dataset;
  if(d.month){
    dialog.close();reset();setMonth(d.month);
  }else if(d.day){
    if(state.day===d.day){state.day='';}
    else{
      state.day=d.day;
      if(d.day<$('start').value||d.day>$('end').value){
        $('start').value=archive.start;$('end').value=latest;
      }
    }
    render();
    $('days').querySelector('[data-day="'+d.day+'"]')?.focus({preventScroll:true});
  }else if('subject' in d){
    if(location.hash.startsWith('#subject='))history.replaceState(null,'',location.href.split('#')[0]);
    state.subject=d.subject===state.subject?'':d.subject;
    if(!isHardware()){$('stage').value='';$('beyond').checked=false}
    render();
    $('subjects').querySelector('[data-subject="'+d.subject+'"]').focus({preventScroll:true});
  }else if('report' in d){
    showReport(Number(d.report),!!d.route);
  }else if(d.id){
    location.hash='entry='+encodeURIComponent(d.id);
  }else if(d.save){
    if(bookmarks.has(d.save))bookmarks.delete(d.save);else bookmarks.add(d.save);
    try{localStorage.setItem(savedKey,JSON.stringify([...bookmarks]))}catch{persistent=false}
    render();
    if(dialog.open)details(byId.get(d.save));
    const scope=dialog.open?dialog:$('stream');
    [...scope.querySelectorAll('[data-save]')].find(s=>s.dataset.save===d.save)?.focus({preventScroll:true});
  }else if(b.id==='emptyReset')reset();
});
reset(false);hash();
