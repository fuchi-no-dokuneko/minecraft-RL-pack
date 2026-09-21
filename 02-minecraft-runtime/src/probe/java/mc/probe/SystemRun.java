package mc.probe;

import mc.runtime.*;
import mc.contracts.*;
import net.fabricmc.fabric.api.event.Event;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.util.Identifier;
import java.util.*;

public final class SystemRun {
    static int cycle;static boolean built,armed,frame,done;
    static long started,worldStart;
    static final List<Object> results=new ArrayList<>();
    public static void install() {
        var pre=Identifier.of("mc_redstone_probe","system_before");
        var post=Identifier.of("mc_redstone_probe","system_after");
        ServerTickEvents.START_SERVER_TICK.addPhaseOrdering(pre,Event.DEFAULT_PHASE);
        ServerTickEvents.END_SERVER_TICK.addPhaseOrdering(Event.DEFAULT_PHASE,post);
        ServerTickEvents.START_SERVER_TICK.register(pre,s->{
            frame=false;if(done||!RuntimeProbe.ready())return;
            var c=RuntimeMod.active;
            if(!built){SystemFixture.reset(c);SystemTrace.open(cycle);built=true;return;}
            if(!armed||!s.getTickManager().shouldTick())return;
            SystemInputs.apply(c,(int)c.clock.tick+1);frame=true;
        });
        ServerTickEvents.END_SERVER_TICK.register(post,s->{
            if(done||!built)return;var c=RuntimeMod.active;
            if(!armed) {
                if(!SystemControl.ready(c))return;
                var light=s.getOverworld().getChunkManager().getLightingProvider();
                if(LightingWork.of(light).pending(light))return;
                SystemTrace.row(c);started=System.nanoTime();worldStart=s.getOverworld().getTime();armed=true;
                if(cycle==0){c.clock.mode="PLAY";s.getTickManager().setFrozen(false);}
                else {
                    sprint(c);
                }
                return;
            }
            if(!frame)return;
            if(s.getOverworld().getTime()-worldStart!=c.clock.tick)throw new IllegalStateException("SYSTEM_TICK_MISMATCH");
            SystemTrace.row(c);if(c.clock.tick!=1000){if(cycle==2&&c.clock.pending==null)sprint(c);return;}
            c.clock.mode="FROZEN";s.getTickManager().setFrozen(true);
            results.add(Map.of("cycle",cycle,"mode",cycle==0?"PLAY":"SPRINT","step_ticks",cycle==2?250:1000,"ticks",1000,"seconds",(System.nanoTime()-started)/1e9));
            built=false;armed=false;cycle++;
            if(cycle==3){done=true;Trace.write("system-result.json",Trace.gson.toJson(results),false);}
        });
    }
    static void sprint(Core c) {
        c.clock.accelerated=true;c.clock.step(WorldPacket.newBuilder().setOperation("Step").setBodyJson("{\"args\":{}}")
            .setIdentity(Identity.newBuilder().setRequestId(UUID.randomUUID().toString())).build(),cycle==2?250:1000);
    }
}
