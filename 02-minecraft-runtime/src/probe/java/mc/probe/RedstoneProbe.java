package mc.probe;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.Event;
import net.fabricmc.fabric.api.event.lifecycle.v1.*;
import net.minecraft.server.MinecraftServer;
import net.minecraft.util.Identifier;
import java.util.*;

public final class RedstoneProbe implements ModInitializer {
    static final String MODE=System.getProperty("mc.probe.mode","");
    static boolean built,armed,frame,done;
    static int tick,cycle;
    static long started,worldStart;
    static final List<Object> results=new ArrayList<>();
    public void onInitialize() {
        if(!Set.of("VANILLA","PLAY","SPRINT").contains(MODE))return;
        var phase=Identifier.of("mc_redstone_probe","after_runtime");
        ServerLifecycleEvents.SERVER_STARTED.register(s->{s.getTickManager().setFrozen(true);ProbeWorld.load(s.getOverworld());});
        ServerTickEvents.START_SERVER_TICK.addPhaseOrdering(Event.DEFAULT_PHASE,phase);
        ServerTickEvents.END_SERVER_TICK.addPhaseOrdering(Event.DEFAULT_PHASE,phase);
        ServerTickEvents.START_SERVER_TICK.register(phase,RedstoneProbe::before);
        ServerTickEvents.END_SERVER_TICK.register(phase,RedstoneProbe::after);
    }
    static boolean reference(){return MODE.equals("VANILLA");}
    static void before(MinecraftServer s) {
        frame=false;if(done)return;
        var w=s.getOverworld();
        if(!ProbeWorld.ready(w)||!reference()&&!RuntimeProbe.ready())return;
        if(!built) {
            if(!reference())RuntimeProbe.reset();
            ProbeWorld.build(w);built=true;tick=0;
            Trace.file="trace-"+cycle+".jsonl";Trace.write(Trace.file,"",false);Trace.events.clear();Trace.row(w,0);return;
        }
        if(!armed)return;
        if(!s.getTickManager().shouldTick())return;
        tick++;frame=true;Circuits.input(w,tick);
    }
    static void after(MinecraftServer s) {
        if(built&&!armed&&!done) {
            started=System.nanoTime();worldStart=s.getOverworld().getTime();armed=true;Trace.recording=true;
            if(reference())s.getTickManager().setFrozen(false);else RuntimeProbe.start(MODE);
            return;
        }
        if(!frame)return;
        if(s.getOverworld().getTime()-worldStart!=tick||!reference()&&RuntimeProbe.tick()!=tick)
            throw new IllegalStateException("PROBE_TICK_MISMATCH");
        Trace.row(s.getOverworld(),tick);
        if(tick!=100)return;
        Trace.recording=false;s.getTickManager().setFrozen(true);if(!reference())RuntimeProbe.pause();
        results.add(Map.of("cycle",cycle,"ticks",tick,"seconds",(System.nanoTime()-started)/1e9));
        cycle++;built=false;armed=false;
        if(cycle==3){done=true;Trace.write("result.json",Trace.gson.toJson(Map.of("mode",MODE,"cycles",results)),false);}
    }
}
