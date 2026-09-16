import {assert,evidence,rpc} from './monitor_probe.mjs';
export async function reconnect(page,context,world){
 const before=await page.locator('#events').getAttribute('data-cursor');
 await context.setOffline(true);
 await page.waitForFunction(()=>document.querySelector('#event-status').dataset.state==='reconnecting');
 evidence.offline_status=await page.locator('#event-status').textContent();
 const disconnected=await page.locator('#events').getAttribute('data-cursor');
 const lease=(await rpc(world,'AcquireEnvironment',{job_id:'monitor-reconnect',mode:'MANUAL'})).env_session_id;
 let expected;
 try{
  for(let i=0;i<4;i++)await rpc(world,'SetConfig',{hunger_enabled:i%2===1},lease);
  expected=(await rpc(world,'GetEvents')).events.filter(e=>e.event_type==='CONFIG_APPLIED').slice(-4);
  assert.equal(await page.locator('#events').getAttribute('data-cursor'),disconnected);
 }finally{await rpc(world,'ReleaseEnvironment',{mode:'FROZEN'},lease);await context.setOffline(false);}
 await page.waitForFunction(ids=>{
  const values=document.querySelector('#events').textContent.split('\n').filter(Boolean).map(JSON.parse);
  return ids.every(id=>values.some(v=>v.payload?.event_id===id));
 },expected.map(e=>e.event_id),{timeout:20000});
 const rows=(await page.locator('#events').textContent()).split('\n').filter(Boolean).map(JSON.parse);
 assert(rows.every(e=>e.world_uuid===world.world_uuid));
 assert.equal(new Set(rows.map(e=>e.event_id)).size,rows.length);
 evidence.events={before,disconnected,after:await page.locator('#events').getAttribute('data-cursor'),expected,rows};
}
