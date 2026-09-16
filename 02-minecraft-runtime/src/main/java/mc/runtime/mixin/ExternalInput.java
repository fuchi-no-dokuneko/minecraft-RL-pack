package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.entity.mob.MobEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(MobEntity.class)
public abstract class ExternalInput {
    @Inject(method="tickNewAi",at=@At("HEAD"),cancellable=true)
    private void externalDecision(CallbackInfo callback) {
        var core=RuntimeMod.active;
        if(core==null)return;
        for(var actor:core.actors.all.values()) {
            if(actor.entity==(Object)this&&mc.runtime.CommandEffect.tick(core,actor)){callback.cancel();return;}
            if(actor.entity==(Object)this && actor.source.startsWith("EXTERNAL")) {
                core.actors.input(actor);
                callback.cancel();return;
            }
        }
    }
}
