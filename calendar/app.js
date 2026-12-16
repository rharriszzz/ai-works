'use strict';
const $ = id => document.getElementById(id);
const archive = JSON.parse($('data').textContent);
const {reports, items} = archive;
const subjects = {
  mathematics: ['Mathematics','#265db4','#e8effd'],
  science: ['Science','#007462','#def3ee'],
  'ai-research': ['AI research','#7244a6','#f1eafb'],
  arts: ['Creative works','#ad482c','#fcebe3']
};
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
const pubDates = items.map(i=>i.published).filter(Boolean).sort();
const bounds = () => recorded() ? [archive.start,latest] : [[archive.start,pubDates[0]].sort()[0], maxDate([latest,pubDates.at(-1)])];
const savedKey = 'research-calendar.saved.v1';
let bookmarks;
try{bookmarks=new Set(JSON.parse(localStorage.getItem(savedKey)||'[]'))}catch{bookmarks=new Set()}
let persistent=true;
const state={mode:'recorded',month:latest.slice(0,7),subject:'',saved:false,day:'',report:null,route:false};
const recorded = () => state.mode==='recorded';
const names = k=>subjects[k][0];
const countText = n=>n+' '+(n===1?'entry':'entries');
const byId = new Map(items.map(item=>[item.id,item]));
const recordedCount=items.filter(i=>i.events.some(e=>e.role!=='retrospective')).length;
const recordsOn = [...new Set(reports.map(r=>r.date))].sort();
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
  if(k==='mathematics')shape=symbols(15,i=>'<rect x="16" y="16" width="36" height="36" transform="rotate('+i*6+' 34 34) scale('+(1-i*.044)+') translate('+(34/(1-i*.044)-34)+' '+(34/(1-i*.044)-34)+')"/>');
  if(k==='arts')shape=symbols(14,i=>'<path d="M'+(9+3.7*i)+' 34 v-'+(3+17*Math.sin(i/2)**2)+' v'+(6+34*Math.sin(i/2)**2)+'"/>');
  if(k==='ai-research')shape=symbols(8,i=>ellipse(34+10*Math.cos(i*Math.PI/4),34+10*Math.sin(i*Math.PI/4),13,9,45*i));
  return '<svg class="art" viewBox="0 0 68 68" aria-hidden="true" style="background:'+subjects[k][2]+';color:'+subjects[k][1]+'" fill="none" stroke="currentColor" stroke-width="'+(k==='arts'?2.5:1.25)+'" stroke-linecap="round">'+shape+'</svg>';
}
const tiles = Object.fromEntries(Object.keys(subjects).map(k=>[k,tile(k)]));
for(const i of items){
  i.search=norm([i.id,i.original,i.title,i.creator,i.format,i.medium,i.summary,i.ai,...i.categories.map(names),...(i.tags||[]),...(i.notes||[]),...(i.evidence||[]),i.url,...(i.related||[]),...i.events.flatMap(e=>[reports[e.report].title,e.note])].join(' '));
}
$('sub').textContent='Four subjects  ·  '+countText(items.length)+'  ·  Since '+fmt(archive.start);
for(const f of [...new Set(items.map(i=>i.format))].sort())$('format').add(new Option(f,f));
function resetDates(){
  const [min,max]=bounds();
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
  if(clearHash&&/^#(published|recorded)=/.test(location.hash))history.replaceState(null,'',location.href.split('#')[0]);
  Object.assign(state,{mode:'recorded',saved:false,subject:'',report:null,route:false});
  $('kind').value=$('format').value=$('query').value='';
  resetDates();render();
}
function dateOf(e){return reports[e.report].date}
function matching(){
  const terms=norm($('query').value).split(/\s+/);
  const from=$('start').value, to=$('end').value;
  const kind=$('kind').value, format=$('format').value;
  const days=new Map(),matches=[],counts={'':0};
  let unknown=0, extra=0;
  for(const item of items){
    if((state.saved&&!bookmarks.has(item.id))||(format&&item.format!==format)||!terms.every(t=>item.search.includes(t)))continue;
    if(recorded()&&!state.saved&&state.report==null&&!kind&&item.events.every(e=>e.role==='retrospective')){
      if(!state.subject||item.categories.includes(state.subject))extra++;
      continue;
    }
    const valid=item.events.filter(e=>(!kind||kind===e.role)&&(state.report==null||state.report===e.report)&&
      (!state.route||reports[e.report].route?.includes(item.id)));
    if(!valid.length)continue;
    const subjectMatch=!state.subject||item.categories.includes(state.subject);
    if(!recorded()&&!item.published){if(subjectMatch)unknown++;continue}
    const dates=new Set(recorded()?valid.map(dateOf):[item.published]);
    if(subjectMatch)for(const d of dates){
      if(!days.has(d))days.set(d,[]);
      days.get(d).push(item);
    }
    const date=maxDate([...dates].filter(d=>d>=from&&d<=to&&(!state.day||state.day===d)));
    if(!date)continue;
    counts['']++;
    for(const k of item.categories)counts[k]=(counts[k]||0)+1;
    if(!subjectMatch)continue;
    const events=valid.filter(e=>!recorded()||dateOf(e)===date);
    const role=Object.keys(roles).find(r=>events.some(e=>e.role===r));
    const note=recorded()&&events.find(e=>e.note)?.note;
    matches.push({item,date,role,note});
  }
  const priority=['beal','gas','decision','gwV6j6MjZtY','5470AZ49V-Y','twEZnlF8jdY','Qltb4iDnizw','AzjjTxkaspg','paths','tilings'];
  function order({item,role}){
    const route=state.report!=null && reports[state.report].route;
    if(state.route&&route)return route.indexOf(item.id);
    const position=priority.indexOf(item.id);
    return position<0?100+Object.keys(roles).indexOf(role):position;
  }
  matches.sort((a,b)=>b.date.localeCompare(a.date)||order(a)-order(b)||a.item.title.localeCompare(b.item.title));
  return {days,matches,counts,unknown,extra};
}
function renderDates(days,unknown){
  const m=state.month,[min,max]=bounds();
  $('month').value=m;
  $('prev').disabled=m<=min.slice(0,7);
  $('next').disabled=m>=max.slice(0,7);
  $('mode').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.mode===state.mode));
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
  $('coverage').textContent=recorded()?'New York dates · '+recordsOn.length+' days recovered. Gaps remain. Published includes '+(items.length-recordedCount)+' retrospective selections.':'Source dates, including UTC uploads and retrospective selections. '+unknown+' matching entries lack a source date.';
}
function meta(i,role){
  const tags=i.categories.map(k=>'<strong style="--color:'+subjects[k][1]+'">'+names(k)+'</strong>').join(' ');
  const duration=i.duration?Math.floor(i.duration/60)+':'+String(i.duration%60).padStart(2,'0'):'';
  return '<div class="meta">'+tags+[i.format,duration,roles[role]].filter(Boolean).map(s=>'<span>'+escapeHTML(s)+'</span>').join('')+'</div>';
}
function saveControl(i){
  const marked=bookmarks.has(i.id);
  const label=(marked?'Remove bookmark for ':'Save ')+i.title;
  return '<button class="save" aria-label="'+escapeHTML(label)+'" title="'+escapeHTML(label)+'" data-save="'+escapeHTML(i.id)+'" aria-pressed="'+marked+'">'+icon('mark')+'</button>';
}
function routeLabel(report){
  const seconds=report.route.reduce((s,id)=>s+(byId.get(id).duration||0),0);
  return report.route.length+' picks · '+Math.floor(seconds/60)+':'+String(seconds%60).padStart(2,'0');
}
function render(){
  const {days,matches,counts,unknown,extra}=matching();
  renderDates(days,unknown);
  $('subjects').innerHTML=['',...Object.keys(subjects)].map(k=>'<button class="subject" data-subject="'+k+'" aria-pressed="'+(state.subject===k)+'"><i class="dot" style="--color:'+(k?subjects[k][1]:'#678582')+'"></i>'+(k?names(k):'All subjects')+'<span>'+(counts[k]||0)+'</span></button>').join('');
  $('count').textContent=bookmarks.size||'';
  $('saved').setAttribute('aria-pressed',state.saved);
  const current=state.report==null?'':reports[state.report].title+(state.route?' · '+routeLabel(reports[state.report]):'');
  const limits=state.day?fmt(state.day):fmt($('start').value)+' – '+fmt($('end').value);
  $('dateText').textContent=(recorded()?'Recorded':'Published')+' · '+limits;
  $('summary').textContent=countText(matches.length)+' · '+limits+(current?' · '+current:'')+(persistent?'':' · Bookmarks are temporary in this browser.');
  const query=norm($('query').value);
  const unplaced=query&&!state.saved&&state.report===null&&(!state.subject||state.subject==='arts')&&
    !$('format').value&&['','leads'].includes($('kind').value) ?
      archive.undated.filter(u=>query.split(/\s+/).every(t=>norm(u.title+' '+u.summary).includes(t))):[];
  $('unplaced').innerHTML=unplaced.map(u=>'<p>'+link(u.url,u.title)+' · '+escapeHTML(u.summary)+'</p>').join('')+
    (extra&&query?'<button class="more" data-mode="published">Search by publication date · '+extra+' retrospective '+(extra===1?'match':'matches')+'</button>':'');
  let html='';
  for(const date of new Set(matches.map(m=>m.date))){
    const group=matches.filter(m=>m.date===date);
    html+='<div class="heading"><h2>'+fmt(date,{weekday:'long',day:'numeric',month:'long',year:'numeric'})+'</h2><span>'+countText(group.length)+'</span></div>';
    for(const {item:i,role,note} of group){
      const preview=note&&i.events.some(e=>dateOf(e)!==date)&&role!=='recommendations'?note:i.summary;
      html+='<article class="card">'+tiles[i.categories[0]]+'<div>'+meta(i,role)+
      '<h3><button data-id="'+escapeHTML(i.id)+'">'+escapeHTML(i.title)+'</button></h3>'+
      '<p>'+escapeHTML(preview)+'</p><div class="by">'+escapeHTML(i.creator)+(i.warning?' · Flashing imagery':'')+'</div></div>'+saveControl(i)+'</article>';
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
  const events=i.events.slice().sort((a,b)=>dateOf(b).localeCompare(dateOf(a)));
  const list=events.map(e=>{
    const r=reports[e.report];
    return '<li>'+fmt(r.date)+' · '+roles[e.role]+' · '+link(r.url,r.title)+(e.note?lines([e.note]):'')+'</li>';
  }).join('');
  const label=i.url?.includes('youtube.com/watch')?'Watch on YouTube':'Open source';
  pop(meta(i)+'<h2 id="dialog-title">'+escapeHTML(i.title)+'</h2>'+
    lines([i.creator,i.published?(i.dateLabel||'Source date')+' · '+fmt(i.published):'Publication date unconfirmed'])+
    '<div class="actions">'+link(i.url||reports[events[0].report].url,i.url?label:'Read checkpoint','primary')+saveControl(i)+'</div>'+
    (i.warning?'<p class="warning">'+escapeHTML(i.warning)+'</p>':'')+
    lines([i.summary,...(i.notes||[])])+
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
  const prompt='Continue my on-demand four-part digest from the latest main branch of https://github.com/rharriszzz/ai-works. Read HANDOFF.md, OBJECTIVES.md, PROGRESS.md and the most recent dated checkpoint, including corrections. Use reports/history/README.md and data/digest.json for what was already covered and check the linked reports. Include mathematics, science, AI research and releases, and creative works about AI. Tell me the strongest changes since the last report, using New York dates and original sources. Distinguish earlier finds, announcements, new checks and corrections. Never infer that I watched or liked a recommendation.';
  pop('<h2 id="dialog-title">Resume in ChatGPT</h2><p>Paste this into a new conversation with access to the private GitHub repository. The repository holds the latest research.</p><textarea id="prompt" aria-label="Continuity prompt" readonly>'+escapeHTML(prompt)+'</textarea><div class="actions"><button class="primary" id="copyPrompt">Copy prompt</button>'+link('https://chatgpt.com/','Open ChatGPT')+'</div>'+link(repo+'HANDOFF.md','Read the current handoff'));
  $('copyPrompt').onclick=()=>copyText(prompt,$('copyPrompt'));
}
function reportList(){
  let html='<h2 id="dialog-title">Research reports</h2><p>Choose a collection or read its full notes on GitHub.</p>'+
    link(repo+'OBJECTIVES.md','Combined goals')+' · '+link(repo+'PROGRESS.md','Progress')+' · '+link(repo+'HANDOFF.md','Handoff');
  html+=' · '+link(repo+'reports/history/README.md','History and gaps')+'<div class="actions">'+
    [...new Set(recordsOn.map(d=>d.slice(0,7)))].map(m=>'<button data-month="'+m+'">'+monthLabel(m)+'</button>').join('')+'</div>';
  for(const u of archive.undated)html+='<p>'+link(u.url,u.title)+' · '+escapeHTML(u.summary)+'</p>';
  reports.map((r,i)=>({...r,i})).reverse().sort((a,b)=>b.date.localeCompare(a.date)||Number(!!b.route)-Number(!!a.route)).forEach(r=>{
    html+='<h3>'+escapeHTML(r.title)+'</h3>'+fmt(r.date)+' · '+link(r.url,'Read report')+'<div class="actions"><button class="primary" data-report="'+r.i+'">Browse entries</button>'+
      (r.route?'<button data-report="'+r.i+'" data-route="1">'+routeLabel(r)+'</button>':'')+'</div>';
  });
  pop(html);
}
function hash(){
  const params=new URLSearchParams(location.hash.slice(1));
  const id=params.get('entry');
  for(const mode of ['recorded','published']){
    const month=params.get(mode);
    if(month&&/^\d{4}-(0[1-9]|1[0-2])$/.test(month)&&month>=archive.start.slice(0,7)&&month<=latest.slice(0,7)){
      if(dialog.open)dialog.close();
      reset(false);state.mode=mode;resetDates();setMonth(month);return;
    }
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
$('entire').onclick=()=>{state.day='';$('start').value=bounds()[0];$('end').value=bounds()[1];render()};
$('thismonth').onclick=()=>{
  state.day='';
  const [min,max]=bounds();
  $('start').value=[min,state.month+'-01'].sort()[1];
  $('end').value=[max,lastOf(state.month)].sort()[0];
  render();
};
for(const f of ['start','end'])$(f).onchange=()=>{
  const [min,max]=bounds();
  const d=$(f).value;
  if(!d||d<min||d>max)$(f).value=f==='start'?min:max;
  if($('start').value>$('end').value)$(f==='start'?'end':'start').value=$(f).value;
  state.day='';state.month=$(f).value.slice(0,7);render();
};
$('reset').onclick=reset;
$('query').oninput=render;
$('format').onchange=render;
$('kind').onchange=()=>{
  if($('kind').value==='retrospective'&&recorded()){state.mode='published';resetDates()}
  render();
};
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
  if(d.mode&&d.mode!==state.mode){
    const month=state.month;
    const wholeMonth=!state.day&&$('start').value===month+'-01'&&
      $('end').value===[bounds()[1],lastOf(month)].sort()[0];
    state.mode=d.mode;resetDates();
    if(wholeMonth&&month>=bounds()[0].slice(0,7)&&month<=bounds()[1].slice(0,7))setMonth(month);
    else render();
  }else if(d.month){
    dialog.close();reset();setMonth(d.month);
  }else if(d.day){
    if(state.day===d.day){state.day='';}
    else{
      state.day=d.day;
      if(d.day<$('start').value||d.day>$('end').value){
        $('start').value=bounds()[0];$('end').value=bounds()[1];
      }
    }
    render();
    $('days').querySelector('[data-day="'+d.day+'"]')?.focus({preventScroll:true});
  }else if('subject' in d){
    state.subject=d.subject===state.subject?'':d.subject;render();
    $('subjects').querySelector('[data-subject="'+d.subject+'"]').focus({preventScroll:true});
  }else if('report' in d){
    dialog.close();reset();state.report=Number(d.report);state.route=!!d.route;
    if(items.some(i=>i.events.some(e=>e.report===state.report&&e.role==='retrospective'))){
      state.mode='published';resetDates();
    }
    state.month=reports[state.report].date.slice(0,7);render();
    $('results').scrollIntoView({block:'start'});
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
reset();hash();
