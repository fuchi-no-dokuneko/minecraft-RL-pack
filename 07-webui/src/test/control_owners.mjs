import {assert,rpc,field,worlds} from './monitor_probe.mjs';

export async function owners(page,world){
 const actor=world.actors.find(a=>a.species==='human_r');await page.selectOption('#actor',actor.actor_uuid);
 const env=(await rpc(world,'AcquireEnvironment',{job_id:'monitor-owner-job',mode:'TRAINING'})).env_session_id;
 const lease=await rpc(world,'AcquireActor',{actor_uuid:actor.actor_uuid,controller_id:'monitor-policy'},env);
 const frame={actor_uuid:actor.actor_uuid,actor_session_id:lease.actor_session_id};let failure;
 const timer=setInterval(()=>void rpc(world,'Heartbeat',{actors:[frame]},env).catch(e=>failure=String(e)),1000);
 const result={};
 try{
  await page.waitForFunction(()=>document.querySelector('#actor-values dd[data-field="控制者"]').textContent==='monitor-policy');
  result.first=await field(page,'控制者');
  const next=await rpc(world,'TransferActor',{...frame,next_controller_id:'monitor-human'},env);frame.actor_session_id=next.actor_session_id;
  await page.waitForFunction(()=>document.querySelector('#actor-values dd[data-field="控制者"]').textContent==='monitor-human');
  result.next=await field(page,'控制者');
  const current=(await worlds()).find(w=>w.world_uuid===world.world_uuid);
  assert.equal(current.actor_controllers[actor.actor_uuid],result.next);
  assert.equal(current.environment_controller,'monitor-owner-job');
  assert(!failure,failure);result.world=current;
 }finally{
  clearInterval(timer);await rpc(world,'ReleaseActor',{...frame,next_mode:'EXTERNAL_WAIT'},env);
  await rpc(world,'ReleaseEnvironment',{mode:'FROZEN'},env);
 }
 return result;
}
