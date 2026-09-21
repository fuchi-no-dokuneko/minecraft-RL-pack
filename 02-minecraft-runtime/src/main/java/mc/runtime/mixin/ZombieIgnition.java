package mc.runtime.mixin;

import mc.runtime.*;
import net.minecraft.entity.Entity;
import net.minecraft.entity.mob.ZombieEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(ZombieEntity.class)
public abstract class ZombieIgnition {
    @Redirect(method="tryAttack",at=@At(value="INVOKE",target="Lnet/minecraft/entity/Entity;setOnFireFor(F)V"))
    private void ignite(Entity target,float seconds) {
        FireOrigins.ignite(target,seconds,EffectOrigins.source((Entity)(Object)this));
    }
}
