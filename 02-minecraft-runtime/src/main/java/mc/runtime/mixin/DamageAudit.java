package mc.runtime.mixin;

import mc.runtime.*;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.damage.DamageSource;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import java.util.ArrayDeque;

@Mixin(LivingEntity.class)
public abstract class DamageAudit {
    @Unique private final ArrayDeque<float[]> mc$before=new ArrayDeque<>();
    @ModifyVariable(method="damage",at=@At("HEAD"),argsOnly=true)
    private float bonus(float amount,DamageSource source,float original) {
        var c=RuntimeMod.active;return c==null||!c.ready?amount:NightBonus.damage(c,source,amount);
    }
    @Inject(method="damage",at=@At("HEAD"))
    private void begin(DamageSource source,float amount,CallbackInfoReturnable<Boolean> ci) {
        var self=(LivingEntity)(Object)this;mc$before.push(new float[]{self.getHealth(),self.getAbsorptionAmount()});
    }
    @Inject(method="damage",at=@At("RETURN"))
    private void end(DamageSource source,float amount,CallbackInfoReturnable<Boolean> ci) {
        var before=mc$before.pop();var c=RuntimeMod.active;
        if(c!=null&&c.ready)c.damage.record((LivingEntity)(Object)this,source,before[0],before[1]);
    }
}
