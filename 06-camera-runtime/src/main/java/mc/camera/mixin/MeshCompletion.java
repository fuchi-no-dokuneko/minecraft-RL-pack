package mc.camera.mixin;

import mc.camera.MeshReady;
import net.minecraft.client.render.chunk.BlockBufferAllocatorStorage;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import java.util.concurrent.CompletableFuture;

@Mixin(targets="net.minecraft.client.render.chunk.ChunkBuilder$BuiltChunk$RebuildTask")
public abstract class MeshCompletion implements MeshReady {
    @Unique private volatile CompletableFuture<?> mcCompletion;
    @Inject(method="run",at=@At("RETURN"))
    private void completed(BlockBufferAllocatorStorage buffers,CallbackInfoReturnable<CompletableFuture<?>> ci) {
        mcCompletion=ci.getReturnValue();
    }
    public boolean mcMeshReady() {
        return mcCompletion!=null&&mcCompletion.isDone()&&!mcCompletion.isCompletedExceptionally();
    }
}
