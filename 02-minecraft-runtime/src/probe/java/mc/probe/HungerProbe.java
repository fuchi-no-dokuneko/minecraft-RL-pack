package mc.probe;

import mc.runtime.*;
import mc.contracts.*;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.Event;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.util.Identifier;
import java.util.*;

public final class HungerProbe implements ModInitializer {
    static int cycle;static boolean built,armed,frame,done;
    static final List<Object> results=new ArrayList<>();
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.hunger"))return;
        Trace.write("hunger-trace.jsonl","",false);
        var pre=Identifier.of("mc_redstone_probe","hunger_before");var post=Identifier.of("mc_redstone_probe","hunger_after");
        ServerTickEvents.START_SERVER_TICK.addPhaseOrdering(pre,Event.DEFAULT_PHASE);
        ServerTickEvents.END_SERVER_TICK.addPhaseOrdering(Event.DEFAULT_PHASE,post);
        ServerTickEvents.START_SERVER_TICK.register(pre,s->{
            frame=false;if(done||!RuntimeProbe.ready())return;var c=RuntimeMod.active;
            if(!built){HungerFixture.reset(c,cycle);built=true;return;}
            if(!armed||!s.getTickManager().shouldTick())return;
            HungerFixture.input(cycle,(int)c.clock.tick+1);frame=true;
        });
        ServerTickEvents.END_SERVER_TICK.register(post,s->{
            if(done||!built)return;var c=RuntimeMod.active;
            if(!armed) {
                var light=s.getOverworld().getChunkManager().getLightingProvider();if(LightingWork.of(light).pending(light))return;
                HungerTrace.row(c,cycle);armed=true;c.clock.accelerated=true;
                c.clock.step(WorldPacket.newBuilder().setOperation("Step").setBodyJson("{\"args\":{}}")
                    .setIdentity(Identity.newBuilder().setRequestId(UUID.randomUUID().toString())).build(),HungerFixture.ticks[cycle]);return;
            }
            if(!frame)return;HungerTrace.row(c,cycle);
            if(c.clock.tick!=HungerFixture.ticks[cycle])return;
            results.add(Map.of("case",HungerFixture.names[cycle],"ticks",c.clock.tick,"final",HungerTrace.state(HungerFixture.reference)));
            built=false;armed=false;cycle++;
            if(cycle==HungerFixture.names.length){done=true;Trace.write("hunger-result.json",Trace.gson.toJson(Map.of("status","PASS","cases",results)),false);}
        });
    }
}
