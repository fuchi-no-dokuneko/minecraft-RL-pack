import type { World } from './main';
const colors:Record<string,string>={witch_r:'#7b32ad',skeleton_r:'#555',zombie_r:'#31863c',creeper_r:'#67a625',human_r:'#2057b7',human_s:'#db7922'};
export function draw(canvas:HTMLCanvasElement,world:World){
 const c=canvas.getContext('2d')!;const unit=canvas.width/32;
 c.clearRect(0,0,canvas.width,canvas.height);
 c.fillStyle='#dde8ee';
 for(const [x,z] of world.visited_cells??[])c.fillRect((x+16)*unit,(z+16)*unit,unit,unit);
 c.lineWidth=1;c.strokeStyle='#ccc';
 for(let i=0;i<=32;i++){c.beginPath();c.moveTo(i*unit,0);c.lineTo(i*unit,canvas.height);c.stroke();c.beginPath();c.moveTo(0,i*unit);c.lineTo(canvas.width,i*unit);c.stroke();}
 for(const a of world.actors??[]){
  if(a.life_state!=='ALIVE')continue;
  c.fillStyle=colors[a.species]??'#333';
  c.beginPath();c.arc((a.position[0]+16)*unit,(a.position[2]+16)*unit,unit*.3,0,Math.PI*2);c.fill();
 }
 c.font='28px sans-serif';c.fillStyle='#222';
 c.fillText(`tick ${world.tick} | XZ [-16,16) | 淺藍：歷史探索`,16,40);
 c.fillText('地形覆蓋尚未 COMPLETE；此圖未包含城堡輪廓',16,78);
}
