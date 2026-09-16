package mc.camera.mixin;

import mc.camera.ClientFence;
import net.minecraft.client.render.RenderTickCounter;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(RenderTickCounter.Dynamic.class)
public abstract class FrameInterpolation {
    @Inject(method="getTickDelta",at=@At("HEAD"),cancellable=true)
    private void fence(boolean ignoreFreeze,CallbackInfoReturnable<Float> ci) {
        if(ClientFence.pending!=null)ci.setReturnValue(0f);
    }
}
