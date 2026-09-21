import {assert,query} from './monitor_probe.mjs';
export async function correlations(page,w,reference){
 const r=w.actors.find(a=>a.species==='human_r');await page.selectOption('#actor',r.actor_uuid);
 const transactions=JSON.parse(await page.locator('#economy-values dd[data-field="交易"]').textContent());
 assert.deepEqual(transactions.find(e=>e.event_id===reference.purchase.event_id),reference.purchase);
 const advance=await query(page,'#advancements','advancements');
 const earned=advance.advancements.find(a=>a.advancement_id==='mc:soul_trade');
 assert.deepEqual(earned,reference.achievement);assert.equal(earned.reward_event_id,reference.reward.event_id);
 assert.equal(advance.actor_uuid,r.actor_uuid);assert.equal(reference.reward.payload.actor_uuid,r.actor_uuid);
 const damage=await query(page,'#damage-query','ledger_cursor');
 assert.deepEqual(damage.events,reference.damage.events);assert.equal(damage.total_damage,reference.damage.total_damage);
 for(const id of [reference.purchase.event_id,earned.reward_event_id,...damage.events.map(e=>e.event_id)])
  assert(id.startsWith(w.episode_id+':'));
 for(const response of [advance,damage]){
  assert.equal(response.episode_id,w.episode_id);assert.equal(response.tick,w.tick);
 }
 return {purchase:reference.purchase,advance,damage};
}
