package mc.runtime.mixin;

import mc.runtime.EffectEvidence;
import com.google.gson.JsonObject;
import net.minecraft.entity.effect.StatusEffectInstance;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.*;

@Mixin(StatusEffectInstance.class)
public abstract class EffectIdentity implements EffectEvidence {
    @Shadow private StatusEffectInstance hiddenEffect;
    @Shadow private int amplifier;
    @Shadow private int duration;
    @Unique private JsonObject mc$origin;
    @Unique private boolean mc$adopt;
    public JsonObject mc$origin(){return mc$origin;}
    public void mc$origin(JsonObject value){mc$origin=value==null?null:value.deepCopy();}
    public StatusEffectInstance mc$hidden(){return hiddenEffect;}
    @Inject(method="copyFrom",at=@At("TAIL"))
    private void copy(StatusEffectInstance other,CallbackInfo ci) {
        mc$origin(((EffectEvidence)other).mc$origin());
    }
    @Inject(method="upgrade",at=@At("HEAD"))
    private void before(StatusEffectInstance other,CallbackInfoReturnable<Boolean> ci) {
        mc$adopt=other.getAmplifier()>amplifier||other.getAmplifier()==amplifier&&duration!=-1&&
            (duration<other.getDuration()||other.isInfinite());
    }
    @Inject(method="upgrade",at=@At("RETURN"))
    private void after(StatusEffectInstance other,CallbackInfoReturnable<Boolean> ci) {
        if(mc$adopt)mc$origin(((EffectEvidence)other).mc$origin());
    }
}
