package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.server.world.ServerChunkLoadingManager;
import net.minecraft.world.chunk.Chunk;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(ServerChunkLoadingManager.class)
public abstract class RecoverySave {
    @Inject(method="save(Lnet/minecraft/world/chunk/Chunk;)Z",at=@At("HEAD"))
    private void beforeChunkSave(Chunk chunk,CallbackInfoReturnable<Boolean> ci) {
        var c=RuntimeMod.active;
        if(c!=null&&(c.ready||c.boundary.failed)&&chunk.needsSaving())c.recovery.sync();
    }
}
