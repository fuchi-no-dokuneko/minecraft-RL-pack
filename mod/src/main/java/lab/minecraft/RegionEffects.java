package lab.minecraft;

import java.util.*;
import com.google.gson.*;
import net.minecraft.component.DataComponentTypes;

public final class RegionEffects {
    public static void validate(Actor a){
        if(!a.inventory.get(7).isOf(Registry.REGULATOR))throw new IllegalArgumentException("NO_REGULATOR");
        var component=a.inventory.get(7).get(DataComponentTypes.CUSTOM_DATA);
        if(component!=null){var n=component.copyNbt();int m=n.getInt("multiplier"),d=n.getInt("duration_ticks");
            if(m<1||m>10||d<1||d>10000)throw new IllegalArgumentException("INVALID_REGULATOR");}
    }
    public static void use(Hub h,Actor a){
        validate(a);var stack=a.inventory.get(7);var component=stack.get(DataComponentTypes.CUSTOM_DATA);
        int multiplier=2,duration=40;
        if(component!=null){var n=component.copyNbt();multiplier=n.getInt("multiplier");duration=n.getInt("duration_ticks");}
        if(multiplier<1||multiplier>10||duration<1||duration>10000)throw new IllegalArgumentException("INVALID_REGULATOR");
        String region=a.getX()<8?"west":"east";
        var e=Json.object(Map.of("region",region,"multiplier",multiplier,"created_tick",h.tick(),"expires",h.tick()+duration));
        stack.decrement(1);SpawnRules.effects.add(e);h.event("item_used",Map.of("actor_id",a.data.actor_id,"item","minecraft_rl:regulator"));
        h.event("region_effect_created",e);
    }
    public static double multiplier(String region){
        double value=1;
        for(var e:SpawnRules.effects)if(e.get("region").getAsString().equals(region))value=Math.max(value,e.get("multiplier").getAsDouble());
        return value;
    }
}
