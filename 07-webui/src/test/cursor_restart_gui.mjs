const {chromium}=await import(process.env.PLAYWRIGHT_MODULE??'playwright');
import {promisify} from 'node:util';
import {execFile} from 'node:child_process';
import fs from 'node:fs';
import {setTimeout as delay} from 'node:timers/promises';
import {assert,worlds,select} from './monitor_probe.mjs';
const exec=promisify(execFile),results=[];
const context=await chromium.launchPersistentContext(`${process.cwd()}/07-webui/data/chrome-restart-uat`,{
 executablePath:'/opt/google/chrome/chrome',headless:false,ignoreHTTPSErrors:true,viewport:{width:1600,height:1000},
 args:['--ozone-platform=x11','--window-position=0,0','--window-size=1700,1060']});
try{
 const page=context.pages()[0];page.setDefaultTimeout(30000);await page.goto('https://127.0.0.1:8443/');
 await page.waitForFunction(()=>document.querySelector('#event-status').dataset.state==='connected');
 for(let i=0;i<2;i++){
  const before=await worlds(),cursor=await page.locator('#events').getAttribute('data-cursor');
  const previous=await page.locator('#event-status').getAttribute('data-snapshot-cursor');
  const started=Date.now(),stop=await exec('03-control-platform/start.sh',['--stop'],{timeout:25000});
  await page.waitForFunction(()=>document.querySelector('#event-status').dataset.state==='reconnecting');
  const start=await exec('03-control-platform/start.sh',[],{timeout:10000});
  let after;
  for(let attempt=0;attempt<120;attempt++){
   try{after=await worlds();if(after.filter(w=>w.connected).length===2)break;}catch{}
   await delay(250);
  }
  assert.equal(after?.filter(w=>w.connected).length,2);
  await page.waitForFunction(old=>{const s=document.querySelector('#event-status');return s.dataset.state==='connected'&&s.dataset.snapshotCursor!==old;},previous);
  const next=await page.locator('#event-status').getAttribute('data-snapshot-cursor');
  if(i)assert(Number(next)>Number(cursor),'Restart reused event IDs');
  for(const w of after){const old=before.find(v=>v.world_uuid===w.world_uuid);assert.equal(w.incarnation,old.incarnation);assert.equal(w.episode_id,old.episode_id);}
  const id=JSON.parse(fs.readFileSync('02-minecraft-runtime/data/b/instance.json')).world_uuid;
  const b=after.find(w=>w.world_uuid===id);await select(page,b);
  assert.equal(Number(await page.locator('#panels').getAttribute('data-tick')),b.tick);
  results.push({before,after,cursor,snapshot_cursor:next,seconds:(Date.now()-started)/1000,stop:stop.stdout,start:start.stdout});
  fs.writeFileSync('fan-out/sse-restart-native.json',JSON.stringify(results,null,2));
 }
 await page.screenshot({path:'fan-out/sse-restart-uat.png'});console.log('TWO_PLATFORM_RESTARTS_NATIVE_WORLDS_CURSOR_GUI_PASS');
}finally{await context.close();}
