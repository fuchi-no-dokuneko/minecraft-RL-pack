import type {World} from './types';
import {facts,object,section} from './details';
import {updateActor} from './actor-panel';
import {updateSettings} from './settings';
import {selectPerformance} from './performance';
import {updateCamera} from './camera-panel';
section('world-panel','世界與模擬','<dl id="world-values"></dl>');
section('economy-panel','經濟與計分','<dl id="economy-values"></dl>');
export function updateMonitor(world:World){
 const cycle=object(world.day_cycle),config=object(world.effective_config);
 const counts:Record<string,number>={};
 world.actors.filter(a=>a.life_state==='ALIVE').forEach(a=>counts[a.species]=(counts[a.species]??0)+1);
 facts('#world-values',{'狀態':world.ready?'READY':'初始化中','模式':world.mode,'日夜':cycle.phase,
 '階段 tick':cycle.phase_elapsed_ticks,'夜間階數':cycle.night_stage,'夜間每階增益':config.night_bonus,'存活物種':counts,'模組':world.modules,
 '步進控制者':world.environment_controller===undefined?'未提供':world.environment_controller??'無有效環境會話',
 '世界生成率／分鐘':config.global_spawn_rate,'世界上限':config.world_cap,'區域生成':world.spawn});
 facts('#economy-values',{'傷害帳本':world.damage_ledger,'地面靈魂石':world.ground_souls,
 '共享儲物櫃':world.shared_storage,'交易':world.transactions,'飢餓啟用':config.hunger_enabled,
 '佔領與探索':world.occupancy});
 document.querySelector('#panels')!.setAttribute('data-world',world.world_uuid);
 document.querySelector('#panels')!.setAttribute('data-episode',world.episode_id);
 document.querySelector('#panels')!.setAttribute('data-tick',String(world.tick));
 updateActor(world);updateSettings(world);updateCamera(world);
 selectPerformance(world.world_uuid);
}
