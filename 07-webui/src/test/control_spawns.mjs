import {assert,rpc,worlds} from './monitor_probe.mjs';

export async function spawns(page,world){
 const original=structuredClone(world.effective_config),kind='zombie_r';
 const region=original.spawn_regions[0].region_id;
 const other=(await worlds()).find(w=>w.connected&&w.world_uuid!==world.world_uuid);
 await page.selectOption('#spawn-species',kind);await page.selectOption('#spawn-region',region);
 await page.locator('#spawn-rate').fill('120');await page.locator('#spawn-cap').fill('12');
 await page.locator('#region-rate').fill('2');await page.locator('#region-cap').fill('6');
 await page.locator('#species-enabled').setChecked(false);
 const before=await page.locator('#settings-result').getAttribute('data-request-id');
 let result;
 try{
  await page.click('#apply-settings');
  await page.waitForFunction(id=>document.querySelector('#settings-result').dataset.requestId!==id&&
   !document.querySelector('#apply-settings').disabled&&document.querySelector('#settings-result').textContent.startsWith('已套用'),before);
  const after=(await worlds()).find(w=>w.world_uuid===world.world_uuid),config=after.effective_config;
  assert.equal(config.global_spawn_rate[kind],120);assert.equal(config.world_cap[kind],12);
  assert(!config.enabled_species.includes(kind));
  const r=config.spawn_regions.find(v=>v.region_id===region);assert.equal(r.multipliers[kind],2);assert.equal(r.cap[kind],6);
  const unchanged=(await worlds()).find(w=>w.world_uuid===other.world_uuid);
  assert.deepEqual(unchanged.effective_config,other.effective_config);assert.equal(unchanged.tick,other.tick);
  result={world:after,request_id:await page.locator('#settings-result').getAttribute('data-request-id'),
   displayed_tick:Number(await page.locator('#settings-result').getAttribute('data-tick'))};
  assert.equal(result.displayed_tick,after.tick);
 }finally{
  const env=(await rpc(world,'AcquireEnvironment',{job_id:'monitor-restore',mode:'MANUAL'})).env_session_id;
  try{await rpc(world,'SetConfig',Object.fromEntries(['global_spawn_rate','world_cap','enabled_species','spawn_regions'].map(k=>[k,original[k]])),env);}
  finally{await rpc(world,'ReleaseEnvironment',{mode:'FROZEN'},env);}
 }
 return result;
}
