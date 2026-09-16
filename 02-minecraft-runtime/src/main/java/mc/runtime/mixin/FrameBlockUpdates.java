package mc.runtime.mixin;

import mc.runtime.FrameChunks;
import net.minecraft.block.BlockState;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(ServerWorld.class)
public abstract class FrameBlockUpdates {
    @Inject(method="updateListeners",at=@At("TAIL"))
    private void changed(BlockPos pos,BlockState before,BlockState after,int flags,CallbackInfo ci) {
        FrameChunks.changed((ServerWorld)(Object)this,pos);
    }
}
