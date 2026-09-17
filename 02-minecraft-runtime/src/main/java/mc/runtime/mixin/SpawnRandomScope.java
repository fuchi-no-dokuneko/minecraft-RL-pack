package mc.runtime.mixin;

import mc.runtime.ActorSpawn;
import net.minecraft.world.World;
import net.minecraft.util.math.random.Random;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(World.class)
public abstract class SpawnRandomScope {
    @Inject(method="getRandom",at=@At("HEAD"),cancellable=true)
    private void initializationRandom(CallbackInfoReturnable<Random> ci) {
        var random=ActorSpawn.random((World)(Object)this);
        if(random!=null)ci.setReturnValue(random);
    }
}
