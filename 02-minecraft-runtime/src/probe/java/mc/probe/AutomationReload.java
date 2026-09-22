package mc.probe;

import mc.runtime.*;
import com.google.gson.*;
import net.minecraft.world.World;
import java.nio.file.*;
import java.util.*;

public final class AutomationReload {
    static int phase;static JsonObject saved;static boolean unloaded;
    static void tick(Core c) {
        if(phase==2)return;
        try {
            if(phase==0) {
                saved=JsonParser.parseString(Files.readString(Path.of("automation-dirty.json"))).getAsJsonObject();
                if(!c.loadKind.equals("CLEAN_RELOAD")||c.clock.tick!=10
                    ||!c.episode.equals(saved.get("episode_id").getAsString()))throw new IllegalStateException("DIRTY_CHECKPOINT_NOT_RESTORED");
                AutomationFixture.world=c.server.getWorld(World.NETHER);
                unloaded=!AutomationFixture.world.isChunkLoaded(0L);
                Reset.apply(c,new JsonObject());AutomationFixture.world.setChunkForced(0,0,true);phase=1;return;
            }
            var world=AutomationFixture.world;
            if(!world.isChunkLoaded(0L)||!world.shouldTickBlocksInChunk(0L))return;
            var after=AutomationTrace.state();var expected=saved.get("before");
            boolean pass=expected.equals(JsonParser.parseString(Trace.gson.toJson(after)));
            Trace.write("automation-result.json",Trace.gson.toJson(Map.of("status",pass?"PASS":"FAIL",
                "before",expected,"dirty",saved.get("dirty"),"after",after,"unloaded_before_reset",unloaded,
                "mode","CLEAN_RELOAD","tick",c.clock.tick,"world_uuid",c.worldId,"episode_id",c.episode)),false);phase=2;
        } catch(Exception error) {
            phase=2;Trace.write("automation-result.json",Trace.gson.toJson(Map.of("status","FAIL","error",error.toString())),false);
        }
    }
    static boolean save(Core c,Map<String,Object> before,Map<String,Object> dirty) {
        if(!Boolean.getBoolean("mc.probe.automation.save"))return false;
        AutomationFixture.world.setChunkForced(0,0,false);
        Trace.write("automation-dirty.json",Trace.gson.toJson(Map.of("before",before,"dirty",dirty,
            "episode_id",c.episode,"world_uuid",c.worldId,"tick",c.clock.tick)),false);return true;
    }
}
