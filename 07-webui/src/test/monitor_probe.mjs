import https from 'node:https';
import fs from 'node:fs';
import assert from 'node:assert/strict';
export {assert};
export const evidence={worlds:[],queries:[],events:[]};
export function save(){fs.writeFileSync('fan-out/monitor-uat.json',JSON.stringify(evidence,null,2));}
export async function api(path,body){
 return new Promise((resolve,reject)=>{
  const request=https.request(`https://127.0.0.1:8443${path}`,{method:body?'POST':'GET',rejectUnauthorized:false,family:4,headers:{'Content-Type':'application/json'}},response=>{
   let data='';response.on('data',chunk=>data+=chunk);response.on('end',()=>{try{resolve(JSON.parse(data));}catch(error){reject(error);}});
  });request.on('error',reject);request.setTimeout(12000,()=>request.destroy(Error('HTTP_TIMEOUT')));
  request.end(body?JSON.stringify(body):undefined);
 });
}
export async function worlds(){return (await api('/api/worlds')).worlds;}
export async function rpc(world,operation,args={},env_session_id){
 const result=await api(`/api/worlds/${world.world_uuid}/${operation}`,{request_id:crypto.randomUUID(),world_uuid:world.world_uuid,
  incarnation:world.incarnation,episode_id:world.episode_id,args,env_session_id});
 assert.equal(result.code,'OK',JSON.stringify(result));if(result.observation)Object.assign(world,result.observation);return result;
}
export async function query(page,button,field){
 await page.click(button);
 await page.waitForFunction(field=>{try{return field in JSON.parse(document.querySelector('#query-result').textContent);}catch{return false;}},field);
 const result=JSON.parse(await page.locator('#query-result').textContent());evidence.queries.push(result);return result;
}
export async function select(page,world){
 await page.selectOption('#world',world.world_uuid);await page.click('#refresh');
 await page.waitForFunction(id=>document.querySelector('#panels').dataset.world===id,world.world_uuid);
}
export async function field(page,name){return page.locator(`#actor-values dd[data-field="${name}"]`).textContent();}
