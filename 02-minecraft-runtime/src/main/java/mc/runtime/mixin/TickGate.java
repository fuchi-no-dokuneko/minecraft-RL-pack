package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.world.tick.TickManager;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import net.minecraft.entity.Entity;
import mc.runtime.HumanPlayer;

@Mixin(TickManager.class)
public abstract class TickGate {
    @Shadow protected boolean shouldTick;
    @Inject(method="step", at=@At("TAIL"))
    private void simulationQuota(CallbackInfo callback) {
        var core = RuntimeMod.active;
        if (core != null && (Object)this == core.server.getTickManager())
            shouldTick = core.clock.permit();
    }
    @Inject(method="shouldSkipTick",at=@At("HEAD"),cancellable=true)
    private void actorQuota(Entity entity,CallbackInfoReturnable<Boolean> result) {
        var core=RuntimeMod.active;
        if(core!=null&&(Object)this==core.server.getTickManager()&&!shouldTick&&mcActorTree(entity))result.setReturnValue(true);
    }
    @Unique private static boolean mcActorTree(Entity entity) {
        if(entity instanceof HumanPlayer)return true;
        for(var passenger:entity.getPassengerList())if(mcActorTree(passenger))return true;
        return false;
    }
}
