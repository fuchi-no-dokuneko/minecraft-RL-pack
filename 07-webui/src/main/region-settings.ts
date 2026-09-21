import type {World} from './types';
import {object,choices} from './details';
export const regionFields=`<label>生成區域 <select id="spawn-region"></select></label>
<label>區域倍率 <input id="region-rate" type="number" min="0" step="any" required></label>
<label>區域存活上限 <input id="region-cap" type="number" min="0" step="1" required></label>`;
const select=()=>document.querySelector<HTMLSelectElement>('#spawn-region')!;
const input=(name:string)=>document.querySelector<HTMLInputElement>('#'+name)!;
let world:World,kind:string;
function regions(w:World){const rows=object(w.effective_config).spawn_regions;return Array.isArray(rows)?rows.map(object):[];}
function render(){
 const rows=regions(world);choices(select(),rows.map(r=>[String(r.region_id),String(r.region_id)]));
 const row=rows.find(r=>r.region_id===select().value);
 for(const id of ['region-rate','region-cap'])input(id).disabled=!row;
 input('region-rate').value=String(object(row?.multipliers)[kind]??1);
 input('region-cap').value=String(object(row?.cap)[kind]??0);
}
export function bindRegion(){select().onchange=render;}
export function updateRegion(w:World,species:string){world=w;kind=species;render();}
export function regionPatch(w:World,species:string){
 return {spawn_regions:regions(w).map(r=>r.region_id===select().value?{...r,
  multipliers:{...object(r.multipliers),[species]:Number(input('region-rate').value)},
  cap:{...object(r.cap),[species]:Number(input('region-cap').value)}}:r)};
}
