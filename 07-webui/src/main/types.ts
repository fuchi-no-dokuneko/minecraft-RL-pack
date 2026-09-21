import type { Identity } from '../../../01-contracts-sdk/.local-tool-app/generated-typescript/mcwire/world';
export interface Actor {actor_uuid:string;species:string;position:number[];life_state:string;[key:string]:unknown;}
export interface Occupancy {current_cells:number[][];visited_cells:number[][];current_count:number;visited_count:number;current_score:number;visited_score:number;denominator:number;}
export interface World extends Pick<Identity,'world_uuid'|'incarnation'|'episode_id'> {tick:number;ready:boolean;connected:boolean;actors:Actor[];visited_cells:number[][];coverage:Record<string,string>;occupancy:Record<string,Occupancy>;actor_controllers?:Record<string,string>;environment_controller?:string|null;[key:string]:unknown;}
export interface Tile {kind:'terrain';x:number;z:number;surface_y:number;top_block:{block_id:string};}
export interface MapData {world_uuid:string;episode_id:string;tick:number;snapshot_id:string;tiles:Tile[];state:World;}
export type Layer='positions'|'current'|'visited';
