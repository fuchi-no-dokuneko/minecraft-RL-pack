package mc.probe.mixin;

import mc.runtime.HumanPlayer;
import mc.probe.PlayerFixture;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(value=HumanPlayer.class,remap=false)
public abstract class HumanProbeInput {
    @Inject(method="simulate",at=@At("HEAD"))
    private void apply(CallbackInfo ci) {
        if(Boolean.getBoolean("mc.probe.player"))PlayerFixture.input((HumanPlayer)(Object)this);
    }
}
