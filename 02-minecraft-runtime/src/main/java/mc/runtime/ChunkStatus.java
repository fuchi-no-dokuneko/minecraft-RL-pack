package mc.runtime;

import com.google.gson.*;
import mc.runtime.mixin.WorldEntities;

public final class ChunkStatus {
    public static JsonArray ready(Core c) {
        var result=new JsonArray();var entities=((WorldEntities)c.server.getOverworld()).entities();
        for(var p:Readiness.required)if(entities.isLoaded(p.toLong())) {
            var pair=new JsonArray();pair.add(p.x);pair.add(p.z);result.add(pair);
        }
        return result;
    }
    public static JsonObject read(Core c) {
        var world=c.server.getOverworld();var manager=world.getChunkManager();var players=c.server.getPlayerManager();
        return Events.fields("view_distance",players.getViewDistance(),"simulation_distance",players.getSimulationDistance(),
            "chunk_holders",manager.getLoadedChunkCount(),"completed_loads",manager.getTotalChunksLoadedCount(),
            "forced_chunks",world.getForcedChunks().size(),"required_chunks",Readiness.required.size(),
            "ready_chunks",ready(c).size());
    }
}
