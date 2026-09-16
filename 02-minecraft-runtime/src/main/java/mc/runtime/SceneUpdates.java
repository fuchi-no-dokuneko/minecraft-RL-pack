package mc.runtime;

import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockBox;

public final class SceneUpdates {
    public static void clear(ServerWorld world) {
        var box=new BlockBox(-16,world.getBottomY(),-16,15,world.getTopY()-1,15);
        world.getBlockTickScheduler().clearNextTicks(box);
        world.getFluidTickScheduler().clearNextTicks(box);
        world.clearUpdatesInArea(box);
    }
}
