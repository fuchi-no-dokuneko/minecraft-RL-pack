import type {World} from './types';
import {object,section} from './details';
import {call} from './api';
import {spawnFields,bindSpawn,updateSpawn,spawnPatch} from './spawn-settings';
section('settings-panel','運行設定',`<form id="settings"><label><input id="hunger" type="checkbox">飢餓系統</label>
<label><input id="storage-enabled" type="checkbox">共享儲物櫃</label>${spawnFields}<button id="apply-settings">套用設定</button></form><p id="settings-result"></p>`);
bindSpawn();
const form=document.querySelector<HTMLFormElement>('#settings')!,button=document.querySelector<HTMLButtonElement>('#apply-settings')!;
const hunger=document.querySelector<HTMLInputElement>('#hunger')!,storage=document.querySelector<HTMLInputElement>('#storage-enabled')!;
let world:World,busy=false;
export function updateSettings(w:World){
 if(world&&world.world_uuid!==w.world_uuid)document.querySelector('#settings-result')!.textContent='';
 world=w;if(busy)return;
 const refresh=form.dataset.world!==w.world_uuid||!form.contains(document.activeElement);
 updateSpawn(w,refresh);
 if(refresh){
  const config=object(w.effective_config);hunger.checked=config.hunger_enabled===true;storage.checked=config.shared_storage_enabled===true;
  form.dataset.world=w.world_uuid;
 }
 button.disabled=!w.ready||!w.connected;
}
form.onsubmit=async event=>{
 event.preventDefault();if(busy)return;busy=true;button.disabled=true;
 const status=document.querySelector('#settings-result')!,selected={...world};let env:string|undefined;
 const patch={hunger_enabled:hunger.checked,shared_storage_enabled:storage.checked,...spawnPatch(selected)};
 try{
  const acquired=await call(selected,'AcquireEnvironment',{job_id:'webui-settings',mode:'MANUAL'});env=acquired.env_session_id;
  Object.assign(selected,acquired.observation);
  const result=await call(selected,'SetConfig',patch,env);
  Object.assign(selected,result.observation);
  if(world.world_uuid!==selected.world_uuid)return;
  status.textContent=`已套用 · ${selected.world_uuid} · 回合 ${selected.episode_id} · tick ${result.applied_tick}`;
  status.setAttribute('data-request-id',result.request_id);status.setAttribute('data-tick',String(result.applied_tick));
 }catch(error){if(world.world_uuid===selected.world_uuid)status.textContent=`設定未完成：${error}`;}
 finally{
  if(env)try{await call(selected,'ReleaseEnvironment',{mode:selected.mode==='PLAY'?'PLAY':'FROZEN'},env);}catch(error){if(world.world_uuid===selected.world_uuid)status.textContent+=` · 釋放失敗：${error}`;}
  busy=false;updateSettings(world);window.dispatchEvent(new Event('world-refresh'));
 }
};
