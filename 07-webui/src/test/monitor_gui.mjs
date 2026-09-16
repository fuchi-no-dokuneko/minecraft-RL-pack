const {chromium}=await import(process.env.PLAYWRIGHT_MODULE??'playwright');
import {assert,evidence,save,worlds,select,query,field} from './monitor_probe.mjs';
import {settings} from './monitor_settings.mjs';
import {reconnect} from './monitor_events.mjs';
const context=await chromium.launchPersistentContext(`${process.cwd()}/07-webui/data/chrome-monitor-uat`,{
 executablePath:'/opt/google/chrome/chrome',headless:false,ignoreHTTPSErrors:true,viewport:{width:1600,height:1000},
 args:['--ozone-platform=x11','--window-position=0,0','--window-size=1700,1060']});
try{
 await context.addInitScript(()=>localStorage.removeItem('minecraft-event-cursor'));
 const page=context.pages()[0];page.setDefaultTimeout(20000);await page.goto('https://127.0.0.1:8443/');
 await page.waitForFunction(()=>document.querySelector('#event-status').dataset.snapshotCursor);
 evidence.snapshot_recovery={cursor:await page.locator('#event-status').getAttribute('data-snapshot-cursor'),
  status:await page.locator('#event-status').textContent()};
 const list=(await worlds()).filter(w=>w.connected);assert.equal(list.length,2);
 for(const world of list){
  await select(page,world);const actor=world.actors.find(a=>a.species==='human_r');
  await page.selectOption('#actor',actor.actor_uuid);
  assert.equal(await field(page,'角色身份'),actor.actor_uuid);assert.equal(Number(await field(page,'生命')),actor.health);
  const first=await query(page,'#advancements','advancements');assert.equal(first.actor_uuid,actor.actor_uuid);
  const last=first.advancements.at(-1).advancement_id;
  await page.click('#next-query');
  await page.waitForFunction(id=>JSON.parse(document.querySelector('#query-result').textContent).advancements.at(-1).advancement_id!==id,last);
  evidence.queries.push(JSON.parse(await page.locator('#query-result').textContent()));
  const storage=await query(page,'#storage-query','items');assert.equal(storage.world_uuid,world.world_uuid);
  const target=world.actors.find(a=>a.species==='witch_r');await page.selectOption('#distance-target',target.actor_uuid);
  const distance=await query(page,'#distance-query','distance');
  assert(Math.abs(distance.distance-Math.hypot(...actor.position.map((x,i)=>x-target.position[i])))<1e-6);
  evidence.worlds.push({world:world.world_uuid,actor:actor.actor_uuid,health:actor.health,distance,storage});
 }
 const b=list.find(w=>w.composition==='control');await select(page,b);
 await settings(page,b);await reconnect(page,context,b);
 await page.evaluate(()=>window.scrollTo(0,0));
 await page.screenshot({path:'fan-out/monitor-web-uat.png',fullPage:true});save();
 await page.screenshot({path:'fan-out/monitor-viewport-uat.png'});
 console.log('TWO_WORLD_MONITOR_SETTINGS_RECONNECT_GUI_PASS');
}finally{save();await context.close();}
