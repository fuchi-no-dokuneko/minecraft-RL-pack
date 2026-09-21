import {assert,rpc,worlds,select} from './monitor_probe.mjs';

export async function switching(page,a,b){
 const original=structuredClone(a.effective_config);await select(page,a);
 await page.selectOption('#spawn-species','zombie_r');await page.locator('#spawn-rate').fill('121');
 let release,seen;const gate=new Promise(r=>release=r),started=new Promise(r=>seen=r);
 await page.route('**/AcquireEnvironment',async route=>{seen();await gate;await route.continue();});
 try{
  await page.click('#apply-settings');await started;await select(page,b);
  assert.equal(await page.locator('#settings-result').textContent(),'');release();
  await page.waitForFunction(()=>!document.querySelector('#apply-settings').disabled);
  const current=await worlds(),first=current.find(w=>w.world_uuid===a.world_uuid),second=current.find(w=>w.world_uuid===b.world_uuid);
  assert.equal(first.effective_config.global_spawn_rate.zombie_r,121);
  assert.deepEqual(second.effective_config,b.effective_config);
  assert.equal(await page.locator('#settings-result').textContent(),'');
  return {world_before:a.world_uuid,world_selected:b.world_uuid,applied:first.effective_config.global_spawn_rate};
 }finally{
  release();await page.unroute('**/AcquireEnvironment');
  const env=(await rpc(a,'AcquireEnvironment',{job_id:'monitor-switch-restore',mode:'MANUAL'})).env_session_id;
  try{await rpc(a,'SetConfig',{global_spawn_rate:original.global_spawn_rate},env);}
  finally{await rpc(a,'ReleaseEnvironment',{mode:'FROZEN'},env);}
 }
}
