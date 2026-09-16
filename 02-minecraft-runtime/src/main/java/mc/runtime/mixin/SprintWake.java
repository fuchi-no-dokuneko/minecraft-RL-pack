package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.server.MinecraftServer;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(MinecraftServer.class)
public abstract class SprintWake {
    @Inject(method="shouldKeepTicking",at=@At("HEAD"),cancellable=true)
    private void startQueuedSprint(CallbackInfoReturnable<Boolean> callback) {
        var core=RuntimeMod.active;
        if(core!=null&&core.server==(Object)this&&core.ready&&!core.boundary.simulating
                &&core.clock.accelerated&&core.clock.pending!=null)
            callback.setReturnValue(false);
    }
}
