import type { MapData,Layer } from './types';
import {colors,cells} from './map-layers';
export function draw(canvas:HTMLCanvasElement,data:MapData,layer:Layer){
 const c=canvas.getContext('2d')!,w=canvas.width,h=canvas.height,m=w*.05;
 const ux=Math.min(w-2*m,h-3*m)/32,uy=ux;
 c.clearRect(0,0,w,h);c.fillStyle='#fbfbf7';c.fillRect(0,0,w,h);
 for(const tile of data.tiles){
  c.fillStyle=tile.surface_y<=64?'#e3e3dc':tile.top_block.block_id.includes('planks')?'#b89562':'#727b83';
  c.fillRect(m+(tile.x+16)*ux,m+(tile.z+16)*uy,ux,uy);
 }
 for(const [key,kinds] of cells(data.state,layer)){
  const [x,z]=key.split(',').map(Number);if(x< -16||x>=16||z< -16||z>=16)continue;
  const sorted=[...kinds].sort();sorted.forEach((s,i)=>{
   c.fillStyle=colors[s]??'#444';c.fillRect(m+(x+16)*ux+i*ux/sorted.length,m+(z+16)*uy,ux/sorted.length,uy);
  });
 }
 c.lineWidth=w/2048;c.strokeStyle='#b9bcb9';
 for(let i=0;i<=32;i++){
  c.beginPath();c.moveTo(m+i*ux,m);c.lineTo(m+i*ux,m+32*uy);c.stroke();
  c.beginPath();c.moveTo(m,m+i*uy);c.lineTo(m+32*ux,m+i*uy);c.stroke();
 }
 c.font=`${w*.014}px sans-serif`;c.fillStyle='#182026';
 c.fillText(`tick ${data.tick} · ${layer} · X 東 / Z 南 · 每格 1 方塊`,m,m*.65);
 for(let i=0;i<=32;i+=8){c.fillText(String(i-16),m+i*ux,m+32*uy+m*.4);c.fillText(String(i-16),m*.15,m+i*uy);}
 Object.entries(colors).forEach(([s,color],i)=>{
  const x=m+(i%3)*(w-2*m)/3,y=h-m*.8+Math.floor(i/3)*m*.45;
  c.fillStyle=color;c.fillRect(x,y-w*.012,w*.014,w*.014);c.fillStyle='#182026';c.fillText(s,x+w*.02,y);
 });
 canvas.dataset.snapshotId=data.snapshot_id;canvas.dataset.tick=String(data.tick);
}
