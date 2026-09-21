package mc.runtime;

import com.google.gson.JsonArray;
import net.minecraft.util.math.ChunkPos;
import mc.runtime.mixin.WorldEntities;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.nbt.*;
import java.util.*;

public final class Readiness {
    static final Set<ChunkPos> required=new LinkedHashSet<>();
    public static void begin(Core c) {
        c.spawns.reset();StoragePersistence.load(c.storage);
        if(RuntimeCheckpoint.load(c)) {
            baseline(c.server.getOverworld());Scene.structure.clear();Scene.structure.addAll(CastleTemplate.blocks());
            for(var key:List.of("actors","extras")) {
                var list=c.pendingRestore.getList(key,NbtElement.COMPOUND_TYPE);
                for(int i=0;i<list.size();i++) {
                    var p=list.getCompound(i).getCompound("entity").getList("Pos",NbtElement.DOUBLE_TYPE);
                    include(c.server.getOverworld(),new ChunkPos(net.minecraft.util.math.BlockPos.ofFloored(p.getDouble(0),p.getDouble(1),p.getDouble(2))));
                }
            }
            StateJson.get(c.pendingRestore,"required_chunks").getAsJsonArray().forEach(v->{var p=v.getAsJsonArray();include(c.server.getOverworld(),new ChunkPos(p.get(0).getAsInt(),p.get(1).getAsInt()));});
        } else {
            c.spawns.reset();Scene.build(c.server.getOverworld());SceneEdits.apply(c);EconomyStations.build(c);c.cycle.reset();
        }
    }
    public static void baseline(ServerWorld world) {
        // Persisted scene tickets can outlive the in-memory required set after reload.
        for(long packed:world.getForcedChunks().toLongArray()) {
            var p=new ChunkPos(packed);
            if(p.x< -1||p.x>0||p.z< -1||p.z>0)world.setChunkForced(p.x,p.z,false);
        }
        required.clear();for(int x=-1;x<=0;x++)for(int z=-1;z<=0;z++)include(world,new ChunkPos(x,z));
    }
    static void include(ServerWorld world,ChunkPos pos) {
        required.add(pos);world.setChunkForced(pos.x,pos.z,true);
    }
    public static boolean complete(Core core) {
        var light=core.server.getOverworld().getChunkManager().getLightingProvider();
        if(LightingWork.of(light).pending(light))return false;
        var manager=((WorldEntities)core.server.getOverworld()).entities();
        for(var p:required)if(!manager.isLoaded(p.toLong()))return false;
        return true;
    }
    public static JsonArray chunks() {
        var result=new JsonArray();
        for(var value:required){
            var p=new JsonArray();p.add(value.x);p.add(value.z);result.add(p);
        }
        return result;
    }
}
