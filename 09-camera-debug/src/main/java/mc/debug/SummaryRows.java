package mc.debug;

import java.util.*;
import com.google.gson.*;

final class SummaryRows {
    static String t(JsonElement o,String path){return Fields.text(o,path);}
    static List<String> read() {
        var lines=new ArrayList<String>();var w=DebugState.world;var a=DebugState.actor;
        if(w==null)return lines;
        lines.add("World "+t(w,"world_uuid"));
        lines.add("Episode "+t(w,"episode_id"));
        lines.add("Tick "+t(w,"tick")+" | "+t(w,"mode")+" | "+t(w,"day_cycle.phase"));
        lines.add("Night "+t(w,"day_cycle.night_index")+" stage "+t(w,"day_cycle.night_stage"));
        if(a!=null) {
            lines.add("TYPE "+t(a,"species")+" / "+t(a,"entity_type"));
            lines.add("Life "+t(a,"life_index")+" "+t(a,"life_state")+" HP "+t(a,"health")+"/"+t(a,"max_health"));
            lines.add("Position "+Fields.vector(a,"position"));lines.add("Velocity "+Fields.vector(a,"velocity"));
            lines.add("SOUL STONES "+t(a,"skills.soul_balance"));
            lines.add("Weapon "+t(a,"equipment.mainhand.item_id"));
            lines.add("Offhand "+t(a,"equipment.offhand.item_id"));
            lines.add("Controller "+t(a,"controller"));
            lines.add("Potions C/R/S "+t(a,"skills.potions.COMMAND")+" / "+t(a,"skills.potions.REVIVE")+" / "+t(a,"skills.potions.SUMMON"));
            lines.add("Refill "+t(a,"skills.next_refill_tick")+" | TNT ready "+t(a,"skills.tnt_ready_tick"));
            lines.add("Path "+t(a,"skills.path_status")+" | Patrol "+t(a,"patrol.state"));
            lines.add("Food "+t(a,"food")+" | Armor "+t(a,"attributes.armor.value"));
        }
        lines.add("CUMULATIVE REWARD "+t(DebugState.feed,"reward.cumulative"));
        lines.add("Last reward "+t(DebugState.feed,"reward.last.reward")+" @ tick "+t(DebugState.feed,"reward.last.tick"));
        lines.add("Reward scope: evaluated Steps");
        lines.add("Ground souls "+t(w,"ground_souls")+" | Castle "+t(w,"castle_blocks"));
        lines.add("Snapshot "+t(w,"snapshot_id"));
        return lines;
    }
}
