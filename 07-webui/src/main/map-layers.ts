import type { World,Layer } from './types';
import palette from '../../config/content-config/map-colors.json';
import {region} from './map-region';
export const colors:Record<string,string>=palette;
export function cells(world:World,layer:Layer){
 const out=new Map<string,Set<string>>();
 const r=region(world);
 function add(p:number[],species:string){const key=p.join(',');const set=out.get(key)??new Set<string>();set.add(species);out.set(key,set);}
 if(layer==='positions')for(const a of world.actors??[]){
  const [x,y,z]=a.position;
  if(a.life_state==='ALIVE'&&a.dimension_id===r.dimension_id&&y>=r.ymin&&y<r.ymax&&x>=r.xmin&&x<r.xmax&&z>=r.zmin&&z<r.zmax)
   add([Math.floor(a.position[0]),Math.floor(a.position[2])],a.species);
 }else for(const [species,score] of Object.entries(world.occupancy??{})){
  for(const p of layer==='current'?score.current_cells:score.visited_cells)add(p,species);
 }
 return out;
}
export function scores(world:World){
 return Object.entries(world.occupancy??{}).sort().map(([s,v])=>
  `${s}: 當前 ${v.current_count}/${v.denominator} (${v.current_score.toFixed(4)}) · 歷史 ${v.visited_count}/${v.denominator} (${v.visited_score.toFixed(4)})`).join('\n');
}
