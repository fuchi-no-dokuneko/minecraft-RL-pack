package mc.runtime.mixin;

import mc.runtime.*;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.mob.WitchEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(WitchEntity.class)
public abstract class WitchAttack {
    @Inject(method="shootAt",at=@At("HEAD"),cancellable=true)
    private void trainingAttack(LivingEntity target,float pull,CallbackInfo info) {
        var c=RuntimeMod.active;if(c==null)return;
        var a=c.actors.find((WitchEntity)(Object)this);
        if(a==null||!a.species.equals("witch_r")||!c.rules.flag("training_potions_enabled"))return;
        BuiltinPotions.attack(c,a,target);info.cancel();
    }
}
