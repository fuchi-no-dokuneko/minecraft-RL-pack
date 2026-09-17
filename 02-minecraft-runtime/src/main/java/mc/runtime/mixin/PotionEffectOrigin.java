package mc.runtime.mixin;

import mc.runtime.*;
import net.minecraft.entity.*;
import net.minecraft.entity.effect.StatusEffectInstance;
import net.minecraft.entity.projectile.thrown.PotionEntity;
import net.minecraft.world.World;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(PotionEntity.class)
public abstract class PotionEffectOrigin {
    @Redirect(method="applySplashPotion",at=@At(value="INVOKE",target="Lnet/minecraft/entity/LivingEntity;addStatusEffect(Lnet/minecraft/entity/effect/StatusEffectInstance;Lnet/minecraft/entity/Entity;)Z"))
    private boolean apply(LivingEntity target,StatusEffectInstance effect,Entity cause) {
        return EffectOrigins.apply(target,effect,cause,(Entity)(Object)this);
    }
    @Redirect(method="applyLingeringPotion",at=@At(value="INVOKE",target="Lnet/minecraft/world/World;spawnEntity(Lnet/minecraft/entity/Entity;)Z"))
    private boolean cloud(World world,Entity cloud) {
        ((LaunchEvidence)cloud).mc$launch(EffectOrigins.source((Entity)(Object)this));
        return world.spawnEntity(cloud);
    }
}
