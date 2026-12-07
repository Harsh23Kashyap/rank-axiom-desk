'use strict';
const $=id=>document.getElementById(id);
let audit=null,rawHash=null,selected=0,lastWitness=null;
const source='https://maroo.cs.umass.edu/pub/web/getpdf.php?id=1541';
function showPanel(id,focus=false){
  document.querySelectorAll('[role=tabpanel]').forEach(p=>p.hidden=p.id!==id);
  document.querySelectorAll('[role=tab]').forEach(t=>{const yes=t.dataset.tab===id;t.setAttribute('aria-selected',yes);t.tabIndex=yes?0:-1;});
  if(focus)$('tab-'+id).focus();
}
document.querySelectorAll('[data-tab]').forEach(t=>{t.onclick=()=>showPanel(t.dataset.tab);t.onkeydown=e=>{const ids=['witness','census','argument'];let i=ids.indexOf(t.dataset.tab);if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();showPanel(ids[(i+(e.key==='ArrowRight'?1:2))%3],true);}if(e.key==='Home'||e.key==='End'){e.preventDefault();showPanel(e.key==='Home'?ids[0]:ids[2],true);}};});
document.querySelectorAll('[data-show]').forEach(b=>b.onclick=()=>{showPanel(b.dataset.show,true);if(b.getAttribute('href')==='#sources')setTimeout(()=>$('sources').scrollIntoView(),0);});
function fraction(n,d=4){const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);const g=gcd(n,d);return d/g===1?String(n/g):`${n/g}/${d/g}`;}
function calculate(){
  const a=Number($('a').value),b=Number($('b').value),squared=$('metric').value==='squared';
  const valid=[$('a'),$('b')].every(e=>e.value!==''&&e.validity.valid)&&[a,b].every(n=>Number.isInteger(n)&&n>=0&&n<=10);
  $('input-error').hidden=valid;[$('a'),$('b')].forEach(e=>e.setAttribute('aria-invalid',!valid));$('export-witness').disabled=!valid;
  if(!valid)return;
  const pairs=[[a,b],[a+1,b],[a,b+1],[a+1,b+1]];
  const numerators=pairs.map(([x,y])=>squared?(2*x+y)**2:2*(2*x+y));
  $('corners').replaceChildren(...pairs.map(([x,y],i)=>{const el=document.createElement('div');el.className='corner';const name=document.createElement('span');name.className='micro';name.textContent=`${squared?'Q':'D'}(${x}, ${y})`;const val=document.createElement('b');val.textContent=fraction(numerators[i]);el.append(name,val);return el;}));
  const delta=numerators[3]-numerators[1]-numerators[2]+numerators[0];
  $('delta').textContent=fraction(delta);
  $('calculation').textContent=`${fraction(numerators[3])} − ${fraction(numerators[1])} − ${fraction(numerators[2])} + ${fraction(numerators[0])}`;
  $('interpretation').textContent=delta?'Nonzero interaction: the squared metric preserves the two axioms but cannot be an additive sum of per-position gains.':'The additive control cancels exactly. This zero is expected for every rectangle of an additive function.';
  lastWitness={mode:'browser_calculation',domain:'nonnegative integer relevance',starting_labels:[a,b],metric:squared?'squared':'linear',discounts:['1','1/2'],corners:pairs.map((labels,i)=>({labels,value:fraction(numerators[i])})),mixed_difference:fraction(delta),paper:source};
  $('export-note').textContent='';
}
['a','b','metric'].forEach(id=>$(id).addEventListener('input',calculate));
$('reset').onclick=()=>{$('a').value=0;$('b').value=0;$('metric').value='squared';calculate();};
async function download(payload,name,status){
  try{const file={schema:'rank-axiom-case/v1',...payload,paper:source,...(rawHash?{saved_audit_file_sha256:rawHash}:{})};const blob=new Blob([JSON.stringify(file,null,2)+'\n'],{type:'application/json'});const url=URL.createObjectURL(blob);const link=document.createElement('a');link.href=url;link.download=name;document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);$(status).textContent='Case JSON prepared for download. The SHA-256 identifies the complete saved audit.json file, not this exported receipt.';}catch(e){$(status).textContent='Export failed. Try again or use the saved audit JSON link.';}
}
$('export-witness').onclick=()=>download(lastWitness,'rank-axiom-witness.json','export-note');
function rational(s){const p=s.split('/').map(Number);return p[0]/(p[1]||1);}
function drawCase(){
  selected=Number($('case').value);const c=audit.cases[selected];
  $('case-title').textContent=`Case ${String(selected+1).padStart(3,'0')} / ${c.kind==='relevance'?'Relevance increase':'Favorable position swap'}`;
  $('case-description').textContent=`Ordered relevance labels [${c.before.join(', ')}] → [${c.after.join(', ')}]. Both metrics are nondecreasing in this saved comparison.`;
  const container=$('case-values');container.replaceChildren();
  for(const [key,label] of [['linear','Additive control D'],['squared','Squared metric Q']]){
    const group=document.createElement('div');group.className='comparison';const h=document.createElement('h3');h.textContent=label;group.append(h);
    const max=Math.max(rational(c[key+'_before']),rational(c[key+'_after']),1);
    for(const side of ['before','after']){const row=document.createElement('div');row.className='bar-label';const v=c[key+'_'+side];row.textContent=`${side==='before'?'Before':'After'}: ${v}`;const track=document.createElement('div');track.className='track';const bar=document.createElement('div');bar.className='bar '+side;bar.style.width=`${100*rational(v)/max}%`;track.append(bar);group.append(row,track);}container.append(group);
  }$('case-status').textContent='';
}
function filter(){const k=$('kind').value,options=[];audit.cases.forEach((c,i)=>{if(k==='all'||c.kind===k){const o=document.createElement('option');o.value=i;o.textContent=`${String(i+1).padStart(3,'0')} · [${c.before.join(',')}] → [${c.after.join(',')}]`;options.push(o);}});$('case').replaceChildren(...options);$('case-count').textContent=`${options.length} saved comparisons in this view.`;drawCase();}
async function load(){
  $('loading').hidden=false;$('data-error').hidden=true;$('saved-ui').hidden=true;
  try{const response=await fetch('audit.json');if(!response.ok)throw Error('HTTP '+response.status);const text=await response.text();const data=JSON.parse(text);if(!Array.isArray(data.cases)||data.cases.length!==414||!data.cases.every(c=>Array.isArray(c.before)&&Array.isArray(c.after)&&['linear_before','linear_after','squared_before','squared_after'].every(k=>typeof c[k]==='string'&&/^\d+(\/\d+)?$/.test(c[k]))))throw Error('Invalid audit schema');audit=data;try{const bytes=new TextEncoder().encode(text);const digest=await crypto.subtle.digest('SHA-256',bytes);rawHash=Array.from(new Uint8Array(digest),b=>b.toString(16).padStart(2,'0')).join('');}catch{rawHash=null;}filter();$('saved-ui').hidden=false;}catch{$('data-error').hidden=false;}finally{$('loading').hidden=true;}
}
$('kind').onchange=filter;$('case').onchange=drawCase;$('retry').onclick=load;
$('export-case').onclick=()=>download({mode:'saved_result_replay',case_id:selected+1,case:audit.cases[selected]},`rank-axiom-case-${selected+1}.json`,'case-status');
function syncHash(){if(location.hash==='#sources')showPanel('argument');else if(location.hash==='')showPanel('witness');}
window.addEventListener('hashchange',syncHash);
syncHash();
calculate();load();
