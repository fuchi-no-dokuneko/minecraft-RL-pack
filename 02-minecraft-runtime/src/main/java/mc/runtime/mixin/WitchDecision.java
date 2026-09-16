package mc.runtime.mixin;

import mc.runtime.*;
import net.minecraft.entity.mob.WitchEntity;
import net.minecraft.util.math.random.Random;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(WitchEntity.class)
public abstract class WitchDecision {
    @Redirect(method="tickMovement",at=@At(value="INVOKE",target="Lnet/minecraft/util/math/random/Random;nextFloat()F"))
    private float drinkingDecision(Random random) {
        var c=RuntimeMod.active;var a=c==null?null:c.actors.find((WitchEntity)(Object)this);
        return a!=null&&a.source.startsWith("EXTERNAL")?1:random.nextFloat();
    }
}
