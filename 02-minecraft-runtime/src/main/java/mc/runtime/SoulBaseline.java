package mc.runtime;

import com.google.gson.*;
import net.minecraft.util.math.Vec3d;

public final class SoulBaseline {
    public static void validate(JsonObject rules) {
        if(!rules.has("initial_soul_stones"))throw new IllegalArgumentException("CONFIG_MISSING");
        var rows=rules.getAsJsonArray("initial_soul_stones");
        if(rows.size()>128)throw new IllegalArgumentException("CONFIG_INVALID");
        long total=0;
        for(var value:rows) {
            var row=value.getAsJsonObject();
            for(String key:new String[]{"x","y","z"})if(!row.get(key).isJsonPrimitive()||
                !row.getAsJsonPrimitive(key).isNumber()||!Double.isFinite(row.get(key).getAsDouble()))bad();
            var p=position(row);if(!Region.bounds(rules.getAsJsonObject("world_region")).contains(p.x,p.y,p.z))bad();
            EconomyRules.positiveInt(row.get("count"));total+=row.get("count").getAsLong();
            if(total>Integer.MAX_VALUE)bad();
        }
    }
    static Vec3d position(JsonObject row) {
        return new Vec3d(row.get("x").getAsDouble(),row.get("y").getAsDouble(),row.get("z").getAsDouble());
    }
    public static void spawn(Core c) {
        for(var row:c.rules.data.getAsJsonArray("initial_soul_stones")) {
            var value=row.getAsJsonObject();c.souls.spawn(position(value),value.get("count").getAsInt(),"SCENE_BASELINE");
        }
    }
    static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
}
