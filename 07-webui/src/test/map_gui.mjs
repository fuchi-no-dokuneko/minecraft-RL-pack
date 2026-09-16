const {chromium}=await import(process.env.PLAYWRIGHT_MODULE??'playwright');
import fs from 'node:fs';
const root=process.cwd();
const context=await chromium.launchPersistentContext(`${root}/07-webui/data/chrome-map-uat`,{
 executablePath:'/opt/google/chrome/chrome',headless:false,ignoreHTTPSErrors:true,viewport:{width:1600,height:1000},
 args:['--ozone-platform=x11','--window-position=0,0','--window-size=1700,1060']});
try{
 const page=context.pages()[0];await page.goto('https://127.0.0.1:8443/');
 const results=[];
 for(const id of ['ccd455f5-68a5-4749-b37c-d40341a5a4b4','6fa58f2f-b20b-4452-88df-70166a229850']){
  await page.selectOption('#world',id);await page.click('#refresh');
  await page.waitForFunction(id=>document.querySelector('#map-status').textContent.includes(id),id,{timeout:30000});
  for(const layer of ['positions','current','visited']){
   await page.selectOption('#layer',layer);
   const png=await page.locator('#map').evaluate(c=>c.toDataURL('image/png'));
   fs.writeFileSync(`${root}/fan-out/map-${id.slice(0,4)}-${layer}.png`,Buffer.from(png.split(',')[1],'base64'));
  }
  const scores=await page.locator('#scores').textContent();
  await page.locator('#map').evaluate(c=>{c.width=1024;c.height=1024;});await page.selectOption('#layer','current');
  if(await page.locator('#scores').textContent()!==scores)throw Error('SCALE_SCORE_MISMATCH');
  const scaled=await page.locator('#map').evaluate(c=>c.toDataURL('image/png'));
  fs.writeFileSync(`${root}/fan-out/map-${id.slice(0,4)}-1024.png`,Buffer.from(scaled.split(',')[1],'base64'));
  await page.locator('#map').evaluate(c=>{c.width=2048;c.height=2048;});await page.selectOption('#layer','visited');
  results.push({world:id,status:await page.locator('#map-status').textContent(),scores:await page.locator('#scores').textContent(),canvas:await page.locator('#map').evaluate(c=>({width:c.width,height:c.height,tick:c.dataset.tick,snapshot_id:c.dataset.snapshotId}))});
 }
 await page.screenshot({path:`${root}/fan-out/map-web-uat.png`,fullPage:true});
 fs.writeFileSync(`${root}/fan-out/map-web-uat.json`,JSON.stringify(results,null,2));
 console.log('TWO_WORLD_NATIVE_SNAPSHOT_MAP_GUI_PASS',results);
}finally{await context.close();}
