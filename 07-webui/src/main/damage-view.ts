import type {World} from './types';

export function damageView(result:any,world?:World){
 const view=document.querySelector<HTMLElement>('#damage-view')!;
 view.replaceChildren();view.hidden=!result;if(!result)return;
 const title=document.createElement('p');
 title.textContent=`tick ${result.tick} · 累計扣血 ${result.total_damage.toFixed(3)} · ${result.event_count} 筆`;
 view.append(title);
 const table=document.createElement('table'),head=table.createTHead().insertRow();
 for(const label of ['tick','受傷角色','來源','武器','扣血']){
  const cell=document.createElement('th');cell.textContent=label;head.append(cell);
 }
 const body=table.createTBody();
 const actor=(id:string)=>id?`${world?.actors.find(a=>a.actor_uuid===id)?.species??'角色'} · ${id.slice(0,4)}`:'環境';
 for(const event of result.events){
  const p=event.payload,row=body.insertRow();row.dataset.eventId=event.event_id;
  const values=[event.tick,`${actor(p.actor_uuid)} / ${p.life_index}`,actor(p.source_actor_uuid),
   p.weapon_snapshot?.item_id?.replace('minecraft:','')??p.damage_type,p.damage.toFixed(3)];
  for(const value of values)row.insertCell().textContent=String(value);
  row.title=`${event.event_id} · ${p.health_before} → ${p.health_after}`;
 }
 view.append(table);
}
