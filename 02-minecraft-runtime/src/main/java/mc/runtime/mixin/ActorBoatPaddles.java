package mc.runtime.mixin;

import mc.runtime.ActorBoats;
import net.minecraft.entity.vehicle.BoatEntity;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(BoatEntity.class)
public abstract class ActorBoatPaddles {
    @Shadow private void updatePaddles(){throw new AssertionError();}
    @Inject(method="tick",at=@At(value="INVOKE",target="Lnet/minecraft/entity/vehicle/BoatEntity;updateVelocity()V",shift=At.Shift.AFTER))
    private void serverPaddles(CallbackInfo callback) {
        var boat=(BoatEntity)(Object)this;
        if(ActorBoats.driven(boat)){ActorBoats.inputs(boat);updatePaddles();}
    }
}
