package mc.probe;

import mc.runtime.Core;
import net.minecraft.block.Blocks;
import net.minecraft.util.math.BlockPos;
import java.util.*;

final class PlayerArena {
    static List<Object> prepare(Core c,String kind) {
        var w=c.server.getOverworld();
        for(int x=-14;x<=14;x++)for(int z=-14;z<=-11;z++)for(int y=64;y<=75;y++)
            w.setBlockState(new BlockPos(x,y,z),Blocks.AIR.getDefaultState(),2);
        if(kind.equals("wall"))for(int y=64;y<67;y++)for(int z=-14;z<=-11;z++)
            w.setBlockState(new BlockPos(-10,y,z),Blocks.STONE.getDefaultState(),2);
        var blocks=new ArrayList<Object>();
        for(int x:new int[]{-13,-10,-7})blocks.add(Map.of("x",x,"y",64,"z",-13,"block",
            net.minecraft.registry.Registries.BLOCK.getId(w.getBlockState(new BlockPos(x,64,-13)).getBlock()).toString()));
        return blocks;
    }
}
