package mc.runtime.mixin;

import mc.runtime.LightingWork;
import net.minecraft.server.world.ServerLightingProvider;
import java.util.function.IntSupplier;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(ServerLightingProvider.class)
public abstract class LightingQueue implements LightingWork.Access {
    @Unique private final LightingWork mc$lighting=new LightingWork();
    public LightingWork lightingWork(){return mc$lighting;}
    @Inject(method="enqueue(IILjava/util/function/IntSupplier;Lnet/minecraft/server/world/ServerLightingProvider$Stage;Ljava/lang/Runnable;)V",at=@At("HEAD"))
    private void queued(int x,int z,IntSupplier priority,@Coerce Object stage,Runnable task,CallbackInfo ci) {
        mc$lighting.queued(x,z);
    }
}
