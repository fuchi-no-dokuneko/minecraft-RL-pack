import assert from 'node:assert/strict';
import {cells} from '../main/map-layers';
import {resolution} from '../main/map-region';
import type {World} from '../main/types';
const actor=(dimension_id:string,position:number[])=>({actor_uuid:dimension_id,species:'witch_r',life_state:'ALIVE',dimension_id,position});
const world={actors:[actor('minecraft:the_nether',[1,80,1]),actor('minecraft:overworld',[1,80,1]),
 actor('minecraft:overworld',[5,80,1]),actor('minecraft:overworld',[1,90,1])],effective_config:{
 score_region:{dimension_id:'minecraft:overworld',xmin:0,ymin:80,zmin:0,xmax:5,ymax:90,zmax:5},
 map_width:1024,map_height:2048},occupancy:{}} as unknown as World;
assert.deepEqual([...cells(world,'positions').keys()],['1,1']);
world.actors=[world.actors[0]];
assert.equal(cells(world,'positions').size,0);
assert.equal(cells(world,'current').size,0);
assert.deepEqual(resolution(world),[1024,2048]);
console.log('MAP_DIMENSION_REGION_RESOLUTION_PASS');
