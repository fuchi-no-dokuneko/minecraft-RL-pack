package mc.probe;

import mc.runtime.Core;
import net.minecraft.block.Blocks;
import net.minecraft.util.math.BlockPos;
import java.util.*;

final class PlayerArena {
    static boolean water(String kind){return kind.equals("swim")||kind.equals("dive");}
    static void input(mc.runtime.ActorState actor,String kind) {
        actor.dx=kind.equals("fall")||kind.equals("dive")?0:kind.equals("backward_sprint")?-1:1;
        actor.dz=kind.equals("diagonal")?1:0;
        if(actor.dz!=0){actor.dx/=Math.sqrt(2);actor.dz/=Math.sqrt(2);}
        actor.jump=kind.equals("jump");actor.sprint=kind.contains("sprint")||kind.equals("swim");
        actor.sneak=kind.equals("sneak")||kind.equals("dive");mc.runtime.RuntimeMod.active.actors.input(actor);
    }
    static List<Object> prepare(Core c,String kind) {
        var w=c.server.getOverworld();
        for(int x=-14;x<=14;x++)for(int z=-14;z<=14;z++)for(int y=64;y<=75;y++)
            w.setBlockState(new BlockPos(x,y,z),(water(kind)&&y<=67?Blocks.WATER:Blocks.AIR).getDefaultState(),2);
        if(kind.equals("wall"))for(int y=64;y<67;y++)for(int z=-14;z<=-11;z++)
            w.setBlockState(new BlockPos(-10,y,z),Blocks.STONE.getDefaultState(),2);
        var blocks=new ArrayList<Object>();
        for(int x:new int[]{-13,-10,-7})blocks.add(Map.of("x",x,"y",64,"z",-13,"block",
            net.minecraft.registry.Registries.BLOCK.getId(w.getBlockState(new BlockPos(x,64,-13)).getBlock()).toString()));
        return blocks;
    }
}
