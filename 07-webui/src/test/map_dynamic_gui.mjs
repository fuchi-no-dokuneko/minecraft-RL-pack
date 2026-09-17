const {chromium}=await import(process.env.PLAYWRIGHT_MODULE??'playwright');
import fs from 'node:fs';
import assert from 'node:assert/strict';
import {connect} from './map_dynamic_api.mjs';
import {check} from './map_dynamic_check.mjs';
const fixture=JSON.parse(fs.readFileSync('fan-out/map-dynamic-fixture.json'));
const result='fan-out/map-dynamic-result.json';fs.rmSync(result,{force:true});
const context=await chromium.launchPersistentContext(`${process.cwd()}/07-webui/data/chrome-dynamic-map`,{
 executablePath:'/opt/google/chrome/chrome',headless:false,ignoreHTTPSErrors:true,viewport:{width:1600,height:1000},
 args:['--ozone-platform=x11','--window-position=1920,0','--window-size=1700,1060']});
const runs=[];
try{
 const page=context.pages()[0];await page.goto('https://127.0.0.1:8443/');
 await page.selectOption('#world',fixture.world.world_uuid);await page.click('#refresh');
 await page.waitForFunction(id=>document.querySelector('#map-status').textContent.includes(id),fixture.world.world_uuid);
 const api=connect(page,fixture);
 runs.push(await check(page,api,'initial',0));
 const moved=await api.step(22,1);assert.equal(moved.new_cells,3);
 runs.push(await check(page,api,'moved',22));
 const dead=await api.step(400,0);
 assert.equal(dead.observation.actors.find(a=>a.actor_uuid===fixture.leases[0].actor_uuid).life_state,'DEAD');
 runs.push(await check(page,api,'dead',422));
 await page.locator('#map').evaluate(c=>{c.width=2048;c.height=2048;});await page.selectOption('#layer','visited');
 await page.locator('#map-status').evaluate(el=>el.scrollIntoView({block:'start'}));
 await page.screenshot({path:'fan-out/map-dynamic-gui.png'});
 fs.writeFileSync(result,JSON.stringify({status:'PASS',world_uuid:fixture.world.world_uuid,episode_id:fixture.world.episode_id,runs},null,2));
 console.log('NATIVE_DYNAMIC_MAP_PIXELS_SCORES_SCALE_PASS');
}catch(error){fs.writeFileSync(result,JSON.stringify({status:'FAIL',error:String(error),runs},null,2));throw error;}
finally{await context.close();}
