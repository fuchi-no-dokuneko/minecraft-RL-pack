import {assert} from './monitor_probe.mjs';

async function facts(page,panel,expected){
 const actual={};
 for(const [name,value] of Object.entries(expected)){
  const text=await page.locator(`${panel} dd[data-field="${name}"]`).textContent();
  actual[name]=text;
  if(value!==undefined&&typeof value==='object')assert.deepEqual(JSON.parse(text),value,name);
  else assert.equal(text,value===undefined?'未提供':String(value),name);
 }
 return actual;
}
export async function worldFacts(page,w){
 const c=w.effective_config,d=w.day_cycle,counts={};
 w.actors.filter(a=>a.life_state==='ALIVE').forEach(a=>counts[a.species]=(counts[a.species]??0)+1);
 const world=await facts(page,'#world-values',{'狀態':w.ready?'READY':'初始化中','模式':w.mode,'日夜':d.phase,
  '階段 tick':d.phase_elapsed_ticks,'夜間階數':d.night_stage,'夜間每階增益':c.night_bonus,'存活物種':counts,
  '模組':w.modules,'世界生成率／分鐘':c.global_spawn_rate,'世界上限':c.world_cap,'區域生成':w.spawn});
 const economy=await facts(page,'#economy-values',{'傷害帳本':w.damage_ledger,'地面靈魂石':w.ground_souls,
  '共享儲物櫃':w.shared_storage,'交易':w.transactions,'飢餓啟用':c.hunger_enabled,'佔領與探索':w.occupancy});
 const actors=[];
 for(const a of w.actors){
  await page.selectOption('#actor',a.actor_uuid);
  actors.push(await facts(page,'#actor-values',{'角色身份':a.actor_uuid,'物種':a.species,'生命':a.health,
   '生命上限':a.max_health,'生命狀態':a.life_state,'控制來源':a.controller,'位置':a.position,'生命次數':a.life_index,
   '能力與資源':a.skills,'屬性分項':a.attributes,'巡邏':a.patrol,'食物':a.food,'疲勞':a.exhaustion,'背包':a.inventory}));
 }
 assert.equal(await page.locator('#panels').getAttribute('data-episode'),w.episode_id);
 assert.equal(Number(await page.locator('#panels').getAttribute('data-tick')),w.tick);
 return {world,economy,actors};
}
