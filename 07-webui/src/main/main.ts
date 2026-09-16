import './style.css';
import { draw } from './map';
export interface Actor {actor_uuid:string;species:string;position:number[];life_state:string;}
export interface World {world_uuid:string;incarnation:number;episode_id:string;tick:number;ready:boolean;connected:boolean;actors:Actor[];visited_cells:number[][];coverage:Record<string,string>;}
const selector=document.querySelector<HTMLSelectElement>('#world')!;
const facts=document.querySelector<HTMLElement>('#facts')!;
let worlds:World[]=[];
function display(){
 const w=worlds.find(w=>w.world_uuid===selector.value);if(!w)return;
 facts.textContent=`World ${w.world_uuid}\nEpisode ${w.episode_id} · tick ${w.tick} · ${w.connected?'已連接':'連線中斷'}\n角色 ${w.actors.length}；區域完整資料與原生鏡頭仍待接入。`;
 document.querySelector('#snapshot')!.textContent=JSON.stringify(w,null,2);
 draw(document.querySelector<HTMLCanvasElement>('#map')!,w);
}
async function refresh(){
 const status=document.querySelector<HTMLElement>('#connection')!;
 try {
  const r=await fetch('/api/worlds');if(!r.ok)throw Error(String(r.status));
  worlds=(await r.json()).worlds;const selected=selector.value;
  selector.replaceChildren(...worlds.map(w=>new Option(w.world_uuid,w.world_uuid)));
  if(worlds.some(w=>w.world_uuid===selected))selector.value=selected;
  status.textContent=`HTTPS 已連接 · ${worlds.length} 個登記世界`;
  display();
 }catch(error){status.textContent=`查詢失敗：${error}`;status.className='error';}
}
selector.onchange=display;document.querySelector('#refresh')!.addEventListener('click',refresh);
const events=new EventSource('/api/events');
events.onmessage=event=>{
 const box=document.querySelector('#events')!;
 box.textContent=(event.data+'\n'+box.textContent).slice(0,12000);
 void refresh();
};
void refresh();
