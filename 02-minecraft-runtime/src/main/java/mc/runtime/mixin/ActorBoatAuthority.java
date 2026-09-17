package mc.runtime.mixin;

import mc.runtime.ActorBoats;
import net.minecraft.entity.Entity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(Entity.class)
public abstract class ActorBoatAuthority {
    @Inject(method="isLogicalSideForUpdatingMovement",at=@At("HEAD"),cancellable=true)
    private void serverActor(CallbackInfoReturnable<Boolean> result) {
        if(ActorBoats.driven((Entity)(Object)this))result.setReturnValue(true);
    }
}
