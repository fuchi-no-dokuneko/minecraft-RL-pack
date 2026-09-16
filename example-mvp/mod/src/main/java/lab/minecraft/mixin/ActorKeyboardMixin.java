package lab.minecraft.mixin;

import lab.minecraft.client.MovementKeys;
import net.minecraft.client.Keyboard;
import net.minecraft.client.MinecraftClient;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(Keyboard.class)
public abstract class ActorKeyboardMixin {
    @Inject(method="onKey(JIIII)V",at=@At("HEAD"),cancellable=true)
    private void actorMovement(long window,int key,int scan,int action,int modifiers,CallbackInfo ci){
        if(window==MinecraftClient.getInstance().getWindow().getHandle()&&
            (lab.minecraft.client.NativeKeys.key(key,scan,action)||MovementKeys.event(key,scan,action)))ci.cancel();
    }
}
