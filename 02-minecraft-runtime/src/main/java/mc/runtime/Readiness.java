package mc.runtime;

import com.google.gson.JsonArray;
import net.minecraft.util.math.ChunkPos;
import mc.runtime.mixin.WorldEntities;

public final class Readiness {
    public static void begin(Core c) {
        c.spawns.reset();StoragePersistence.load(c.storage);
        Scene.build(c.server.getOverworld());c.cycle.reset();
    }
    public static boolean complete(Core core) {
        var light=core.server.getOverworld().getChunkManager().getLightingProvider();
        if(LightingWork.of(light).pending(light))return false;
        var manager=((WorldEntities)core.server.getOverworld()).entities();
        for(int x=-1;x<=0;x++)for(int z=-1;z<=0;z++)
            if(!manager.isLoaded(ChunkPos.toLong(x,z)))return false;
        return true;
    }
    public static JsonArray chunks() {
        var result=new JsonArray();
        for(int x=-1;x<=0;x++)for(int z=-1;z<=0;z++){
            var p=new JsonArray();p.add(x);p.add(z);result.add(p);
        }
        return result;
    }
}
