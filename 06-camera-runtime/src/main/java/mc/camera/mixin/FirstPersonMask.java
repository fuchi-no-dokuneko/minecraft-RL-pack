package mc.camera.mixin;

import mc.camera.ClientFence;
import net.minecraft.entity.Entity;
import net.minecraft.client.render.*;
import net.minecraft.client.util.math.MatrixStack;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(WorldRenderer.class)
public abstract class FirstPersonMask {
    @Inject(method="renderEntity",at=@At("HEAD"),cancellable=true)
    private void ownBody(Entity entity,double x,double y,double z,float delta,MatrixStack matrices,
                         VertexConsumerProvider vertices,CallbackInfo ci) {
        if(entity.getUuidAsString().equals(ClientFence.hiddenEntity))ci.cancel();
    }
}
