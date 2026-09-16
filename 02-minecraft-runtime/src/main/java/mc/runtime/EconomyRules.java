package mc.runtime;

import com.google.gson.*;
import java.util.*;
import net.minecraft.registry.Registries;
import net.minecraft.util.Identifier;
import net.minecraft.entity.attribute.EntityAttributes;

public final class EconomyRules {
    public static void check(JsonObject j) {
        positiveInt(j.get("birth_soul_cost"));
        if(!Set.of("human_r","human_s").contains(j.get("birth_actor_kind").getAsString()))bad();
        var pools=j.getAsJsonObject("birth_attribute_pools");
        for(String k:List.of("max_health","attack_damage","armor")) {
            var attribute=switch(k){case "max_health"->EntityAttributes.GENERIC_MAX_HEALTH;
                case "attack_damage"->EntityAttributes.GENERIC_ATTACK_DAMAGE;default->EntityAttributes.GENERIC_ARMOR;};
            var pool=pools.getAsJsonArray(k);Weighted.validate(pool);
            for(var v:pool){double n=v.getAsJsonObject().get("value").getAsDouble();
                if(!Double.isFinite(n)||n<0||k.equals("max_health")&&n==0||attribute.value().clamp(n)!=n)bad();}
        }
        Set<Integer> thresholds=new HashSet<>();
        var buckets=j.getAsJsonArray("purchase_buckets");if(buckets.isEmpty())bad();
        for(var value:buckets){var b=value.getAsJsonObject();positiveInt(b.get("min_souls"));
            if(!thresholds.add(b.get("min_souls").getAsInt()))bad();
            var pool=b.getAsJsonArray("items");Weighted.validate(pool);
            for(var choice:pool){var item=choice.getAsJsonObject().getAsJsonObject("value");
                var id=Identifier.tryParse(item.get("item_id").getAsString());
                if(id==null||!Registries.ITEM.containsId(id))bad();positiveInt(item.get("count"));}
        }
    }
    static void positiveInt(JsonElement value) {
        if(value==null||!value.isJsonPrimitive()||!value.getAsJsonPrimitive().isNumber())bad();
        double n=value.getAsDouble();if(!Double.isFinite(n)||n<1||n>Integer.MAX_VALUE||n%1!=0)bad();
    }
    static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
}
