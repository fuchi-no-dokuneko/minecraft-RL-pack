package mc.camera.mixin;

import mc.camera.MeshReady;
import net.minecraft.client.render.chunk.ChunkBuilder;
import net.minecraft.client.render.chunk.ChunkRendererRegionBuilder;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(ChunkBuilder.BuiltChunk.class)
public abstract class MeshState implements MeshReady {
    @Unique private MeshReady mcTask;
    @Inject(method="createRebuildTask",at=@At("RETURN"))
    private void created(ChunkRendererRegionBuilder builder,CallbackInfoReturnable<Object> ci) {
        mcTask=(MeshReady)ci.getReturnValue();
    }
    public boolean mcMeshReady(){return mcTask==null||mcTask.mcMeshReady();}
}
