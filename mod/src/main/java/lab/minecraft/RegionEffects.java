package lab.minecraft;

import java.util.*;
import com.google.gson.*;
import net.minecraft.component.DataComponentTypes;

public final class RegionEffects {
    public static void validate(Actor a){
        RegulatorConfig.read(a);
    }
    public static void use(Hub h,Actor a){
        var e=RegulatorConfig.read(a);String region=e.get("region").getAsString();
        e.addProperty("created_tick",h.tick());e.addProperty("expires",h.tick()+e.get("duration_ticks").getAsInt());
        e.add("bounds",SpawnRegions.boxes.get(region).deepCopy());
        a.inventory.get(7).decrement(1);SpawnRules.effects.add(e);h.event("item_used",Map.of("actor_id",a.data.actor_id,"item","minecraft_rl:regulator"));
        h.event("region_effect_created",e);
    }
    public static double multiplier(String region){
        return multiplier(region,"scheduled");
    }
    public static double multiplier(String region,String source){
        double value=1;
        for(var e:SpawnRules.effects)if(e.get("region").getAsString().equals(region)&&SpawnPolicy.applies(e,source))value=Math.max(value,e.get("multiplier").getAsDouble());
        return value;
    }
}
