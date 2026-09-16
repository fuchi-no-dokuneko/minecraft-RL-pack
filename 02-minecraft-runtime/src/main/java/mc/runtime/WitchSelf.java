package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.entity.mob.WitchEntity;
import net.minecraft.entity.effect.StatusEffects;
import net.minecraft.potion.*;
import net.minecraft.registry.entry.RegistryEntry;
import net.minecraft.registry.tag.*;

public final class WitchSelf {
    public static RegistryEntry<Potion> potion(String id) {
        return switch(id) {
            case "minecraft:healing"->Potions.HEALING;case "minecraft:fire_resistance"->Potions.FIRE_RESISTANCE;
            case "minecraft:water_breathing"->Potions.WATER_BREATHING;case "minecraft:swiftness"->Potions.SWIFTNESS;
            default->throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        };
    }
    public static void validate(ActorState actor,JsonObject args) {
        if(!actor.species.equals("witch_r"))throw new IllegalArgumentException("ACTOR_KIND_UNSUPPORTED");
        var w=(WitchEntity)actor.entity;String id=args.get("ability_id").getAsString();potion(id);
        if(w.isDrinking())throw new IllegalArgumentException("COOLDOWN");
        boolean ready=switch(id) {
            case "minecraft:healing"->w.getHealth()<w.getMaxHealth();
            case "minecraft:water_breathing"->w.isSubmergedIn(FluidTags.WATER)&&!w.hasStatusEffect(StatusEffects.WATER_BREATHING);
            case "minecraft:fire_resistance"->(w.isOnFire()||w.getRecentDamageSource()!=null&&w.getRecentDamageSource().isIn(DamageTypeTags.IS_FIRE))&&!w.hasStatusEffect(StatusEffects.FIRE_RESISTANCE);
            default->w.getTarget()!=null&&w.getTarget().squaredDistanceTo(w)>121&&!w.hasStatusEffect(StatusEffects.SPEED);
        };
        if(!ready)throw new IllegalArgumentException("ABILITY_UNAVAILABLE");
    }
    public static void start(Core c,ActorState actor,JsonObject args) {
        WitchUse.start(c,actor,args.get("ability_id").getAsString());
    }
    public static JsonObject view(WitchEntity witch) {
        return Events.fields("drinking",witch.isDrinking(),"remaining_ticks",
            Math.max(0,((mc.runtime.mixin.WitchDrinking)witch).remaining()));
    }
}
