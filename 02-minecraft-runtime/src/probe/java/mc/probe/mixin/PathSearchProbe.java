package mc.probe.mixin;

import mc.probe.PathSearch;
import net.minecraft.entity.ai.pathing.*;
import net.minecraft.entity.mob.MobEntity;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.chunk.ChunkCache;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import java.util.Set;

@Mixin(PathNodeNavigator.class)
public abstract class PathSearchProbe {
    @Inject(method="findPathToAny(Lnet/minecraft/world/chunk/ChunkCache;Lnet/minecraft/entity/mob/MobEntity;Ljava/util/Set;FIF)Lnet/minecraft/entity/ai/pathing/Path;",at=@At("HEAD"))
    private void begin(ChunkCache world,MobEntity mob,Set<BlockPos> targets,float range,int distance,float multiplier,CallbackInfoReturnable<Path> ci) {
        PathSearch.begin(mob,targets,range,distance,multiplier);
    }
    @Redirect(method="findPathToAny(Lnet/minecraft/util/profiler/Profiler;Lnet/minecraft/entity/ai/pathing/PathNode;Ljava/util/Map;FIF)Lnet/minecraft/entity/ai/pathing/Path;",
        at=@At(value="INVOKE",target="Lnet/minecraft/entity/ai/pathing/PathNodeMaker;getSuccessors([Lnet/minecraft/entity/ai/pathing/PathNode;Lnet/minecraft/entity/ai/pathing/PathNode;)I"))
    private int expand(PathNodeMaker maker,PathNode[] nodes,PathNode from) {
        int count=maker.getSuccessors(nodes,from);PathSearch.expand(from,nodes,count);return count;
    }
    @Inject(method="findPathToAny(Lnet/minecraft/world/chunk/ChunkCache;Lnet/minecraft/entity/mob/MobEntity;Ljava/util/Set;FIF)Lnet/minecraft/entity/ai/pathing/Path;",at=@At("RETURN"))
    private void end(ChunkCache world,MobEntity mob,Set<BlockPos> targets,float range,int distance,float multiplier,CallbackInfoReturnable<Path> ci) {
        PathSearch.end(ci.getReturnValue());
    }
}
