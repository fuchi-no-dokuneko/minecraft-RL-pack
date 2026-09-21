package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.entity.projectile.thrown.ExperienceBottleEntity;
import net.minecraft.util.math.random.Random;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(ExperienceBottleEntity.class)
public abstract class BottleExperienceRandom {
    @Redirect(method="onCollision",at=@At(value="INVOKE",target="Lnet/minecraft/util/math/random/Random;nextInt(I)I"))
    private int amount(Random original,int bound) {
        var c=RuntimeMod.active;
        var a=c==null?null:c.actors.find(((ExperienceBottleEntity)(Object)this).getOwner());
        return a==null?original.nextInt(bound):c.randoms.get("xp_bottle:"+a.id+":"+a.life).nextInt(bound);
    }
}
