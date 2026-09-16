import {resources} from './resource-panel';
import {training} from './training-panel';
import type {ResourceSample,TrainingJob} from './monitor-types';
let world='',busy=false,latest:ResourceSample|undefined,jobs:TrainingJob[]=[];
export function selectPerformance(selected:string){
 world=selected;if(latest)resources(latest,world);training(jobs,world);
}
async function refresh(){
 if(busy)return;busy=true;
 try{
  const replies=await Promise.all([fetch('/api/resources'),fetch('/api/training')]);
  if(replies.some(r=>!r.ok))throw Error('監察接口不可用');
  const values=await Promise.all(replies.map(r=>r.json()));
  if(values[0].code)throw Error(values[0].code);
  latest=values[0];jobs=values[1].jobs;
  selectPerformance(world);
 }catch(error){document.querySelector('#resource-status')!.textContent=String(error);}
 finally{busy=false;}
}
setInterval(()=>void refresh(),2000);void refresh();
