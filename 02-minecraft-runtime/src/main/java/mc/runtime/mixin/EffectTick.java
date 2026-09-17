package mc.runtime.mixin;

import mc.runtime.EffectOrigins;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.effect.*;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(StatusEffectInstance.class)
public abstract class EffectTick {
    @Redirect(method="update",at=@At(value="INVOKE",target="Lnet/minecraft/entity/effect/StatusEffect;applyUpdateEffect(Lnet/minecraft/entity/LivingEntity;I)Z"))
    private boolean update(StatusEffect type,LivingEntity victim,int amplifier) {
        return EffectOrigins.tick(type,(StatusEffectInstance)(Object)this,victim,amplifier);
    }
}
