import './style.css';
import type {World} from './types';
import {updateMap} from './map-panel';
import {updateMonitor} from './monitor';
import {selectEvents,startEvents} from './event-feed';
import {choices} from './details';
const selector=document.querySelector<HTMLSelectElement>('#world')!;
const facts=document.querySelector<HTMLElement>('#facts')!;
let worlds:World[]=[],pending=false;
function display(force=false){
 const w=worlds.find(w=>w.world_uuid===selector.value);
 for(const id of ['#panels','#map'])document.querySelector<HTMLElement>(id)!.hidden=!w;
 if(!w){facts.textContent='尚無可選世界';selectEvents('');return;}
 facts.textContent=`World ${w.world_uuid}\nEpisode ${w.episode_id} · tick ${w.tick} · ${w.connected?'已連接':'連線中斷'}\n角色 ${w.actors.length}`;
 document.querySelector('#snapshot')!.textContent=JSON.stringify(w,null,2);
 updateMonitor(w);selectEvents(w.world_uuid);
 void updateMap(w,force);
}
async function refresh(force=false){
 if(pending)return;pending=true;
 const status=document.querySelector<HTMLElement>('#connection')!;
 try {
  const r=await fetch('/api/worlds');if(!r.ok)throw Error(String(r.status));
  worlds=(await r.json()).worlds;
  choices(selector,worlds.map(w=>[w.world_uuid,w.world_uuid]));
  status.textContent=`HTTPS 已連接 · ${worlds.length} 個登記世界`;status.className='';
  display(force);
 }catch(error){status.textContent=`查詢失敗：${error}`;status.className='error';}
 finally{pending=false;}
}
selector.onchange=()=>display(true);document.querySelector('#refresh')!.addEventListener('click',()=>void refresh(true));
let timer:ReturnType<typeof setTimeout>|undefined;
startEvents(()=>{
 if(!timer)timer=setTimeout(()=>{timer=undefined;void refresh();},250);
},replacement=>{worlds=replacement;choices(selector,worlds.map(w=>[w.world_uuid,w.world_uuid]));display(true);});
window.addEventListener('world-refresh',()=>void refresh(true));
setInterval(()=>void refresh(),2000);
void refresh(true);
