package mc.probe.mixin;

import mc.probe.Trace;
import net.minecraft.block.BlockState;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(ServerWorld.class)
public abstract class BlockTrace {
    @Inject(method="updateListeners",at=@At("TAIL"))
    private void change(BlockPos p,BlockState before,BlockState after,int flags,CallbackInfo ci) {
        mc.probe.Changes.record(p,before,after,"notification","flags",flags);
    }
}
