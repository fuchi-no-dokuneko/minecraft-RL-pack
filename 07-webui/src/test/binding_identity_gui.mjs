const {chromium}=await import(process.env.PLAYWRIGHT_MODULE??'playwright');
import fs from 'node:fs';
import assert from 'node:assert/strict';
const instance=JSON.parse(fs.readFileSync('02-minecraft-runtime/data/b/instance.json','utf8'));
const out={};
const context=await chromium.launchPersistentContext(`${process.cwd()}/07-webui/data/chrome-binding-uat`,{
 executablePath:'/opt/google/chrome/chrome',headless:false,ignoreHTTPSErrors:true,viewport:{width:1600,height:1000},
 args:['--ozone-platform=x11','--window-position=0,0','--window-size=1700,1060']});
try{
 const page=context.pages()[0];page.setDefaultTimeout(20000);
 await page.goto('https://127.0.0.1:8443/');
 await page.locator(`#world option[value="${instance.world_uuid}"]`).waitFor({state:'attached'});
 const pending=page.waitForResponse(r=>r.request().method()==='POST'&&r.url().includes(`/api/worlds/${instance.world_uuid}/GetRegionSnapshot`));
 await page.locator('#world').selectOption(instance.world_uuid);
 const response=await pending,request=response.request().postDataJSON(),result=await response.json();
 assert.equal(result.code,'OK');
 for(const key of ['world_uuid','incarnation','episode_id'])assert.equal(request[key],result[key]);
 assert.equal(request.world_uuid,instance.world_uuid);assert.equal(request.incarnation,instance.incarnation);
 assert.equal(request.request_id,result.request_id);assert.equal(typeof request.request_id,'string');
 assert(!('command_seq' in request));assert(!('worldUuid' in request));
 await page.screenshot({path:'fan-out/binding-identity-web.png'});
 Object.assign(out,{status:'PASS',request,result});
 console.log('GENERATED_TYPESCRIPT_IDENTITY_NATIVE_GUI_REQUEST_PASS');
}catch(error){Object.assign(out,{status:'FAIL',error:String(error)});throw error;}
finally{fs.writeFileSync('fan-out/binding-identity-result.json',JSON.stringify(out,null,2));await context.close();}
