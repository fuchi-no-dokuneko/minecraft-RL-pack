import {chromium} from './.local-tool-app/node_modules/playwright/index.mjs';
import fs from 'node:fs';
import zlib from 'node:zlib';
import assert from 'node:assert/strict';
import {helpers} from './uat-support.mjs';
import {inventory} from './uat-inventory.mjs';
const root=`evidence/browser/${Date.now()}`;fs.mkdirSync(root,{recursive:true});
const browser=await chromium.launch({executablePath:'/usr/bin/google-chrome',headless:false,
 env:{...process.env,WAYLAND_DISPLAY:'wayland-0'},args:['--ozone-platform=wayland','--disable-sync']});
const page=await browser.newPage({ignoreHTTPSErrors:true,viewport:{width:1440,height:1100}}),records=[],errors=[];
page.on('pageerror',e=>errors.push(e.message));const h=helpers(page,records);
let passed=false;
try{
 await page.goto('https://127.0.0.1:18443/');await page.waitForFunction(()=>document.querySelector('#blocks').textContent!=='—');
 await page.locator('#actor').selectOption('human');await h.reply('AcquireControl',()=>page.locator('#acquire').click());
 let before=await h.actor(),a=await h.key('w');assert.equal(a.z,before.z-.25);
 a=await h.key('Space');assert.ok(a.y>before.y);await h.step(10);
 await page.locator('#yaw').fill('90');a=await h.action('aim');assert.equal(a.yaw,90);
 await inventory(page,h);
 before=await h.actor('monster');await page.locator('#target').selectOption('monster');await h.action('melee');
 assert.equal((await h.actor('monster')).health,before.health-4);await h.step(10);
 before=await h.actor();a=await h.action('shoot');assert.equal(a.ammo,before.ammo-1);
 await h.action('use-ability');assert.equal((await h.observe()).data.actors.filter(a=>a.source==='skill').length,2);
 await h.reply('ReleaseControl',()=>page.locator('#release').click());assert.equal((await h.actor()).lease,'');
 assert.deepEqual(errors,[]);passed=true;
}finally{
 await page.screenshot({path:root+'/browser.png',fullPage:true});
 fs.writeFileSync(root+'/result.json.gz',zlib.gzipSync(JSON.stringify({pass:passed,errors,records})));
 await browser.close();console.log(JSON.stringify({pass:passed,evidence:root}));
}
