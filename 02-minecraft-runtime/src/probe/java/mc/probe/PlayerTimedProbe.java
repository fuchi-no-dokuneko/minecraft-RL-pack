package mc.probe;

import mc.runtime.*;
import mc.contracts.*;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.Event;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.util.Identifier;
import java.util.*;

public final class PlayerTimedProbe implements ModInitializer {
    int cycle;boolean built,armed,frame,done;final List<Object> results=new ArrayList<>();
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.player_timed"))return;
        Trace.write("player_timed-trace.jsonl","",false);
        var pre=Identifier.of("mc_redstone_probe","player_timed_before");var post=Identifier.of("mc_redstone_probe","player_timed_after");
        ServerTickEvents.START_SERVER_TICK.addPhaseOrdering(pre,Event.DEFAULT_PHASE);
        ServerTickEvents.END_SERVER_TICK.addPhaseOrdering(Event.DEFAULT_PHASE,post);
        ServerTickEvents.START_SERVER_TICK.register(pre,s->{try {
            frame=false;if(done||!RuntimeProbe.ready())return;var c=RuntimeMod.active;
            if(!built){PlayerTimedFixture.reset(c,cycle);built=true;return;}
            if(armed&&s.getTickManager().shouldTick()){PlayerTimedFixture.input((int)c.clock.tick+1);frame=true;}
        }catch(Exception e){finish(e);}});
        ServerTickEvents.END_SERVER_TICK.register(post,s->{try {
            if(done||!built)return;var c=RuntimeMod.active;
            if(!armed) {
                var light=s.getOverworld().getChunkManager().getLightingProvider();if(LightingWork.of(light).pending(light))return;
                PlayerTimedTrace.check(c,cycle);armed=true;c.clock.accelerated=cycle<4;
                c.clock.step(WorldPacket.newBuilder().setOperation("Step").setBodyJson("{\"args\":{}}")
                    .setIdentity(Identity.newBuilder().setRequestId(UUID.randomUUID().toString())).build(),50);return;
            }
            if(!frame)return;PlayerTimedTrace.check(c,cycle);
            if(c.clock.tick!=50)return;
            results.add(Events.fields("case",PlayerTimedFixture.kind,"accelerated",cycle<4,"ticks",50));
            built=armed=false;if(++cycle==8)finish(null);
        }catch(Exception e){finish(e);}});
    }
    void finish(Exception e) {
        done=true;Trace.write("player_timed-result.json",Trace.gson.toJson(Map.of("status",e==null?"PASS":"FAIL",
            "error",e==null?"":e.toString(),"cases",results)),false);
    }
}
