package mc.camera.mixin;

import mc.camera.CameraMod;

import net.minecraft.client.render.Camera;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(Camera.class)
public abstract class CameraPoseMixin {
    @Shadow protected abstract void setPos(double x,double y,double z);
    @Shadow protected abstract void setRotation(float yaw,float pitch);
    @Inject(method="update",at=@At("TAIL"))
    private void applyPose(CallbackInfo ci) {
        mc.camera.LiveView.apply(net.minecraft.client.MinecraftClient.getInstance());
        var p=CameraMod.pose;if(p==null)return;
        setPos(p.get("x").getAsDouble(),p.get("y").getAsDouble(),p.get("z").getAsDouble());
        setRotation(p.get("yaw").getAsFloat(),p.get("pitch").getAsFloat());
    }
}
