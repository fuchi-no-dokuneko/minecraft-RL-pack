import type {World} from './types';
import {section,choices,facts,object} from './details';
import {call} from './api';
import {cameraForm,cameraArgs} from './camera-form';
section('camera-panel','原生UAT鏡頭',cameraForm);
const form=document.querySelector<HTMLFormElement>('#camera-settings')!;
const actor=document.querySelector<HTMLSelectElement>('#camera-actor')!;
const mode=document.querySelector<HTMLSelectElement>('#camera-mode')!;
const button=document.querySelector<HTMLButtonElement>('#apply-camera')!;
const status=document.querySelector('#camera-result')!;
let world:World,busy=false;
mode.onchange=()=>{actor.disabled=['fixed','free'].includes(mode.value);document.querySelector<HTMLElement>('#camera-position')!.hidden=!actor.disabled;};
export function updateCamera(w:World){
 if(world&&world.world_uuid!==w.world_uuid){status.textContent='';facts('#camera-values',{});}
 world=w;choices(actor,w.actors.map(a=>[a.actor_uuid,`${a.species} · ${a.actor_uuid.slice(0,8)}`]));
 button.disabled=busy||!w.ready||!w.connected||!w.actors.length||!Array.isArray(w.modules)||!w.modules.includes('camera');
}
form.onsubmit=async event=>{
 event.preventDefault();if(busy)return;busy=true;button.disabled=true;const selected={...world};
 try{
  const result=await call(selected,'SetCamera',cameraArgs(actor.value));
  if(world.world_uuid!==selected.world_uuid)return;
  const view=object(result.view),camera=object(view.camera);
  status.textContent=`已套用 · ${selected.world_uuid} · 回合 ${view.episode_id} · tick ${view.tick}`;
  status.setAttribute('data-request-id',result.request_id);status.setAttribute('data-tick',String(view.tick));
  facts('#camera-values',{'鏡頭':camera.camera_id,'模式':camera.mode,'角色':camera.actor_uuid,
   '資源包':camera.resource_pack_id,'位置與構圖':view.camera_pose,'回合':view.episode_id,'tick':view.tick});
 }catch(error){if(world.world_uuid===selected.world_uuid)status.textContent=`鏡頭未完成：${error}`;}
 finally{busy=false;updateCamera(world);}
};
