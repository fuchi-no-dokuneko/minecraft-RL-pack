import {assert,evidence,rpc,worlds} from './monitor_probe.mjs';
export async function settings(page,world){
 const original=world.effective_config.hunger_enabled;
 await page.locator('#hunger').setChecked(!original);
 const lease=(await rpc(world,'AcquireEnvironment',{job_id:'monitor-conflict',mode:'MANUAL'})).env_session_id;
 try{
  await page.click('#apply-settings');
  await page.waitForFunction(()=>document.querySelector('#settings-result').textContent.includes('CONTROL_CONFLICT'));
  assert.equal((await worlds()).find(w=>w.world_uuid===world.world_uuid).effective_config.hunger_enabled,original);
  evidence.conflict=await page.locator('#settings-result').textContent();
 }finally{await rpc(world,'ReleaseEnvironment',{mode:'FROZEN'},lease);}
 await page.locator('#hunger').setChecked(!original);await page.click('#apply-settings');
 await page.waitForFunction(()=>document.querySelector('#settings-result').textContent.startsWith('已套用'));
 const updated=(await worlds()).find(w=>w.world_uuid===world.world_uuid);
 assert.equal(updated.effective_config.hunger_enabled,!original);
 evidence.settings={before:original,after:updated.effective_config.hunger_enabled,status:await page.locator('#settings-result').textContent(),
  request_id:await page.locator('#settings-result').getAttribute('data-request-id')};
 await page.locator('#hunger').setChecked(original);await page.click('#apply-settings');
 await page.waitForFunction(id=>document.querySelector('#settings-result').dataset.requestId!==id,evidence.settings.request_id);
 assert.equal((await worlds()).find(w=>w.world_uuid===world.world_uuid).effective_config.hunger_enabled,original);
}
