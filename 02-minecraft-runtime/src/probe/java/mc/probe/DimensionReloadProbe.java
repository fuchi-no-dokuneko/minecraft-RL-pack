package mc.probe;

import mc.runtime.*;
import com.google.gson.*;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.Event;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.util.Identifier;
import java.nio.file.*;
import java.util.*;

public final class DimensionReloadProbe implements ModInitializer {
    int phase;JsonObject before;Object restored;
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.dimension_reload"))return;
        var post=Identifier.of("mc_redstone_probe","dimension_reload_after");
        ServerTickEvents.END_SERVER_TICK.addPhaseOrdering(Event.DEFAULT_PHASE,post);
        ServerTickEvents.END_SERVER_TICK.register(post,s->{
            if(phase==3||!RuntimeProbe.ready())return;var c=RuntimeMod.active;
            try {
                if(Boolean.getBoolean("mc.probe.dimension_reload.resume")) {
                    if(phase==0) {
                        before=JsonParser.parseString(Files.readString(Path.of("dimension_reload-dirty.json"))).getAsJsonObject();
                        restored=DimensionReloadFixture.state(c);
                        if(!c.loadKind.equals("CLEAN_RELOAD")||!before.equals(Trace.gson.toJsonTree(restored)))
                            throw new IllegalStateException("RESTORED_STATE_MISMATCH");
                        c.clock.accelerated=true;c.clock.step(mc.contracts.WorldPacket.newBuilder().setOperation("Step")
                            .setBodyJson("{\"args\":{}}").setIdentity(mc.contracts.Identity.newBuilder().setRequestId(UUID.randomUUID().toString())).build(),9);
                        phase=2;return;
                    }
                    if(c.clock.tick!=10)return;
                    DimensionReloadResult.write(c,before,restored);phase=3;return;
                }
                if(phase==0){PotionDimensionsFixture.load(c);phase=1;return;}
                if(phase==1) {
                    var w=PotionDimensionsFixture.nether;
                    if(!w.shouldTickBlocksInChunk(0L)||!w.getChunk(0,0).getLevelType()
                        .isAfter(net.minecraft.server.world.ChunkLevelType.BLOCK_TICKING))return;
                    DimensionReloadFixture.create(c);phase=2;return;
                }
                if(c.clock.tick!=1)return;
                if(Trace.gson.toJsonTree(DimensionReloadFixture.state(c)).getAsJsonObject().getAsJsonArray("potions").isEmpty())return;
                Trace.write("dimension_reload-dirty.json",Trace.gson.toJson(DimensionReloadFixture.state(c)),false);phase=3;
            }catch(Exception e){phase=3;Trace.write("dimension_reload-result.json",Trace.gson.toJson(
                Events.fields("status","FAIL","error",e.toString(),"before",before,"restored",restored)),false);}
        });
    }
}
