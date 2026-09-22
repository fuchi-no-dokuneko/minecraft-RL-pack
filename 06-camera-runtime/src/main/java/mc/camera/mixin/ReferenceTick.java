package mc.camera.mixin;

import mc.camera.PlayerReference;
import net.minecraft.client.network.ClientPlayerEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(ClientPlayerEntity.class)
public abstract class ReferenceTick {
    @Inject(method="tick",at=@At("HEAD"),cancellable=true)
    private void permit(CallbackInfo ci) {
        if(!Boolean.getBoolean("camera.reference"))return;
        if(!PlayerReference.running)ci.cancel();else PlayerReference.frame=true;
    }
}
