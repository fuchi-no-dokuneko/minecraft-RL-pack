import type {World} from './types';
import {object} from './details';
import {regionFields,bindRegion,updateRegion,regionPatch} from './region-settings';
const kinds=['skeleton_r','zombie_r','witch_r','creeper_r'];
export const spawnFields=`<fieldset><legend>物種生成</legend>
<label>物種 <select id="spawn-species">${kinds.map(k=>`<option>${k}</option>`).join('')}</select></label>
<label><input id="species-enabled" type="checkbox">允許後續生成、召喚及復活</label>
<label>每區域嘗試／遊戲分鐘 <input id="spawn-rate" type="number" min="0" step="any" required></label>
<label>全世界存活上限 <input id="spawn-cap" type="number" min="0" step="1" required></label>${regionFields}</fieldset>`;
const input=(id:string)=>document.querySelector<HTMLInputElement>('#'+id)!;
const species=()=>document.querySelector<HTMLSelectElement>('#spawn-species')!;
let world:World;
function render(){
 const config=object(world.effective_config),kind=species().value;
 input('spawn-rate').value=String(object(config.global_spawn_rate)[kind]??0);
 input('spawn-cap').value=String(object(config.world_cap)[kind]??0);
 input('species-enabled').checked=Array.isArray(config.enabled_species)&&config.enabled_species.includes(kind);
 updateRegion(world,kind);
}
export function bindSpawn(){species().onchange=render;bindRegion();}
export function updateSpawn(w:World,refresh:boolean){world=w;if(refresh)render();}
export function spawnPatch(w:World){
 const config=object(w.effective_config),kind=species().value;
 const enabled=new Set(Array.isArray(config.enabled_species)?config.enabled_species.map(String):[]);
 if(input('species-enabled').checked)enabled.add(kind);else enabled.delete(kind);
 return {global_spawn_rate:{...object(config.global_spawn_rate),[kind]:Number(input('spawn-rate').value)},
  world_cap:{...object(config.world_cap),[kind]:Number(input('spawn-cap').value)},enabled_species:[...enabled],...regionPatch(w,kind)};
}
