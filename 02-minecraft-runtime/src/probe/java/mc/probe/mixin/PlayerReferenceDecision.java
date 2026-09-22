package mc.probe.mixin;

import mc.runtime.*;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Isolate the shared player ability layer from the S decision controller. */
@Mixin(value=PatrolSystem.class,remap=false)
public abstract class PlayerReferenceDecision {
    @Inject(method="tick(Lmc/runtime/Core;)V",at=@At("HEAD"),cancellable=true)
    private static void scriptedInput(Core core,CallbackInfo ci) {
        if(Boolean.getBoolean("mc.probe.player_timed"))ci.cancel();
    }
}
