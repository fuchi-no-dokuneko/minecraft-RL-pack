package mc.runtime;

import com.google.gson.*;
import net.minecraft.entity.*;
import net.minecraft.entity.attribute.*;
import java.util.*;

public final class MonsterAttributes {
    static final Map<String,net.minecraft.registry.entry.RegistryEntry<EntityAttribute>> KEYS=Map.of(
        "max_health",EntityAttributes.GENERIC_MAX_HEALTH,"attack_damage",EntityAttributes.GENERIC_ATTACK_DAMAGE,
        "armor",EntityAttributes.GENERIC_ARMOR);
    static EntityType<? extends LivingEntity> type(String species) {
        return switch(species) {
            case "skeleton_r"->EntityType.SKELETON;case "zombie_r"->EntityType.ZOMBIE;
            case "witch_r"->EntityType.WITCH;case "creeper_r"->EntityType.CREEPER;
            default->throw new IllegalArgumentException("CONFIG_INVALID");
        };
    }
    public static void validate(JsonObject rules) {
        if(!rules.has("species_attributes"))throw new IllegalArgumentException("CONFIG_MISSING");
        for(var species:rules.getAsJsonObject("species_attributes").entrySet()) {
            var defaults=DefaultAttributeRegistry.get(type(species.getKey()));
            for(var entry:species.getValue().getAsJsonObject().entrySet()) {
                var key=KEYS.get(entry.getKey());var value=entry.getValue();
                if(key==null||!defaults.has(key)||!value.isJsonPrimitive()||!value.getAsJsonPrimitive().isNumber())bad();
                double n=value.getAsDouble();
                if(!Double.isFinite(n)||n<0||entry.getKey().equals("max_health")&&n==0||key.value().clamp(n)!=n)bad();
            }
        }
    }
    public static void apply(Core c,ActorState actor) {
        var configured=c.rules.data.getAsJsonObject("species_attributes");
        if(!configured.has(actor.species))return;
        configured.getAsJsonObject(actor.species).entrySet().forEach(e->
            actor.entity.getAttributeInstance(KEYS.get(e.getKey())).setBaseValue(e.getValue().getAsDouble()));
        actor.entity.setHealth(actor.entity.getMaxHealth());
    }
    static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
}
