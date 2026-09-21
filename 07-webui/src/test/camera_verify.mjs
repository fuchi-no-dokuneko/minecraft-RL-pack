import fs from 'node:fs';
import {assert} from './monitor_probe.mjs';
const keys=['x','y','z','yaw','pitch','fov'];
export async function rendered(expected){
 const deadline=Date.now()+15000;let native;
 while(Date.now()<deadline){
  try{native=JSON.parse(fs.readFileSync('06-camera-runtime/data/uat/view.json','utf8'));}catch{}
  if(native?.available&&native.rendered_ns&&
   ['world_uuid','episode_id','tick'].every(k=>native[k]===expected[k])&&
   native.camera.mode===expected.camera.mode&&native.camera.actor_uuid===expected.camera.actor_uuid&&
   keys.every(k=>Math.abs(native.rendered_pose?.[k]-expected.camera_pose[k])<1e-4))return native;
  await new Promise(resolve=>setTimeout(resolve,100));
 }
 assert.fail(JSON.stringify({expected,actual:native}));
}
