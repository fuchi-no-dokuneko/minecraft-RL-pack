import {assert,rpc} from './monitor_probe.mjs';
import {rendered} from './camera_verify.mjs';

export async function cameras(page,world){
 const before=(await rpc(world,'GetCameras')).cameras.filter(v=>v.camera.camera_id!=='uat').map(v=>v.camera);
 const rows=[];
 for(const actor of world.actors)for(const mode of ['fixed','first_person','third_person','tracking','top_down','free']){
  await page.selectOption('#camera-mode',mode);
  if(['fixed','free'].includes(mode)){
   for(const [key,value] of Object.entries({x:actor.position[0],y:actor.position[1]+4.5,z:actor.position[2]-3}))
    await page.locator('#camera-'+key).fill(String(value));
  }else await page.selectOption('#camera-actor',actor.actor_uuid);
  const old=await page.locator('#camera-result').getAttribute('data-request-id');
  await page.click('#apply-camera');
  await page.waitForFunction(id=>document.querySelector('#camera-result').dataset.requestId!==id&&
   document.querySelector('#camera-result').textContent.startsWith('已套用'),old);
  const expected=(await rpc(world,'GetCameras')).cameras.find(v=>v.camera.camera_id==='uat');
  assert.equal(expected.camera.mode,mode);
  if(!['fixed','free'].includes(mode))assert.equal(expected.camera.actor_uuid,actor.actor_uuid);
  else assert.equal(expected.camera_pose.x,actor.position[0]);
  assert.equal(expected.camera_pose.fov,50);
  if(['tracking','third_person'].includes(mode))assert.deepEqual(expected.camera.offset,[-3,4,0]);
  const native=await rendered(expected);
  const displayed=JSON.parse(await page.locator('#camera-values dd[data-field="位置與構圖"]').textContent());
  assert.deepEqual(displayed,expected.camera_pose);
  rows.push({actor_uuid:actor.actor_uuid,species:actor.species,mode,view:native,
   request_id:await page.locator('#camera-result').getAttribute('data-request-id')});
 }
 const after=(await rpc(world,'GetCameras')).cameras.filter(v=>v.camera.camera_id!=='uat').map(v=>v.camera);
 assert.deepEqual(after,before);
 await page.selectOption('#camera-mode','tracking');
 await page.selectOption('#camera-actor',world.actors.find(a=>a.species==='human_r').actor_uuid);await page.click('#apply-camera');
 await page.waitForFunction(()=>!document.querySelector('#apply-camera').disabled);
 return rows;
}
