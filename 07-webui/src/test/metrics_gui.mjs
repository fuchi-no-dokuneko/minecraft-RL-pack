const {chromium}=await import(process.env.PLAYWRIGHT_MODULE??'playwright');
import fs from 'node:fs';
import {assert,api,worlds,select} from './monitor_probe.mjs';
const result={worlds:[]},samples=new Map();
const context=await chromium.launchPersistentContext(`${process.cwd()}/07-webui/data/chrome-metrics-uat`,{
 executablePath:'/opt/google/chrome/chrome',headless:false,ignoreHTTPSErrors:true,viewport:{width:1600,height:1000},
 args:['--ozone-platform=x11','--window-position=0,0','--window-size=1700,1060']});
try{
 const page=context.pages()[0];page.setDefaultTimeout(20000);
 page.on('response',async response=>{if(response.url().endsWith('/api/resources')){
  const data=await response.json();samples.set(String(data.sampled_at_unix_ms),data);
 }});
 await page.goto('https://127.0.0.1:8443/');
 await page.waitForFunction(()=>Number(document.querySelector('#cpu-chart').dataset.count)>=2);
 const list=(await worlds()).filter(w=>w.connected),jobs=(await api('/api/training')).jobs;
 const job=jobs.find(j=>process.env.UAT_TRAINING_JOB?j.job_id===process.env.UAT_TRAINING_JOB:j.job_id.startsWith('telemetry-uat'));
 assert(job&&job.latest.status==='COMPLETED'&&job.latest.loss!==null);
 for(const world of list){
  await select(page,world);const panel=page.locator('#resource-panel');
  const data=samples.get(await panel.getAttribute('data-sample'));
  const row=data.worlds.find(w=>w.world_uuid===world.world_uuid);
  assert(row?.running);assert.equal(await panel.getAttribute('data-episode'),row.episode_id);
  assert.equal(Number(await panel.getAttribute('data-tick')),row.tick);
  assert.equal(await page.locator('#resource-values dd[data-field="世界 JVM"]').textContent(),`PID ${row.pid}`);
  const options=await page.locator('#training-job option').evaluateAll(rows=>rows.map(r=>r.value));
  const expected=jobs.filter(j=>j.latest.worlds.some(w=>w.world_uuid===world.world_uuid)).map(j=>j.job_id);
  assert.deepEqual(options,expected);result.worlds.push({world:world.world_uuid,resource:row,jobs:options});
 }
 const target=list.find(w=>w.world_uuid===job.latest.worlds[0].world_uuid);await select(page,target);
 await page.selectOption('#training-job',job.job_id);
 assert.equal(Number(await page.locator('#loss-chart').getAttribute('data-count')),job.samples.filter(s=>s.loss!==null).length);
 assert.equal(Number(await page.locator('#training-values dd[data-field="有效轉移"]').textContent()),job.latest.transitions);
 result.training=job;await page.locator('#resource-panel').scrollIntoViewIfNeeded();
 await page.screenshot({path:'fan-out/metrics-monitor-uat.png'});
 console.log('RESOURCE_AND_TRAINING_GUI_PASS');
}finally{
 fs.writeFileSync('fan-out/metrics-monitor-uat.json',JSON.stringify(result,null,2));await context.close();
}
