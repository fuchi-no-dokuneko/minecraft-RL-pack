import {facts,section} from './details';
import type {ResourceSample} from './monitor-types';
import {chart} from './metric-chart';
section('resource-panel','系統資源',`<p id="resource-status">尚未量測</p><dl id="resource-values"></dl>
<canvas id="cpu-chart" class="metric-chart" width="600" height="160"></canvas>`);
const history:ResourceSample[]=[];
const gib=(value:number|undefined|null)=>value==null?'未提供':`${(value/1073741824).toFixed(3)} GiB`;
export function resources(sample:ResourceSample,world:string){
 if(history.at(-1)?.sampled_at_unix_ms!==sample.sampled_at_unix_ms)history.push(sample);
 if(history.length>60)history.shift();
 const row=sample.worlds.find(w=>w.world_uuid===world),panel=document.querySelector<HTMLElement>('#resource-panel')!;
 panel.dataset.sample=String(sample.sampled_at_unix_ms);panel.dataset.world=world;
 panel.dataset.episode=row?.episode_id??'';panel.dataset.tick=String(row?.tick??'');
 document.querySelector('#resource-status')!.textContent=`量測 ${new Date(sample.sampled_at_unix_ms).toLocaleTimeString()} · 回合 ${row?.episode_id??'未提供'} · tick ${row?.tick??'未提供'}`;
 facts('#resource-values',{'主機 CPU':sample.cpu_percent==null?'暖機中':`${sample.cpu_percent.toFixed(1)}%`,
 '主機 RAM':`${gib(sample.ram_used_bytes)} / ${gib(sample.ram_total_bytes)}`,
 'Swap 使用':gib(sample.swap_used_bytes),'Swap 累積寫入':gib(sample.swap_written_bytes),
 '世界 JVM':row?.running?`PID ${row.pid}`:'未運行或非此主機',
 'JVM RSS':gib(row?.rss_bytes),'JVM CPU（單核心100%）':row?.cpu_percent==null?'暖機中':`${row.cpu_percent.toFixed(1)}%`,
 '觀察端 GPU':sample.gpu.status,'GPU 共享駐留記憶體':gib(sample.gpu.resident_bytes),
 'GPU 引擎使用率':sample.gpu.engine_percent});
 chart('#cpu-chart',history.map(s=>s.cpu_percent),'主機 CPU % · 最近 60 次量測');
}
