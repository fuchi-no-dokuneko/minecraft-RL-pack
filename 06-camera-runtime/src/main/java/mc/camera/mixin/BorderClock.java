package mc.camera.mixin;

import mc.camera.ClientFence;
import net.minecraft.client.render.WorldRenderer;
import net.minecraft.util.Util;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

@Mixin(WorldRenderer.class)
public abstract class BorderClock {
    @Redirect(method="renderWorldBorder",at=@At(value="INVOKE",
        target="Lnet/minecraft/util/Util;getMeasuringTimeMs()J"))
    private long simulationTime() {
        var fence=ClientFence.pending;
        return fence==null?Util.getMeasuringTimeMs():fence.get("tick").getAsLong()*50L;
    }
}
