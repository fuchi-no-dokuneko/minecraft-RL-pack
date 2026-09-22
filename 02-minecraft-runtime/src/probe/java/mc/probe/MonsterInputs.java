package mc.probe;

import net.minecraft.entity.*;
import net.minecraft.entity.effect.*;
import net.minecraft.entity.mob.*;
import net.minecraft.item.Items;
import mc.runtime.Core;

final class MonsterInputs {
    static void apply(Core c,int index,int tick) {
        var mob=MonsterFixture.mob;
        if(index%2==1) {
            if(tick!=1)return;
            var target=MonsterFixture.target;
            if(mob instanceof SkeletonEntity s)s.shootAt(target,1);
            else if(mob instanceof WitchEntity w)w.shootAt(target,1);
            else if(mob instanceof CreeperEntity r)r.ignite();
            else mob.tryAttack(target);
            return;
        }
        if(tick==1)mob.getNavigation().startMovingTo(1.5,64,-10.5,1);
        if(tick==20)mob.equipStack(EquipmentSlot.CHEST,Items.IRON_CHESTPLATE.getDefaultStack());
        if(tick==21)mob.addStatusEffect(new StatusEffectInstance(StatusEffects.SPEED,70,1));
        if(tick==30)mob.addStatusEffect(new StatusEffectInstance(StatusEffects.RESISTANCE,30,0));
        if(tick==31)mob.damage(c.server.getOverworld().getDamageSources().generic(),6);
        if(tick==50)mob.getNavigation().startMovingTo(-1.5,64,-12.5,1);
        if(tick==60)mob.addStatusEffect(new StatusEffectInstance(StatusEffects.POISON,35,0));
        if(tick==90)mob.equipStack(EquipmentSlot.CHEST,net.minecraft.item.ItemStack.EMPTY);
    }
}
