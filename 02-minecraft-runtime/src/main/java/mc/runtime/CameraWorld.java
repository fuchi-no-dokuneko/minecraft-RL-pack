package mc.runtime;

import com.google.gson.*;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.ChunkPos;

public final class CameraWorld {
    public static ServerWorld resolve(Core c,JsonObject camera) {
        if(camera.has("actor_uuid"))return (ServerWorld)c.actors.require(camera.get("actor_uuid").getAsString()).entity.getWorld();
        return Dimensions.world(c,camera.has("dimension_id")?camera.get("dimension_id").getAsString():Dimensions.OVERWORLD);
    }
    public static JsonArray chunks(Core c,ServerWorld w,JsonObject pose) {
        if(w==c.server.getOverworld())return Readiness.chunks();
        int x=Math.floorDiv((int)Math.floor(pose.get("x").getAsDouble()),16);
        int z=Math.floorDiv((int)Math.floor(pose.get("z").getAsDouble()),16);
        var out=new JsonArray();
        for(int dx=-1;dx<=1;dx++)for(int dz=-1;dz<=1;dz++) {
            var p=new JsonArray();p.add(x+dx);p.add(z+dz);out.add(p);
        }
        return out;
    }
    public static boolean ready(ServerWorld w,JsonArray chunks) {
        for(var item:chunks) {
            var p=item.getAsJsonArray();
            if(!w.isChunkLoaded(ChunkPos.toLong(p.get(0).getAsInt(),p.get(1).getAsInt())))return false;
        }
        return true;
    }
    public static JsonArray actors(Core c,ServerWorld w) {
        var out=new JsonArray();
        c.actors.all.values().stream().filter(a->a.entity.getWorld()==w).forEach(a->out.add(a.json()));return out;
    }
}
