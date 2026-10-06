import fs from 'node:fs';
import assert from 'node:assert/strict';
import {pixels} from './map_dynamic_pixels.mjs';
const palette=JSON.parse(fs.readFileSync('07-webui/config/content-config/map-colors.json'));
const order=a=>a.map(v=>v.join(',')).sort();
export async function check(page,api,label,tick){
 await page.click('#refresh');
 await page.waitForFunction(t=>Number(document.querySelector('#map').dataset.tick)===t,tick,{timeout:30000});
 const id=await page.locator('#map').getAttribute('data-snapshot-id');
 const score=await api.call('GetOccupancy',{snapshot_id:id});assert.equal(score.tick,tick);
 const w=score.species.witch_r,h=score.species.human_r;
 const current=label==='dead'?[[2,-13]]:[[label==='initial'?-5:-2,-13],[2,-13]];
 const visited=label==='initial'?[[-5,-13],[2,-13]]:[[-5,-13],[-4,-13],[-3,-13],[-2,-13],[2,-13]];
 assert.deepEqual(order(w.current_cells),order(current));assert.deepEqual(order(w.visited_cells),order(visited));
 assert.deepEqual(h.current_cells,[[2,-13]]);assert.deepEqual(h.visited_cells,[[2,-13]]);
 assert.equal(w.denominator,1024);assert.equal(w.current_score,current.length/1024);
 assert.equal(w.visited_score,visited.length/1024);
 const terrain=await api.call('GetRegionSnapshot',{snapshot_id:id,cursor:768,page_size:256});
 const tower=terrain.records.find(t=>t.kind==='terrain'&&t.x===12&&t.z===0);
 assert.equal(tower.top_block.block_id,'minecraft:stone_bricks');assert.equal(tower.surface_y,77);
 const text=await page.locator('#scores').textContent();
 assert.ok(text.includes(`witch_r: 當前 ${current.length}/1024 (${(current.length/1024).toFixed(4)}) · 歷史 ${visited.length}/1024`));
 const frames=[];
 for(const size of [2048,1024]){
  for(const layer of ['positions','current','visited']){
   const {png:uri,...frame}=await page.locator('#map').evaluate(pixels,{layer,label,palette,size});
   assert.equal(frame.tick,tick);assert.equal(frame.height,size);assert.equal(frame.score_text,text);
   const shown=await api.call('GetOccupancy',{snapshot_id:frame.snapshot_id});
   assert.equal(shown.tick,tick);assert.deepEqual(shown.species,score.species);
   fs.writeFileSync(`fan-out/map-dynamic-${label}-${layer}-${size}.png`,Buffer.from(uri.split(',')[1],'base64'));
   frames.push({layer,...frame});
  }
 }
 return {label,tick,snapshot_id:id,score,tower,frames};
}
