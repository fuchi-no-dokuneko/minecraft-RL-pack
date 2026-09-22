package mc.probe;

import mc.runtime.*;
import net.minecraft.server.network.ServerPlayerEntity;
import java.util.*;

final class PlayerTimedTrace {
    static com.google.gson.JsonObject state(Core c,ServerPlayerEntity p) {
        var row=PlayerInventoryState.read(c,p);var target=PlayerTimedFixture.targets.get(p);
        row.addProperty("target_health",target.getHealth());row.addProperty("using_item",p.isUsingItem());
        row.addProperty("remaining_use_ticks",p.getItemUseTimeLeft());
        row.addProperty("block",p.getWorld().getBlockState(p.getBlockPos().south()).toString());
        return row;
    }
    static void check(Core c,int index) {
        var states=new LinkedHashMap<String,Object>();
        for(var p:HungerFixture.players) {
            var a=c.actors.find(p);states.put(a==null?"vanilla":a.species,state(c,p));
        }
        var row=Events.fields("case",PlayerTimedFixture.kind,"mode",index<4?"SPRINT":"PLAY",
            "world_uuid",c.worldId,"episode_id",c.episode,"tick",c.clock.tick,"states",states);
        Trace.write("player_timed-trace.jsonl",row+"\n",true);
        if(!states.get("vanilla").equals(states.get("human_r"))||!states.get("vanilla").equals(states.get("human_s")))
            throw new IllegalStateException("PLAYER_TIMED_DIFFERENCE "+index+" tick "+c.clock.tick);
    }
}
