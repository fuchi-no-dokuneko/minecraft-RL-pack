package mc.probe;

import mc.runtime.*;
import mc.contracts.*;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.Event;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.util.Identifier;
import java.util.*;

public final class MonsterProbe implements ModInitializer {
    int index;boolean reference,built,armed,frame,done;
    final List<Object> results=new ArrayList<>();
    final List<com.google.gson.JsonObject> expected=new ArrayList<>();
    final List<Object> differences=new ArrayList<>();
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.monster"))return;
        var phase=Identifier.of("mc_redstone_probe","monster_after");
        ServerTickEvents.START_SERVER_TICK.addPhaseOrdering(Event.DEFAULT_PHASE,phase);
        ServerTickEvents.END_SERVER_TICK.addPhaseOrdering(Event.DEFAULT_PHASE,phase);
        ServerTickEvents.START_SERVER_TICK.register(phase,s->{
            frame=false;if(done||!RuntimeProbe.ready())return;var c=RuntimeMod.active;
            if(!built){MonsterFixture.setup(c,index,reference);built=true;return;}
            if(armed&&s.getTickManager().shouldTick()) {
                MonsterInputs.apply(c,index,(int)c.clock.tick);frame=true;
            }
        });
        ServerTickEvents.END_SERVER_TICK.register(phase,s->{
            if(done||!built)return;var c=RuntimeMod.active;
            if(!armed) {
                armed=true;c.clock.accelerated=true;
                c.clock.step(WorldPacket.newBuilder().setOperation("Step").setBodyJson("{\"args\":{}}")
                    .setIdentity(Identity.newBuilder().setRequestId(UUID.randomUUID().toString())).build(),100);return;
            }
            if(!frame)return;var state=MonsterState.read(c);
            Trace.write("monster-"+index+"-"+reference+".jsonl",state+"\n",c.clock.tick!=1);
            if(!reference)expected.add(state);
            else if(!expected.get((int)c.clock.tick-1).equals(state))differences.add(Events.fields(
                "tick",c.clock.tick,"actor",expected.get((int)c.clock.tick-1),"reference",state));
            if(c.clock.tick!=100)return;
            built=armed=false;
            if(!reference){reference=true;return;}
            results.add(Events.fields("species",MonsterFixture.kinds[index/2],"case",index%2==0?"movement_equipment_effects":"attack",
                "differences",differences));differences.clear();expected.clear();reference=false;
            if(++index==8){done=true;Trace.write("monster-result.json",Trace.gson.toJson(results),false);}
        });
    }
}
