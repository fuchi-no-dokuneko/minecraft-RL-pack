package mc.runtime.mixin;

import mc.runtime.*;
import net.minecraft.enchantment.*;
import net.minecraft.enchantment.effect.entity.IgniteEnchantmentEffect;
import net.minecraft.entity.Entity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.Vec3d;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(IgniteEnchantmentEffect.class)
public abstract class FireEnchantment {
    @Redirect(method="apply",at=@At(value="INVOKE",target="Lnet/minecraft/entity/Entity;setOnFireFor(F)V"))
    private void ignite(Entity target,float seconds,ServerWorld world,int level,
                        EnchantmentEffectContext context,Entity victim,Vec3d pos) {
        var c=RuntimeMod.active;
        FireOrigins.ignite(target,seconds,c==null||!c.ready?null:DamageSourceData.actor(c,context.owner(),context.stack()));
    }
}
