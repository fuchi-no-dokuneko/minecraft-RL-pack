package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.component.DataComponentTypes;
import net.minecraft.component.type.NbtComponent;

public final class SpawnItem {
    public static JsonObject spec(Core c,ActorState a) {
        var region=c.spawns.owner(a.entity.getPos());if(region==null)throw new IllegalArgumentException("OUT_OF_RANGE");
        var nbt=a.entity.getMainHandStack().getOrDefault(DataComponentTypes.CUSTOM_DATA,NbtComponent.DEFAULT).copyNbt();
        for(String key:java.util.List.of("spawn_multiplier","duration_ticks"))if(nbt.contains(key)&&!nbt.contains(key,net.minecraft.nbt.NbtElement.NUMBER_TYPE))SpawnRules.bad();
        double multiplier=nbt.contains("spawn_multiplier")?nbt.getDouble("spawn_multiplier"):c.rules.number("spawn_item_multiplier");
        double duration=nbt.contains("duration_ticks")?nbt.getDouble("duration_ticks"):c.rules.integer("spawn_modifier_duration_ticks");
        return Events.fields("region_id",region.id(),"multiplier",multiplier,"duration_ticks",duration);
    }
    public static void validate(Core c,ActorState a){c.spawns.effects.validate(spec(c,a));}
    public static void use(Core c,ActorState a) {
        c.spawns.effects.add(spec(c,a),"ITEM:"+a.id,a.skills.requestId);a.entity.getMainHandStack().decrement(1);
    }
}
