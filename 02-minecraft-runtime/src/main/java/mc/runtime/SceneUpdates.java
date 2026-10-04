package mc.runtime;

import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockBox;

public final class SceneUpdates {
    public static void clear(ServerWorld world) {
        java.util.Arrays.fill(((mc.runtime.mixin.PathCacheReset)world.getPathNodeTypeCache()).entries(),null);
        var r=WorldSettings.region(RuntimeMod.active.rules,"world_region");
        var box=new BlockBox(r.xmin(),world.getBottomY(),r.zmin(),r.xmax()-1,world.getTopY()-1,r.zmax()-1);
        world.getBlockTickScheduler().clearNextTicks(box);
        world.getFluidTickScheduler().clearNextTicks(box);
        world.clearUpdatesInArea(box);
    }
}
