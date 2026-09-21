const {chromium}=await import(process.env.PLAYWRIGHT_MODULE??'playwright');
import fs from 'node:fs';
import {assert,worlds,select,evidence} from './monitor_probe.mjs';
import {owners} from './control_owners.mjs';
import {spawns} from './control_spawns.mjs';
import {cameras} from './control_cameras.mjs';
import {reconnect} from './monitor_events.mjs';
import {switching} from './control_switch.mjs';
const out={};const context=await chromium.launchPersistentContext(`${process.cwd()}/07-webui/data/chrome-controls-uat`,{
 executablePath:'/opt/google/chrome/chrome',headless:false,ignoreHTTPSErrors:true,viewport:{width:1600,height:1000},
 args:['--ozone-platform=x11','--window-position=0,0','--window-size=1700,1060']});
try{
 await context.addInitScript(()=>localStorage.removeItem('minecraft-event-cursor'));
 const page=context.pages()[0];page.setDefaultTimeout(20000);await page.goto('https://127.0.0.1:8443/');
 await page.waitForSelector('#spawn-species');
 await page.waitForFunction(()=>document.querySelector('#event-status').dataset.snapshotCursor);
 out.snapshot_recovery={cursor:await page.locator('#event-status').getAttribute('data-snapshot-cursor')};
 const list=(await worlds()).filter(w=>w.connected);assert.equal(list.length,2);
 const id=JSON.parse(fs.readFileSync('02-minecraft-runtime/data/b/instance.json')).world_uuid;
 const b=list.find(w=>w.world_uuid===id),a=list.find(w=>w.world_uuid!==id);
 await select(page,a);out.owners=await owners(page,a);out.spawn=await spawns(page,a);
 await reconnect(page,context,a);out.reconnect=evidence.events;
 out.switching=await switching(page,a,b);
 await select(page,b);out.cameras=await cameras(page,b);assert.equal(out.cameras.length,18);
 await page.locator('#settings-panel').scrollIntoViewIfNeeded();
 await page.screenshot({path:'fan-out/monitor-controls-web.png',fullPage:true});
 out.status='PASS';console.log('NATIVE_UI_CONTROLLER_HANDOFF_SPAWN_AND_18_CAMERA_MODES_PASS');
}catch(error){out.status='FAIL';out.error=String(error);throw error;}
finally{fs.writeFileSync('fan-out/monitor-controls-result.json',JSON.stringify(out,null,2));await context.close();}
