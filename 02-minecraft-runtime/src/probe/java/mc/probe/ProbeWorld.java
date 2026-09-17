package mc.probe;

import mc.probe.mixin.EntityAccess;
import net.minecraft.block.Blocks;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.*;
import net.minecraft.world.GameRules;

public final class ProbeWorld {
    public static void load(ServerWorld w) {
        for(int x=-1;x<=0;x++)for(int z=-1;z<=0;z++)w.setChunkForced(x,z,true);
        w.getGameRules().get(GameRules.DO_MOB_SPAWNING).set(false,w.getServer());
        w.getGameRules().get(GameRules.DO_DAYLIGHT_CYCLE).set(false,w.getServer());
        w.getGameRules().get(GameRules.RANDOM_TICK_SPEED).set(0,w.getServer());
    }
    public static boolean ready(ServerWorld w) {
        for(int x=-1;x<=0;x++)for(int z=-1;z<=0;z++)
            if(!((EntityAccess)w).entities().isLoaded(ChunkPos.toLong(x,z)))return false;
        return true;
    }
    public static void build(ServerWorld w) {
        for(int x=-16;x<16;x++)for(int z=-16;z<16;z++) {
            for(int y=58;y<64;y++)w.setBlockState(new BlockPos(x,y,z),Blocks.STONE.getDefaultState(),2);
            for(int y=64;y<86;y++)w.setBlockState(new BlockPos(x,y,z),Blocks.AIR.getDefaultState(),2);
        }
        var box=new BlockBox(-16,w.getBottomY(),-16,15,w.getTopY()-1,15);
        w.getBlockTickScheduler().clearNextTicks(box);w.getFluidTickScheduler().clearNextTicks(box);w.clearUpdatesInArea(box);
        Circuits.build(w);
    }
}
