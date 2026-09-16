import {choices,facts,section} from './details';
import type {TrainingJob} from './monitor-types';
import {chart} from './metric-chart';
section('training-panel','訓練指標',`<p id="training-status">尚未收到訓練資料</p>
<label>任務 <select id="training-job"></select></label><dl id="training-values"></dl>
<canvas id="loss-chart" class="metric-chart" width="600" height="160"></canvas>
<canvas id="throughput-chart" class="metric-chart" width="600" height="160"></canvas>`);
const select=document.querySelector<HTMLSelectElement>('#training-job')!;
let jobs:TrainingJob[]=[],world='';
function render(){
 const job=jobs.find(j=>j.job_id===select.value),sample=job?.latest;
 const host=document.querySelector<HTMLElement>('#training-panel')!;
 host.dataset.job=sample?.job_id??'';host.dataset.sequence=String(sample?.sequence??'');
 const point=sample?.worlds.find(w=>w.world_uuid===world);
 document.querySelector('#training-status')!.textContent=sample?`${sample.status} · 回合 ${point?.episode_id} · tick ${point?.tick}`:'此世界尚無訓練資料';
 facts('#training-values',sample?{'任務':sample.job_id,'有效轉移':sample.transitions,'訓練秒數':sample.elapsed_seconds,
 '有效轉移／秒':sample.transitions_per_second,'成功次數':sample.successes,'Loss':sample.loss??'尚未更新'}:{});
 chart('#loss-chart',job?.samples.map(s=>s.loss)??[],'Loss · 最近 256 次回報');
 chart('#throughput-chart',job?.samples.map(s=>s.transitions_per_second)??[],'有效轉移／秒 · 最近 256 次回報');
}
export function training(all:TrainingJob[],selected:string){
 world=selected;jobs=all.filter(j=>j.latest.worlds.some(w=>w.world_uuid===world));
 choices(select,jobs.map(j=>[j.job_id,j.job_id]));render();
}
select.onchange=render;
