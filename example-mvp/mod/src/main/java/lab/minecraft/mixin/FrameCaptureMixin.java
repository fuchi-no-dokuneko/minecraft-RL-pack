package lab.minecraft.mixin;

import lab.minecraft.client.Capture;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.render.GameRenderer;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(GameRenderer.class)
public abstract class FrameCaptureMixin {
    @Inject(method="render",at=@At("TAIL"))
    private void completedFrame(CallbackInfo ci){Capture.frame(MinecraftClient.getInstance());}
}
