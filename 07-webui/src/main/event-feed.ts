import type {World} from './types';
interface EventRow {event_id:string;world_uuid:string;episode_id:string;tick:number;event_type:string;payload:unknown;}
const key='minecraft-event-cursor',box=document.querySelector<HTMLElement>('#events')!;
const status=document.querySelector<HTMLElement>('#event-status')!;
let rows:EventRow[]=[],world='',cursor=localStorage.getItem(key)??'0';
if(!/^\d+$/.test(cursor))cursor='0';
function render(){
 box.textContent=rows.filter(e=>e.world_uuid===world).slice(-100).reverse().map(e=>JSON.stringify(e)).join('\n');
 box.dataset.world=world;box.dataset.cursor=cursor;
}
export function selectEvents(id:string){world=id;render();}
export function startEvents(refresh:()=>void,replace:(worlds:World[])=>void){
 let source:EventSource;
 function unavailable(){status.textContent='事件連線中斷，正在接續';status.dataset.state='reconnecting';}
 function connect(){
 source?.close();source=new EventSource(`/api/events?cursor=${cursor}`);
 source.onopen=()=>{status.textContent='事件已連接';status.dataset.state='connected';};
 source.onerror=unavailable;
 source.onmessage=event=>{
  const value=JSON.parse(event.data);cursor=event.lastEventId;localStorage.setItem(key,cursor);
  if(value.event_type==='SNAPSHOT_REQUIRED'){
   rows=[];replace(value.worlds);status.dataset.snapshotCursor=cursor;
   status.textContent=`事件游標已更新；以世界快照接續 (${cursor})`;
  }else{
   if(!rows.some(row=>row.event_id===value.event_id))rows.push(value);
   if(rows.length>256)rows=rows.slice(-256);
   refresh();
  }
  render();
 };
 }
 window.addEventListener('offline',()=>{source?.close();unavailable();});
 window.addEventListener('online',connect);
 window.addEventListener('pagehide',()=>source.close(),{once:true});
 connect();
}
