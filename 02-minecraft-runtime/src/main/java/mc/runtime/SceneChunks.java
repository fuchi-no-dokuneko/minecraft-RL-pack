package mc.runtime;

import com.google.gson.*;
import net.minecraft.util.math.ChunkPos;
import java.util.*;

public final class SceneChunks {
    public static void validate(JsonObject rules) {
        var rows=rules.getAsJsonArray("required_chunks");if(rows.size()>4096)WorldSettings.bad();
        Set<ChunkPos> seen=new HashSet<>();
        for(var row:rows) {
            var a=row.getAsJsonArray();if(a.size()!=2)WorldSettings.bad();
            for(var n:a)SpawnRules.integer(n,-1875000,1875000);
            if(!seen.add(new ChunkPos(a.get(0).getAsInt(),a.get(1).getAsInt())))WorldSettings.bad();
        }
        for(var region:rules.getAsJsonArray("spawn_regions"))add(seen,Region.read(region.getAsJsonObject()));
        if(seen.size()>4096)WorldSettings.bad();
    }
    public static Set<ChunkPos> required(Core c) {
        Set<ChunkPos> out=new LinkedHashSet<>();
        for(var row:c.rules.data.getAsJsonArray("required_chunks")) {
            var a=row.getAsJsonArray();out.add(new ChunkPos(a.get(0).getAsInt(),a.get(1).getAsInt()));
        }
        add(out,WorldSettings.region(c.rules,"world_region"));
        for(var row:c.rules.data.getAsJsonArray("spawn_regions"))add(out,Region.read(row.getAsJsonObject()));
        return out;
    }
    static void add(Set<ChunkPos> out,Region r) {
        if((long)(Math.floorDiv(r.xmax()-1,16)-Math.floorDiv(r.xmin(),16)+1)*
            (Math.floorDiv(r.zmax()-1,16)-Math.floorDiv(r.zmin(),16)+1)>4096)WorldSettings.bad();
        for(int x=Math.floorDiv(r.xmin(),16);x<=Math.floorDiv(r.xmax()-1,16);x++)
            for(int z=Math.floorDiv(r.zmin(),16);z<=Math.floorDiv(r.zmax()-1,16);z++)out.add(new ChunkPos(x,z));
    }
}
