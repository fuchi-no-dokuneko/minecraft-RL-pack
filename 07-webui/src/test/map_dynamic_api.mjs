import fs from 'node:fs';
import assert from 'node:assert/strict';
export function connect(page,fixture){
 const records=[];let world=fixture.world;
 return {async call(operation,args={}){
  const request={world_uuid:world.world_uuid,incarnation:world.incarnation,episode_id:world.episode_id,
   request_id:crypto.randomUUID(),env_session_id:fixture.env,args};
  let response=await page.request.post(`https://127.0.0.1:8443/api/worlds/${world.world_uuid}/${operation}`,{data:request});
  let result=await response.json();const end=Date.now()+30000;
  while(result.code==='RUNNING'&&Date.now()<end){
   await new Promise(r=>setTimeout(r,50));
   const status=await (await page.request.get(`https://127.0.0.1:8443/api/operations/${world.world_uuid}/${request.request_id}`)).json();
   if(status.status==='COMPLETED')result=status.result;
  }
  records.push({operation,request,result});fs.writeFileSync('fan-out/map-dynamic-api.json',JSON.stringify(records));
  assert.equal(result.code,'OK');if(result.observation)world={...world,...result.observation};return result;
 },async step(n,dx){
  const frames=fixture.leases.map(v=>({...v}));frames[0].move={world_dx:dx,world_dz:0};
  return this.call('Step',{expected_tick:world.tick,n_ticks:n,actions:frames});
 }};
}
