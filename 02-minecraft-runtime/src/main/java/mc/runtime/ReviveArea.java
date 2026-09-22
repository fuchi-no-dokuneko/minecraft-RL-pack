package mc.runtime;

import com.google.gson.JsonArray;
import net.minecraft.util.math.Vec3d;

public final class ReviveArea {
    public static JsonArray apply(Core c,net.minecraft.server.world.ServerWorld world,Vec3d p) {
        var out=new JsonArray();double r=c.rules.number("revive_radius");
        for(var d:c.life.deaths.values())if(d.status.equals("DEAD")&&world.getRegistryKey().getValue().toString().equals(d.dimension)&&d.position.squaredDistanceTo(p)<=r*r)
            out.add(c.life.revive(d));
        return out;
    }
}
