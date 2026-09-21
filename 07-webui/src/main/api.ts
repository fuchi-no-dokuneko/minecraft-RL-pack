import type { World,MapData,Tile } from './types';
import type { Identity } from '../../../01-contracts-sdk/.local-tool-app/generated-typescript/mcwire/world';
export async function call(world:World,operation:string,args:Record<string,unknown>={},env_session_id?:string){
 const request_id=crypto.randomUUID();
 const identity:Omit<Identity,'command_seq'>={request_id,world_uuid:world.world_uuid,incarnation:world.incarnation,episode_id:world.episode_id};
 const response=await fetch(`/api/worlds/${world.world_uuid}/${operation}`,{method:'POST',headers:{'Content-Type':'application/json'},
  body:JSON.stringify({...identity,args,env_session_id})});
 let result=await response.json();const deadline=Date.now()+30000;
 while(result.code==='RUNNING'&&Date.now()<deadline){
  await new Promise(resolve=>setTimeout(resolve,100));
  const status=await (await fetch(`/api/operations/${world.world_uuid}/${request_id}`)).json();
  if(status.status==='COMPLETED')result=status.result;
  if(status.status==='OUTCOME_UNKNOWN')throw Error(status.status);
 }
 if(result.code!=='OK')throw Error(result.code??String(response.status));return result;
}
export async function mapSnapshot(world:World):Promise<MapData>{
 let page=await call(world,'GetRegionSnapshot',{fields:['terrain','module_state'],required_fields:['terrain']});
 const key={world_uuid:page.world_uuid,episode_id:page.episode_id,tick:page.tick,snapshot_id:page.snapshot_id};
 const tiles:Tile[]=[];let state:World|undefined;
 for(;;){
  if(page.snapshot_id!==key.snapshot_id||page.tick!==key.tick)throw Error('SNAPSHOT_MISMATCH');
  for(const row of page.records){if(row.kind==='terrain')tiles.push(row);if(row.kind==='module_state')state=row.state;}
  if(page.next_cursor===null)break;
  page=await call(world,'GetRegionSnapshot',{snapshot_id:key.snapshot_id,cursor:page.next_cursor});
 }
 if(!state||state.tick!==key.tick)throw Error('OBSERVATION_UNAVAILABLE');return {...key,tiles,state};
}
