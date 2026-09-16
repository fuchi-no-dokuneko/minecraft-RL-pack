package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.world.tick.TickManager;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(TickManager.class)
public abstract class TickGate {
    @Shadow protected boolean shouldTick;
    @Inject(method="step", at=@At("TAIL"))
    private void simulationQuota(CallbackInfo callback) {
        var core = RuntimeMod.active;
        if (core != null && (Object)this == core.server.getTickManager())
            shouldTick = core.clock.permit();
    }
}
