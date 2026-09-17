package mc.runtime.mixin;

import mc.runtime.EffectOrigins;
import net.minecraft.entity.*;
import net.minecraft.entity.effect.StatusEffectInstance;
import net.minecraft.entity.projectile.ArrowEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(ArrowEntity.class)
public abstract class ArrowEffectOrigin {
    @Redirect(method="onHit",at=@At(value="INVOKE",target="Lnet/minecraft/entity/LivingEntity;addStatusEffect(Lnet/minecraft/entity/effect/StatusEffectInstance;Lnet/minecraft/entity/Entity;)Z"))
    private boolean apply(LivingEntity target,StatusEffectInstance effect,Entity cause) {
        return EffectOrigins.apply(target,effect,cause,(Entity)(Object)this);
    }
}
