import './style.css';
import type {World} from './types';
import {updateMap} from './map-panel';
const selector=document.querySelector<HTMLSelectElement>('#world')!;
const facts=document.querySelector<HTMLElement>('#facts')!;
let worlds:World[]=[],pending=false;
function display(force=false){
 const w=worlds.find(w=>w.world_uuid===selector.value);if(!w)return;
 facts.textContent=`World ${w.world_uuid}\nEpisode ${w.episode_id} · tick ${w.tick} · ${w.connected?'已連接':'連線中斷'}\n角色 ${w.actors.length}`;
 document.querySelector('#snapshot')!.textContent=JSON.stringify(w,null,2);
 void updateMap(w,force);
}
async function refresh(force=false){
 if(pending)return;pending=true;
 const status=document.querySelector<HTMLElement>('#connection')!;
 try {
  const r=await fetch('/api/worlds');if(!r.ok)throw Error(String(r.status));
  worlds=(await r.json()).worlds;const selected=selector.value;
  selector.replaceChildren(...worlds.map(w=>new Option(w.world_uuid,w.world_uuid)));
  if(worlds.some(w=>w.world_uuid===selected))selector.value=selected;
  status.textContent=`HTTPS 已連接 · ${worlds.length} 個登記世界`;
  display(force);
 }catch(error){status.textContent=`查詢失敗：${error}`;status.className='error';}
 finally{pending=false;}
}
selector.onchange=()=>display(true);document.querySelector('#refresh')!.addEventListener('click',()=>void refresh(true));
const events=new EventSource('/api/events');let timer:ReturnType<typeof setTimeout>|undefined;
events.onmessage=event=>{
 const box=document.querySelector('#events')!;
 box.textContent=(event.data+'\n'+box.textContent).slice(0,12000);
 if(!timer)timer=setTimeout(()=>{timer=undefined;void refresh();},250);
};
void refresh(true);
