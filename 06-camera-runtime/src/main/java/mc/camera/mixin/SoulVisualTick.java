package mc.camera.mixin;

import mc.camera.SoulReplica;
import net.minecraft.entity.ExperienceOrbEntity;
import net.minecraft.entity.Entity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(ExperienceOrbEntity.class)
public abstract class SoulVisualTick {
    @Inject(method="tick",at=@At("HEAD"),cancellable=true)
    private void authoritativeSoul(CallbackInfo ci) {
        if(SoulReplica.isBound((Entity)(Object)this))ci.cancel();
    }
}
