package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.entity.attribute.EntityAttributes;

public final class AttributeView {
    public static JsonObject read(ActorState actor) {
        var result=new JsonObject();
        var keys=java.util.Map.of("max_health",EntityAttributes.GENERIC_MAX_HEALTH,
            "armor",EntityAttributes.GENERIC_ARMOR,"attack_damage",EntityAttributes.GENERIC_ATTACK_DAMAGE);
        keys.forEach((name,key)->{
            var attribute=actor.entity.getAttributeInstance(key);
            if(attribute==null)return;
            var modifiers=new com.google.gson.JsonArray();
            attribute.getModifiers().stream().sorted(java.util.Comparator.comparing(m->m.id().toString())).forEach(m->modifiers.add(Events.fields("id",m.id().toString(),
                "value",m.value(),"operation",m.operation().name())));
            result.add(name,Events.fields("base",attribute.getBaseValue(),"value",attribute.getValue(),"modifiers",modifiers));
        });
        var c=RuntimeMod.active;
        result.addProperty("night_damage_add",Species.MONSTERS.contains(actor.species)?
            c.rules.data.getAsJsonArray("night_bonus").get(1).getAsDouble()*c.cycle.stage:0);
        return result;
    }
}
