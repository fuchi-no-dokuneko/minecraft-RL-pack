const {chromium}=await import(process.env.PLAYWRIGHT_MODULE??'playwright');
import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
import {assert,worlds,select,query,rpc} from './monitor_probe.mjs';
const evidence={pages:[]};
const context=await chromium.launchPersistentContext(`${process.cwd()}/07-webui/data/chrome-damage-uat`,{
 executablePath:'/opt/google/chrome/chrome',headless:false,ignoreHTTPSErrors:true,viewport:{width:1600,height:1000},
 args:['--ozone-platform=x11','--window-position=0,0','--window-size=1700,1060']});
try{
 const page=context.pages()[0];page.setDefaultTimeout(20000);await page.goto('https://127.0.0.1:8443/');
 const world=(await worlds()).find(w=>w.connected&&w.composition==='control');
 await select(page,world);await page.locator('#actor-panel').scrollIntoViewIfNeeded();
 let result=await query(page,'#damage-query','ledger_cursor');const first=result;
 assert.equal(result.world_uuid,world.world_uuid);assert(result.event_count>16);
 while(true){
  evidence.pages.push(result);
  const expected=await rpc(world,'GetDamageLedger',{snapshot_id:first.snapshot_id,region_id:'score',page_size:16,
   after:evidence.pages.length===1?0:evidence.pages.at(-2).next_cursor});
  assert.deepEqual(result.events,expected.events);assert.equal(result.total_damage,expected.total_damage);
  if(result.next_cursor==null)break;
  await page.click('#next-query');
  await page.waitForFunction(id=>JSON.parse(document.querySelector('#query-result').textContent).events[0].event_id!==id,result.events[0].event_id);
  result=JSON.parse(await page.locator('#query-result').textContent());
 }
 assert.equal(evidence.pages.flatMap(p=>p.events).length,first.event_count);
 assert(await page.locator('#next-query').isDisabled());
 await page.click('#damage-query');await page.waitForSelector('#damage-view:not([hidden])');
 assert.equal(await page.locator('#damage-view tbody tr').count(),16);
 await page.locator('#damage-view').scrollIntoViewIfNeeded();
 await page.screenshot({path:'fan-out/damage-monitor-uat.png'});
 execFileSync('/mnt/agnet/AI-agent/Common-script/pc-capscreen',[
  '/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules/damage-monitor.png']);
 console.log('NATIVE_DAMAGE_LEDGER_BROWSER_PAGES_PASS',first.event_count,first.total_damage);
}finally{
 fs.writeFileSync('fan-out/damage-monitor-uat.json',JSON.stringify(evidence,null,2));await context.close();
}
