package mc.camera.mixin;

import mc.camera.NativeRecorder;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.render.GameRenderer;
import net.minecraft.client.render.RenderTickCounter;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(GameRenderer.class)
public abstract class RecordRender {
    @Inject(method="render",at=@At("RETURN"))
    private void record(RenderTickCounter ticks,boolean tick,CallbackInfo ci) {
        NativeRecorder.capture(MinecraftClient.getInstance());
    }
}
