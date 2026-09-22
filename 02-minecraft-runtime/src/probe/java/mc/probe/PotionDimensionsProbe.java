package mc.probe;

import mc.runtime.*;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.Event;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.util.Identifier;
import net.minecraft.server.world.ChunkLevelType;
import java.util.Map;

public final class PotionDimensionsProbe implements ModInitializer {
    static final String[] cases={"COMMAND","REVIVE","SUMMON","REVIVE_BLOCKED","SUMMON"};
    static int phase,index;static boolean passed=true;
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.potion_dimensions"))return;
        var after=Identifier.of("mc_redstone_probe","potion_dimensions_after");
        ServerTickEvents.END_SERVER_TICK.addPhaseOrdering(Event.DEFAULT_PHASE,after);
        ServerTickEvents.END_SERVER_TICK.register(after,s->{
            if(phase==3||!RuntimeProbe.ready())return;var c=RuntimeMod.active;
            try {
                if(phase==0){PotionDimensionsFixture.load(c);phase=1;return;}
                var w=PotionDimensionsFixture.nether;
                if(!w.isChunkLoaded(0L)||!w.shouldTickBlocksInChunk(0L)
                    ||!w.getChunk(0,0).getLevelType().isAfter(ChunkLevelType.BLOCK_TICKING))return;
                if(phase==1){PotionDimensionsFixture.start(c,cases[index]);phase=2;return;}
                if(c.clock.tick!=10)return;
                passed&=PotionDimensionsResult.record(c,cases[index]);index++;
                if(index<cases.length){phase=1;return;}
                phase=3;Trace.write("potion_dimensions-result.json",Trace.gson.toJson(Map.of(
                    "status",passed?"PASS":"FAIL","cases",PotionDimensionsResult.rows)),false);
            }catch(Exception error){phase=3;Trace.write("potion_dimensions-result.json",Trace.gson.toJson(Map.of(
                "status","FAIL","error",error.toString(),"cases",PotionDimensionsResult.rows)),false);}
        });
    }
}
