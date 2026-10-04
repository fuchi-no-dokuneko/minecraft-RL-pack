import type {World} from './types';
export interface Region {dimension_id:string;xmin:number;ymin:number;zmin:number;xmax:number;ymax:number;zmax:number;}
export function region(world:World):Region{
 const config=world.effective_config as {score_region?:Region}|undefined;
 return config?.score_region??{dimension_id:'minecraft:overworld',xmin:-16,ymin:64,zmin:-16,xmax:16,ymax:96,zmax:16};
}
export function resolution(world:World):[number,number]{
 const config=world.effective_config as {map_width?:number;map_height?:number}|undefined;
 return [config?.map_width??2048,config?.map_height??2048];
}
