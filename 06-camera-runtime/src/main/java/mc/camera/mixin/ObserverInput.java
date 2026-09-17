package mc.camera.mixin;

import mc.camera.InputChannel;
import net.minecraft.client.input.KeyboardInput;
import net.minecraft.client.input.Input;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(KeyboardInput.class)
public abstract class ObserverInput extends Input {
    @Inject(method="tick",at=@At("TAIL"))
    private void neutralObserver(boolean slow,float factor,CallbackInfo ci) {
        if(!InputChannel.active()&&!mc.camera.FreeView.active)return;
        movementForward=movementSideways=0;jumping=sneaking=false;
        pressingForward=pressingBack=pressingLeft=pressingRight=false;
    }
}
