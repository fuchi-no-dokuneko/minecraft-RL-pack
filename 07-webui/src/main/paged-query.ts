import type {World} from './types';
import {call} from './api';
import {damageView} from './damage-view';
export class PagedQuery {
 private serial=0;
 private page:{op:string;args:Record<string,unknown>}|undefined;
 private result=document.querySelector('#query-result')!;
 private next=document.querySelector<HTMLButtonElement>('#next-query')!;
 constructor(private world:()=>World){
  this.next.onclick=()=>{if(this.page)void this.run(this.page.op,this.page.args);};
 }
 clear(){this.serial++;this.page=undefined;this.result.textContent='尚未查詢';this.next.disabled=true;damageView(undefined);}
 async run(op:string,args:Record<string,unknown>={}){
  const token=++this.serial;this.page=undefined;this.next.disabled=true;damageView(undefined);
  try{
   const result=await call(this.world(),op,args);if(token!==this.serial)return;
   this.result.textContent=JSON.stringify(result,null,2);
   if(op==='GetDamageLedger')damageView(result,this.world());
   this.page=result.next_cursor!=null?{op,args:{...args,[op==='GetDamageLedger'?'after':'cursor']:result.next_cursor,...(result.snapshot_id?{snapshot_id:result.snapshot_id}:{})}}:undefined;
   this.next.disabled=!this.page;
  }catch(error){if(token===this.serial)this.result.textContent=String(error);}
 }
}
