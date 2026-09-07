import {el,state,action} from './api.js';
export function install(refresh){
 const box=document.createElement('div');box.id='actor-controls';
 box.innerHTML=`<details open><summary>Actor actions / 角色動作</summary>
 <label>Target / 目標<select id="target"></select></label>
 <div class="row"><button id="melee">Melee / 近戰</button><button id="shoot">Shoot / 射擊</button></div>
 <label>Yaw / 朝向 <input id="yaw" type="number" value="0" step="15"></label><button id="aim">Aim / 瞄準</button>
 <label>Ability / 技能<select id="ability"><option>summon</option><option>resurrect</option><option>breed</option><option>region</option></select></label><button id="use-ability">Use ability / 使用技能</button>
 </details><details><summary>Inventory / 背包</summary><pre id="inventory"></pre>
 <label>Slot / 格位<select id="slot">${Array.from({length:9},(_,i)=>`<option>${i}</option>`).join('')}</select></label>
 <label>Destination / 目的格<select id="target-slot">${Array.from({length:9},(_,i)=>`<option>${i}</option>`).join('')}</select></label>
 <label>Equipment / 裝備<select id="equipment"><option>mainhand</option><option>chest</option></select></label>
 <div class="row"><button id="craft">Craft gun</button><button id="inventory_move">Move item</button></div>
 <div class="row"><button id="equip">Equip</button><button id="unequip">Unequip</button></div>
 <div class="row"><button id="drop">Drop</button><button id="pickup">Pick up</button></div>
 <label>Block direction / 方塊方向<select id="block-dir"><option value="0,-1">North / 北</option><option value="0,1">South / 南</option><option value="-1,0">West / 西</option><option value="1,0">East / 東</option></select></label>
 <div class="row"><button id="dig">Dig</button><button id="place">Place</button></div></details>`;
 el('release').closest('.row').after(box);
 for(const id of ['melee','shoot','aim','use-ability','craft','inventory_move','equip','unequip','drop','pickup','dig','place'])el(id).onclick=async()=>{
  const [dx,dz]=el('block-dir').value.split(',').map(Number);
  try{await action(({melee:'attack','use-ability':'ability'})[id]||id,{target_id:['melee','shoot','use-ability'].includes(id)?el('target').value:'',
   yaw:+el('yaw').value,ability:el('ability').value,slot:+el('slot').value,
   target_slot:+el('target-slot').value,equipment_slot:el('equipment').value,dx,dz});await refresh();}
  catch(e){el('result').textContent=e.message;}
 };
}
export function update(){
 const selected=el('target').value;
 el('target').replaceChildren(...state.snapshot.actors.filter(a=>a.actor_id!==el('actor').value).map(a=>new Option(a.actor_id,a.actor_id)));
 if([...el('target').options].some(o=>o.value===selected))el('target').value=selected;
 const a=state.snapshot.actors.find(a=>a.actor_id===el('actor').value);
 el('inventory').textContent=a?.inventory.map((v,i)=>`${i}: ${v.id} ×${v.count}`).join('\n')||'';
}
