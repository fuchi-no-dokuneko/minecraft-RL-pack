import type {World} from './types';
import {facts,section,choices,object} from './details';
import {PagedQuery} from './paged-query';
section('actor-panel','角色與查詢',`<label>角色 <select id="actor"></select></label><dl id="actor-values"></dl>
<button id="advancements">查詢成就</button><button id="storage-query">查詢儲物櫃</button>
<button id="camera-query">查詢鏡頭</button><button id="damage-query">傷害帳本</button><button id="next-query" disabled>下一頁</button>
<label>距離目標 <select id="distance-target"></select></label><button id="distance-query">量度距離</button>
<div id="damage-view" hidden></div><pre id="query-result">選擇角色後查詢</pre>`);
const actors=document.querySelector<HTMLSelectElement>('#actor')!,target=document.querySelector<HTMLSelectElement>('#distance-target')!;
let world:World,lastKey='';
const queries=new PagedQuery(()=>world);
function render(){
 const actor=world.actors.find(a=>a.actor_uuid===actors.value);if(!actor)return;
 facts('#actor-values',{'角色身份':actor.actor_uuid,'物種':actor.species,'生命':actor.health,'生命上限':actor.max_health,
 '生命狀態':actor.life_state,'控制來源':actor.controller,
 '控制者':object(world.actor_controllers)[actor.actor_uuid]??(world.actor_controllers===undefined?'未提供':actor.controller==='BUILTIN'?'內建規則':'無有效外部會話'),
 '位置':actor.position,'生命次數':actor.life_index,
 '能力與資源':actor.skills,'屬性分項':actor.attributes,'巡邏':actor.patrol,'食物':actor.food,'疲勞':actor.exhaustion,'背包':actor.inventory});
 document.querySelector<HTMLButtonElement>('#advancements')!.disabled=!actor.species.startsWith('human_');
}
export function updateActor(w:World){
 world=w;const key=w.world_uuid+w.episode_id;if(key!==lastKey){queries.clear();lastKey=key;}
 for(const select of [actors,target])choices(select,w.actors.map(a=>[a.actor_uuid,`${a.species} · ${a.actor_uuid.slice(0,8)}`]));
 render();
}
actors.onchange=()=>{queries.clear();render();};
document.querySelector('#advancements')!.addEventListener('click',()=>void queries.run('GetAdvancements',{actor_uuid:actors.value,page_size:16}));
document.querySelector('#storage-query')!.addEventListener('click',()=>void queries.run('GetStorage',{page_size:16}));
document.querySelector('#camera-query')!.addEventListener('click',()=>void queries.run('GetCameras'));
document.querySelector('#damage-query')!.addEventListener('click',()=>void queries.run('GetDamageLedger',{region_id:'score',page_size:16}));
document.querySelector('#distance-query')!.addEventListener('click',()=>void queries.run('DistanceBetween',{actor_a_uuid:actors.value,actor_b_uuid:target.value}));
