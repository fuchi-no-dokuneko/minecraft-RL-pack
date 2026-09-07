package lab.minecraft;

import com.google.gson.JsonObject;
import java.util.Map;

public final class ChunkProbe {
    public static Object run(Hub h,JsonObject q){
        int x=32,z=32;String mode=Json.str(q,"mode","status");
        if(mode.equals("load")){h.world().setChunkForced(x,z,true);h.world().getChunk(x,z);}
        else if(mode.equals("unload"))h.world().setChunkForced(x,z,false);
        else if(!mode.equals("status"))throw new IllegalArgumentException("INVALID_CHUNK_PROBE");
        return Map.of("x",x,"z",z,"loaded",h.world().getChunkManager().isChunkLoaded(x,z),
            "actors",h.actors().stream().map(a->a.data.actor_id).toList());
    }
}
