package mc.runtime;

import com.google.gson.*;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.Event;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.util.Identifier;
import java.nio.file.*;
import java.util.UUID;

public final class ScheduleResetProbe implements ModInitializer {
    int phase,rounds;long target;String baseline;JsonObject resumed;
    void write(String name,JsonObject value) throws Exception {Files.writeString(Path.of(name),value.toString());}
    void advance(Core c) {
        target=c.clock.tick+600;c.clock.accelerated=true;
        c.clock.step(mc.contracts.WorldPacket.newBuilder().setOperation("Step").setBodyJson("{\"args\":{}}")
            .setIdentity(mc.contracts.Identity.newBuilder().setRequestId(UUID.randomUUID().toString())).build(),600);
    }
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.reset_schedules"))return;
        var post=Identifier.of("mc_redstone_probe","reset_schedules_after");
        ServerTickEvents.END_SERVER_TICK.addPhaseOrdering(Event.DEFAULT_PHASE,post);
        ServerTickEvents.END_SERVER_TICK.register(post,s->{
            if(phase==2||!mc.probe.RuntimeProbe.ready())return;var c=RuntimeMod.active;
            try {
                if(phase==0) {
                    if(Boolean.getBoolean("mc.probe.reset_schedules.resume")) {
                        ScheduleResetFixture.check(c.loadKind.equals("CLEAN_RELOAD"),"NOT_CLEAN_RELOAD");
                        resumed=ScheduleResetChecks.resumed(c);
                        baseline=JsonParser.parseString(Files.readString(Path.of("reset_schedules-dirty.json")))
                            .getAsJsonObject().get("baseline").getAsString();
                    } else baseline=ScheduleResetFixture.prepare(c);
                    phase=1;advance(c);return;
                }
                if(c.clock.tick<target)return;
                if(!ScheduleResetFixture.unloaded(c)) {
                    ScheduleResetFixture.check(++rounds<4,"UNLOAD_TIMEOUT");advance(c);return;
                }
                var result=Events.fields("baseline",baseline,"world_uuid",c.worldId,"episode_id",c.episode,"tick",c.clock.tick);
                if(resumed!=null)result.add("resumed_queues",resumed);
                if(Boolean.getBoolean("mc.probe.reset_schedules.save")){ScheduleResetChecks.save(c);write("reset_schedules-dirty.json",result);}
                else {result.add("checks",ScheduleResetFixture.verify(c,baseline));result.addProperty("status","PASS");write("reset_schedules-result.json",result);}
                phase=2;
            } catch(Exception e) {
                e.printStackTrace();
                phase=2;try{write("reset_schedules-result.json",Events.fields("status","FAIL","error",e.toString()));}
                catch(Exception fatal){throw new IllegalStateException(fatal);}
            }
        });
    }
}
