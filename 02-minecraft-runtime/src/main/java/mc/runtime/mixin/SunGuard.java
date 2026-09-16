package mc.runtime.mixin;

import mc.runtime.*;
import net.minecraft.entity.mob.MobEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(MobEntity.class)
public abstract class SunGuard {
    @Inject(method="isAffectedByDaylight",at=@At("HEAD"),cancellable=true)
    private void daylight(CallbackInfoReturnable<Boolean> ci) {
        var c=RuntimeMod.active;if(c==null)return;
        var a=c.actors.find((MobEntity)(Object)this);
        if(a!=null&&Species.MONSTERS.contains(a.species))ci.setReturnValue(false);
    }
}
