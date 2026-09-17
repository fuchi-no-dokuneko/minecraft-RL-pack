package mc.runtime.mixin;

import mc.runtime.EffectOrigins;
import net.minecraft.entity.*;
import net.minecraft.entity.effect.StatusEffectInstance;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(LivingEntity.class)
public abstract class EffectApplied {
    @Inject(method="addStatusEffect(Lnet/minecraft/entity/effect/StatusEffectInstance;Lnet/minecraft/entity/Entity;)Z",at=@At("HEAD"))
    private void apply(StatusEffectInstance effect,Entity source,CallbackInfoReturnable<Boolean> ci) {
        EffectOrigins.attach(effect,source);
    }
}
