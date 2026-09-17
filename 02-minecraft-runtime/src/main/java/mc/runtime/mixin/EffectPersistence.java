package mc.runtime.mixin;

import mc.runtime.EffectNbt;
import net.minecraft.entity.effect.StatusEffectInstance;
import net.minecraft.nbt.*;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(StatusEffectInstance.class)
public abstract class EffectPersistence {
    @Inject(method="writeNbt",at=@At("RETURN"))
    private void save(CallbackInfoReturnable<NbtElement> ci) {
        if(ci.getReturnValue() instanceof NbtCompound n)
            n.put("mc_effect_evidence",EffectNbt.write((StatusEffectInstance)(Object)this));
    }
    @Inject(method="fromNbt",at=@At("RETURN"))
    private static void load(NbtCompound n,CallbackInfoReturnable<StatusEffectInstance> ci) {
        if(ci.getReturnValue()!=null&&n.contains("mc_effect_evidence"))
            EffectNbt.read(ci.getReturnValue(),n.getCompound("mc_effect_evidence"));
    }
}
