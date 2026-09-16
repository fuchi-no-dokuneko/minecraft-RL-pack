import { chromium } from './.local-tool-app/node_modules/playwright/index.mjs';
import fs from 'node:fs';
const browser=await chromium.launch({executablePath:'/usr/bin/google-chrome',
 headless:false,env:{...process.env,WAYLAND_DISPLAY:'wayland-0'},
 args:['--ozone-platform=wayland','--disable-sync']});
try{
 const page=await browser.newPage({ignoreHTTPSErrors:true,viewport:{width:1440,height:1000}});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('https://127.0.0.1:18443/');
 await page.waitForFunction(()=>document.querySelector('#connection').textContent.includes('FABRIC CONNECTED'),{timeout:30000});
 await page.waitForFunction(()=>document.querySelector('#blocks').textContent!=='—');
 await page.screenshot({path:'evidence/preflight/live-browser.png'});
 fs.writeFileSync('evidence/preflight/live-browser.json',JSON.stringify({
  errors,tick:await page.locator('#tick').textContent(),
  actors:await page.locator('#actors').textContent(),
  blocks:await page.locator('#blocks').textContent()},null,2));
 console.log('Live Fabric browser',errors);
}finally{await browser.close();}
