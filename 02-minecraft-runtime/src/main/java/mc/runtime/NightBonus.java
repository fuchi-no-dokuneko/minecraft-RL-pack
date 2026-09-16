package mc.runtime;

import net.minecraft.entity.attribute.*;
import net.minecraft.util.Identifier;

public final class NightBonus {
    public static void apply(Core core,ActorState a) {
        if(!Species.MONSTERS.contains(a.species))return;
        float ratio=a.entity.getHealth()/a.entity.getMaxHealth();
        var bonus=core.rules.data.getAsJsonArray("night_bonus");
        modifier(a,EntityAttributes.GENERIC_MAX_HEALTH,"night_health",bonus.get(0).getAsDouble()*core.cycle.stage);
        modifier(a,EntityAttributes.GENERIC_ARMOR,"night_armor",bonus.get(2).getAsDouble()*core.cycle.stage);
        a.entity.setHealth(a.entity.getMaxHealth()*ratio);
    }
    static void modifier(ActorState a,net.minecraft.registry.entry.RegistryEntry<EntityAttribute> key,String name,double value) {
        var attribute=a.entity.getAttributeInstance(key);if(attribute==null)return;
        var id=Identifier.of("mc_runtime",name);attribute.removeModifier(id);
        if(value!=0)attribute.addTemporaryModifier(new EntityAttributeModifier(id,value,EntityAttributeModifier.Operation.ADD_VALUE));
    }
    public static float damage(Core core,net.minecraft.entity.damage.DamageSource source,float amount) {
        var actor=core.actors.find(source.getAttacker());
        return actor!=null&&Species.MONSTERS.contains(actor.species)?
            amount+(float)(core.rules.data.getAsJsonArray("night_bonus").get(1).getAsDouble()*core.cycle.stage):amount;
    }
}
