const {chromium}=await import(process.env.PLAYWRIGHT_MODULE??'playwright');
import fs from 'node:fs';
import {assert,worlds,select} from './monitor_probe.mjs';
import {worldFacts} from './monitor_facts.mjs';
import {correlations} from './monitor_correlations.mjs';
const fixture=JSON.parse(fs.readFileSync('fan-out/monitor-contract-fixture.json','utf8')),out={worlds:[]};
const context=await chromium.launchPersistentContext(`${process.cwd()}/07-webui/data/chrome-contract-uat`,{
 executablePath:'/opt/google/chrome/chrome',headless:false,ignoreHTTPSErrors:true,viewport:{width:1600,height:1000},
 args:['--ozone-platform=x11','--window-position=0,0','--window-size=1700,1060']});
try{
 await context.addInitScript(()=>localStorage.removeItem('minecraft-event-cursor'));
 const page=context.pages()[0];page.setDefaultTimeout(20000);await page.goto('https://127.0.0.1:8443/');
 await page.waitForFunction(()=>document.querySelector('#event-status').dataset.snapshotCursor);
 const list=(await worlds()).filter(w=>w.connected);assert.equal(list.length,2);
 for(const w of list){
  await select(page,w);const reference=Object.values(fixture).find(r=>r.world.world_uuid===w.world_uuid);
  const facts=await worldFacts(page,w),events=await correlations(page,w,reference);
  out.worlds.push({world:w,facts,events});
 }
 await page.locator('#damage-view').scrollIntoViewIfNeeded();
 await page.screenshot({path:'fan-out/monitor-contract-web.png'});
 out.status='PASS';console.log('TWO_NATIVE_WORLD_FIELDS_AND_EVENT_CORRELATIONS_GUI_PASS');
}catch(error){out.status='FAIL';out.error=String(error);throw error;}
finally{fs.writeFileSync('fan-out/monitor-contract-result.json',JSON.stringify(out,null,2));await context.close();}
