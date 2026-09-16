package lab.minecraft.mixin;

import lab.minecraft.Hub;
import net.minecraft.world.tick.TickManager;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(TickManager.class)
public abstract class TickGate {
    @Shadow protected boolean shouldTick;
    @Inject(method="step",at=@At("TAIL"))
    private void laboratoryBoundary(CallbackInfo ci){
        Hub h=Hub.active;
        if(h!=null&&(Object)this==h.server.getTickManager())shouldTick=h.ticks.allowAdvance();
    }
}
