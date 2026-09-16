package mc.runtime.mixin;

import mc.runtime.SoulOrb;
import net.minecraft.entity.ExperienceOrbEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.*;

@Mixin(ExperienceOrbEntity.class)
public abstract class SoulPhysics {
    @Shadow private int orbAge;
    @Inject(method="tick",at=@At("HEAD"))
    private void preserve(CallbackInfo ci){if((Object)this instanceof SoulOrb)orbAge=0;}
    @Inject(method="expensiveUpdate",at=@At("HEAD"),cancellable=true)
    private void ownTarget(CallbackInfo ci){if((Object)this instanceof SoulOrb)ci.cancel();}
    @Inject(method="isMergeable(Lnet/minecraft/entity/ExperienceOrbEntity;II)Z",at=@At("HEAD"),cancellable=true)
    private static void noMerge(ExperienceOrbEntity orb,int seed,int value,CallbackInfoReturnable<Boolean> ci) {
        if(orb instanceof SoulOrb)ci.setReturnValue(false);
    }
}
