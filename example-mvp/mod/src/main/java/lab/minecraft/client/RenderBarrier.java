package lab.minecraft.client;

import lab.minecraft.*;
import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;
import net.minecraft.util.math.BlockPos;

public final class RenderBarrier {
    public static String check(MinecraftClient c,JsonObject q){
        var s=SyncState.current;
        if(s==null)return "NO_SERVER_SYNC";
        if(!q.get("episode_id").equals(s.get("episode_id")))return "WRONG_EPISODE";
        if(!q.get("server_tick").equals(s.get("tick")))return "STALE_TICK";
        for(int x=-1;x<=1;x++)for(int z=-1;z<=1;z++)
            if(!c.world.isChunkLoaded(x,z))return "CHUNK_NOT_LOADED";
        if(!s.has("probes"))return "NO_BLOCK_PROBES";
        for(var value:s.getAsJsonArray("probes")){
            var p=value.getAsJsonObject();
            var pos=new BlockPos(p.get("x").getAsInt(),p.get("y").getAsInt(),p.get("z").getAsInt());
            if(!c.world.getBlockState(pos).toString().equals(p.get("state").getAsString()))return "BLOCK_NOT_APPLIED";
        }
        for(var value:s.getAsJsonArray("actors")){
            var expected=value.getAsJsonObject();boolean found=false;
            for(var entity:c.world.getEntities())if(entity instanceof Actor a &&
                a.getUuidAsString().equals(expected.get("uuid").getAsString())){
                found=a.squaredDistanceTo(expected.get("x").getAsDouble(),expected.get("y").getAsDouble(),expected.get("z").getAsDouble())<1e-8;break;
            }
            if(!found)return "ACTOR_NOT_APPLIED";
        }
        if(!c.worldRenderer.isTerrainRenderComplete())return "TERRAIN_NOT_RENDERED";
        return "OK";
    }
}
