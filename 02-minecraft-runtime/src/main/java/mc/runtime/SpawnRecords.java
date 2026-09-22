package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.util.math.Vec3d;

public final class SpawnRecords {
    public static void record(Core c,String source,String species,Vec3d p,String code,String actor) {
        var a=c.actors.all.get(actor);String dimension=a==null?Dimensions.OVERWORLD:a.entity.getWorld().getRegistryKey().getValue().toString();
        record(c,dimension,source,species,p,code,actor);
    }
    public static void record(Core c,String dimension,String source,String species,Vec3d p,String code,String actor) {
        var region=dimension.equals(Dimensions.OVERWORLD)?c.spawns.owner(p):null;
        c.spawns.ledger.record(source,species,region==null?"unscoped":region.id(),code,actor,dimension);
    }
    public static JsonObject rejected(Core c,String source,Vec3d p,String code) {
        record(c,source,"*",p,code,null);return Events.fields("code",code,"count",0);
    }
    public static JsonObject rejected(Core c,net.minecraft.server.world.ServerWorld world,String source,Vec3d p,String code) {
        record(c,world.getRegistryKey().getValue().toString(),source,"*",p,code,null);return Events.fields("code",code,"count",0);
    }
}
