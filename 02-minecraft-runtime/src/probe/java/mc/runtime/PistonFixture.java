package mc.runtime;

import mc.runtime.mixin.BlockEventAccess;
import net.minecraft.block.Blocks;
import net.minecraft.state.property.Properties;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.*;
import java.util.*;

public final class PistonFixture {
    static final BlockPos P=new BlockPos(10,70,10);
    public static void build(ServerWorld world) {
        for(int x=9;x<14;x++)for(int z=9;z<12;z++)for(int y=70;y<74;y++)
            world.setBlockState(new BlockPos(x,y,z),Blocks.AIR.getDefaultState(),2);
        world.clearUpdatesInArea(new BlockBox(9,70,9,13,73,11));
        world.setBlockState(P,Blocks.PISTON.getDefaultState().with(Properties.FACING,Direction.EAST),2);
        world.setBlockState(P.east(),Blocks.STONE.getDefaultState(),2);
        world.setBlockState(P.west(),Blocks.REDSTONE_BLOCK.getDefaultState(),3);
    }
    public static Map<String,Object> read(ServerWorld world) {
        var events=((BlockEventAccess)world).pendingBlockEvents().stream().filter(e->e.pos().equals(P))
            .map(e->Map.of("type",e.type(),"data",e.data())).toList();
        return Map.of("base",world.getBlockState(P).toString(),"extended",world.getBlockState(P).get(Properties.EXTENDED),
            "front",world.getBlockState(P.east()).toString(),"far",world.getBlockState(P.east(2)).toString(),"events",events);
    }
}
