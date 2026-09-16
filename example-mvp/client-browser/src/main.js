import {el,rpc,state,action} from './api.js';
import {draw} from './render.js';
import {install,update} from './controls.js';
async function refresh(){
 try{
  const r=await rpc('Observe');state.snapshot={...r.data,tick:r.tick};
  el('connection').textContent='● FABRIC CONNECTED';el('notice').hidden=true;
  el('tick').textContent='TICK '+r.tick;el('episode').textContent=r.data.episode_id;
  el('mode').textContent=r.data.mode;el('actors').textContent=r.data.actors?.length||0;
  el('controller').textContent=r.data.actors?.find(a=>a.actor_id===el('actor').value)?.controller||'—';
  const selected=el('actor').value;el('actor').replaceChildren();
  for(const a of r.data.actors||[]){const o=new Option(a.actor_id,a.actor_id);el('actor').add(o);}
  if([...el('actor').options].some(o=>o.value===selected))el('actor').value=selected;
  update();
  const region=await rpc('GetRegionSnapshot',{expected_tick:r.tick,data:{min:[-8,-61,-8],max:[23,-54,23],page:0,page_size:8192}});
  const s={...r.data,blocks:region.data.blocks};draw(s);el('blocks').textContent=s.blocks?.length||0;
 }catch(e){el('connection').textContent=e.message;el('notice').hidden=false;el('notice').textContent=e.message;}
}
function bind(id,fn){el(id).onclick=async()=>{try{await fn();await refresh();}catch(e){el('result').textContent=e.message;}};}
bind('initialize',()=>rpc('InitScenario',{data:{seed:712367}}));
bind('freeze',()=>rpc('SetMode',{data:{mode:'FROZEN'}}));
bind('play',()=>rpc('SetMode',{data:{mode:'PLAY'}}));
for(const b of document.querySelectorAll('[data-step]'))b.onclick=async()=>{await rpc('Step',{ticks:+b.dataset.step,expected_tick:state.snapshot?.tick??-1});await refresh();};
bind('acquire',async()=>{const r=await rpc('AcquireControl',{actor_id:el('actor').value,controller:'HUMAN'});state.lease=r.data.lease;state.sequence=0;});
bind('release',()=>rpc('ReleaseControl',{actor_id:el('actor').value,data:{lease:state.lease}}));
el('viewport').onkeydown=async e=>{
 const k=e.key.toLowerCase(),d={w:[0,-1],s:[0,1],a:[-1,0],d:[1,0]};
 try{if(d[k])await action('move',{dx:d[k][0],dz:d[k][1]});
 else if(k===' ')await action('jump');else if(k==='k')await action('ability',{ability:'summon'});
 else if(k==='j')await action('attack',{target_id:state.snapshot.actors.find(a=>a.actor_id!==el('actor').value)?.actor_id||''});else return;
 e.preventDefault();await refresh();}catch(err){el('result').textContent=err.message;}
};
el('instance').onchange=()=>{state.lease='';state.sequence=0;refresh();};
el('actor').onchange=()=>{state.lease='';state.sequence=0;update();};
install(refresh);await refresh();
