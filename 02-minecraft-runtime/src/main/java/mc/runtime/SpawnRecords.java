package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.util.math.Vec3d;

public final class SpawnRecords {
    public static void record(Core c,String source,String species,Vec3d p,String code,String actor) {
        var region=c.spawns.owner(p);c.spawns.ledger.record(source,species,region==null?"unscoped":region.id(),code,actor);
    }
    public static JsonObject rejected(Core c,String source,Vec3d p,String code) {
        record(c,source,"*",p,code,null);return Events.fields("code",code,"count",0);
    }
}
