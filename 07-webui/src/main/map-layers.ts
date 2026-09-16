import type { World,Layer } from './types';
export const colors:Record<string,string>={witch_r:'#9b4ede',skeleton_r:'#54616d',zombie_r:'#24773b',creeper_r:'#84b72e',human_r:'#2057b7',human_s:'#dd7922'};
export function cells(world:World,layer:Layer){
 const out=new Map<string,Set<string>>();
 function add(p:number[],species:string){const key=p.join(',');const set=out.get(key)??new Set<string>();set.add(species);out.set(key,set);}
 if(layer==='positions')for(const a of world.actors??[]){
  if(a.life_state==='ALIVE'&&a.position[1]>=64&&a.position[1]<96)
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
