export function object(value:unknown):Record<string,unknown>{
 return value&&typeof value==='object'?value as Record<string,unknown>:{};
}
export function facts(id:string,values:Record<string,unknown>){
 const host=document.querySelector<HTMLElement>(id)!;host.replaceChildren();
 for(const [key,value] of Object.entries(values)){
  const term=document.createElement('dt'),detail=document.createElement('dd');
  term.textContent=key;detail.textContent=value===undefined?'未提供':typeof value==='object'?JSON.stringify(value):String(value);
  detail.dataset.field=key;host.append(term,detail);
 }
}
export function section(id:string,title:string,body:string){
 const host=document.createElement('section');host.id=id;host.className='panel';
 host.innerHTML=`<h2>${title}</h2>${body}`;document.querySelector('#panels')!.append(host);
}
export function choices(select:HTMLSelectElement,items:[string,string][]){
 if(Array.from(select.options,o=>o.value).join()===items.map(i=>i[0]).join())return;
 const old=select.value;select.replaceChildren(...items.map(([id,label])=>new Option(label,id)));
 if(items.some(([id])=>id===old))select.value=old;
}
