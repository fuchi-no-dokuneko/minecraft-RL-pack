package mc.probe.mixin;

import mc.probe.*;
import net.minecraft.block.BlockState;
import net.minecraft.world.chunk.WorldChunk;
import net.minecraft.util.math.BlockPos;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(WorldChunk.class)
public abstract class BlockMutation {
    @Inject(method="setBlockState",at=@At("RETURN"))
    private void change(BlockPos p,BlockState after,boolean moved,CallbackInfoReturnable<BlockState> ci) {
        if(ci.getReturnValue()!=null)Changes.record(p,ci.getReturnValue(),after,"mutation","moved",moved);
    }
}
