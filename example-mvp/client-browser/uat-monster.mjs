import {chromium} from './.local-tool-app/node_modules/playwright/index.mjs';
import fs from 'node:fs';import zlib from 'node:zlib';import assert from 'node:assert/strict';
import {helpers} from './uat-support.mjs';
const out=`evidence/browser/monster-${Date.now()}`;fs.mkdirSync(out,{recursive:true});
const browser=await chromium.launch({executablePath:'/usr/bin/google-chrome',headless:false,
 env:{...process.env,WAYLAND_DISPLAY:'wayland-0'},args:['--ozone-platform=wayland','--disable-sync']});
const page=await browser.newPage({ignoreHTTPSErrors:true,viewport:{width:1440,height:1100}}),records=[];
const h=helpers(page,records);let pass=false;
try{
 await page.goto('https://127.0.0.1:18443/');await page.waitForFunction(()=>document.querySelector('#blocks').textContent!=='—');
 await page.locator('#actor').selectOption('advanced');
 await h.reply('AcquireControl',()=>page.locator('#acquire').click());
 let before=await h.actor('advanced');await h.key('w');
 assert.equal((await h.actor('advanced')).z,before.z-.25);
 await page.locator('#yaw').fill('90');await h.action('aim');assert.equal((await h.actor('advanced')).yaw,90);
 await page.locator('#target').selectOption('human');before=await h.actor('human');
 await h.action('melee');assert.equal((await h.actor('human')).health,before.health-4);await h.step(10);
 before=await h.actor('advanced');await h.action('shoot');assert.equal((await h.actor('advanced')).ammo,before.ammo-1);
 await h.action('use-ability');assert.equal((await h.observe()).data.actors.filter(a=>a.parent_id==='advanced').length,2);
 await h.reply('ReleaseControl',()=>page.locator('#release').click());assert.equal((await h.actor('advanced')).lease,'');
 pass=true;
}finally{
 await page.screenshot({path:out+'/monster.png',fullPage:true});await browser.close();
 fs.writeFileSync(out+'/result.json.gz',zlib.gzipSync(JSON.stringify({pass,actor_id:'advanced',records})));
 console.log(JSON.stringify({pass,evidence:out}));
}
