export function chart(id:string,values:(number|null)[],label:string){
 const canvas=document.querySelector<HTMLCanvasElement>(id)!;
 const context=canvas.getContext('2d')!,width=canvas.width,height=canvas.height;
 context.clearRect(0,0,width,height);context.fillStyle='#506070';context.font='14px system-ui';
 context.fillText(label,12,20);
 const finite=values.filter((v):v is number=>v!==null&&Number.isFinite(v));
 canvas.dataset.count=String(finite.length);
 if(!finite.length){context.fillText('尚無有效量測',12,55);return;}
 const min=Math.min(...finite),max=Math.max(...finite),span=max-min||Math.max(1,Math.abs(max)*.1);
 context.fillText(max.toPrecision(4),12,45);context.fillText(min.toPrecision(4),12,height-10);
 context.strokeStyle='#047c83';context.lineWidth=2;context.beginPath();let start=true;
 values.forEach((v,index)=>{
  if(v===null||!Number.isFinite(v)){start=true;return;}
  const x=80+index*(width-94)/Math.max(1,values.length-1),y=45+(max-v)*(height-65)/span;
  if(start)context.moveTo(x,y);else context.lineTo(x,y);start=false;
 });context.stroke();
 if(finite.length===1){context.fillStyle='#047c83';context.beginPath();context.arc(80,45,3,0,Math.PI*2);context.fill();}
}
