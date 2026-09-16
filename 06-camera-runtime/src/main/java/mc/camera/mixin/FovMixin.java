package mc.camera.mixin;

import mc.camera.CameraMod;

import net.minecraft.client.render.GameRenderer;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(GameRenderer.class)
public abstract class FovMixin {
    @Inject(method="getFov",at=@At("HEAD"),cancellable=true)
    private void configuredFov(CallbackInfoReturnable<Double> callback) {
        if(CameraMod.pose!=null)callback.setReturnValue(CameraMod.pose.get("fov").getAsDouble());
    }
}
