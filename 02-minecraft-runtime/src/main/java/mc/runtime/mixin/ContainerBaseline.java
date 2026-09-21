package mc.runtime.mixin;

import mc.runtime.TerrainReset;
import net.minecraft.block.entity.BlockEntity;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(targets="net.minecraft.world.chunk.WorldChunk$DirectBlockEntityTickInvoker")
public abstract class ContainerBaseline {
    @Shadow @Final private BlockEntity blockEntity;
    @Inject(method="tick",at=@At("HEAD"))
    private void capture(CallbackInfo ci) {TerrainReset.container(blockEntity);}
}
