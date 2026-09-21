package mc.camera.mixin;

import mc.camera.TntReplica;
import net.minecraft.entity.TntEntity;
import net.minecraft.entity.Entity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(TntEntity.class)
public abstract class TntVisualTick {
    @Inject(method="tick",at=@At("HEAD"),cancellable=true)
    private void authoritativeTnt(CallbackInfo ci) {
        if(TntReplica.isBound((Entity)(Object)this))ci.cancel();
    }
}
