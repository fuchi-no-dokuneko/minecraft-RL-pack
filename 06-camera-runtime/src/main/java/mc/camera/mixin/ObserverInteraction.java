package mc.camera.mixin;

import mc.camera.InputChannel;
import net.minecraft.client.MinecraftClient;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.*;

@Mixin(MinecraftClient.class)
public abstract class ObserverInteraction {
    @Inject(method="doAttack",at=@At("HEAD"),cancellable=true)
    private void actorAttack(CallbackInfoReturnable<Boolean> ci){if(InputChannel.active())ci.setReturnValue(false);}
    @Inject(method={"doItemUse","doItemPick"},at=@At("HEAD"),cancellable=true)
    private void actorUse(CallbackInfo ci){if(InputChannel.active())ci.cancel();}
    @Inject(method="handleBlockBreaking",at=@At("HEAD"),cancellable=true)
    private void actorBreak(boolean breaking,CallbackInfo ci){if(InputChannel.active())ci.cancel();}
}
