package mc.probe;

import mc.runtime.*;
import mc.contracts.*;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.Event;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.util.Identifier;
import java.util.*;

public final class AutomationProbe implements ModInitializer {
    static int phase;static Map<String,Object> before;
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.automation"))return;
        var post=Identifier.of("mc_redstone_probe","automation_after");
        ServerTickEvents.END_SERVER_TICK.addPhaseOrdering(Event.DEFAULT_PHASE,post);
        ServerTickEvents.END_SERVER_TICK.register(post,s->{
            if(phase==3||!RuntimeProbe.ready())return;var c=RuntimeMod.active;
            if(Boolean.getBoolean("mc.probe.automation.resume")){AutomationReload.tick(c);return;}
            if(phase==0) {
                AutomationFixture.load(c);phase=1;return;
            }
            if(phase==1) {
                var world=AutomationFixture.world;
                if(!world.shouldTickBlocksInChunk(0L)||!world.isChunkLoaded(0L)
                    ||!world.getChunk(0,0).getLevelType().isAfter(net.minecraft.server.world.ChunkLevelType.BLOCK_TICKING))return;
                AutomationFixture.create(c);
                before=AutomationTrace.state();phase=2;
                c.clock.accelerated=true;c.clock.step(WorldPacket.newBuilder().setOperation("Step").setBodyJson("{\"args\":{}}")
                    .setIdentity(Identity.newBuilder().setRequestId(UUID.randomUUID().toString())).build(),10);return;
            }
            if(c.clock.tick!=10)return;
            var dirty=AutomationTrace.state();
            if(AutomationReload.save(c,before,dirty)){phase=3;return;}
            Reset.apply(c,new com.google.gson.JsonObject());
            var after=AutomationTrace.state();phase=3;
            Trace.write("automation-result.json",Trace.gson.toJson(Map.of("status",before.equals(after)?"PASS":"FAIL",
                "before",before,"dirty",dirty,"after",after,"tick",c.clock.tick,"world_uuid",c.worldId,"episode_id",c.episode)),false);
        });
    }
}
