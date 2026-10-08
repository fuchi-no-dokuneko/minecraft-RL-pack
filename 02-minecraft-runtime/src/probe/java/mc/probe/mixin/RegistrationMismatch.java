package mc.probe.mixin;

import mc.runtime.*;
import com.google.gson.JsonObject;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** Opt-in incompatible Driver fixture; never shipped in the runtime artifact. */
@Mixin(value=DriverProtocol.class,remap=false)
public abstract class RegistrationMismatch {
    @Inject(method="registration",at=@At("RETURN"))
    private static void mismatch(Core core,CallbackInfoReturnable<JsonObject> ci) {
        if(Boolean.getBoolean("mc.probe.protocol_mismatch"))
            ci.getReturnValue().getAsJsonObject("contract").addProperty("version",999);
    }
}
