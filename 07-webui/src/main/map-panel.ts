import type {World,MapData,Layer} from './types';
import {mapSnapshot} from './api';
import {draw} from './map';
import {scores} from './map-layers';
import {resolution} from './map-region';
const canvas=document.querySelector<HTMLCanvasElement>('#map')!;
const status=document.querySelector<HTMLElement>('#map-status')!;
const layers=document.querySelector<HTMLSelectElement>('#layer')!;
let data:MapData|undefined,selected='',pending=false,sequence=0,last=0;
function render(){if(data){draw(canvas,data,layers.value as Layer);document.querySelector('#scores')!.textContent=scores(data.state);}}
layers.onchange=render;
export async function updateMap(world:World,force=false){
 if(selected!==world.world_uuid){selected=world.world_uuid;sequence++;pending=false;data=undefined;last=0;canvas.getContext('2d')!.clearRect(0,0,canvas.width,canvas.height);}
 if(pending||!force&&Date.now()-last<3000)return;
 const generation=sequence;pending=true;if(!data)status.textContent='讀取地形與物種快照…';
 try{
  const result=await mapSnapshot(world);if(generation!==sequence)return;
  data=result;[canvas.width,canvas.height]=resolution(data.state);
  status.textContent=`世界 ${data.world_uuid} · 回合 ${data.episode_id} · tick ${data.tick}`;
  render();
 }catch(error){if(generation===sequence)status.textContent=`地圖尚未就緒：${error}`;}
 finally{if(generation===sequence){pending=false;last=Date.now();}}
}
document.querySelector('#download-map')!.addEventListener('click',()=>{
 if(!data)return;const a=document.createElement('a');a.href=canvas.toDataURL('image/png');a.download=`map-${data.world_uuid}-${data.tick}.png`;a.click();
});
