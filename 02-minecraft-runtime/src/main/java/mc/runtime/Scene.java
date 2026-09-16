package mc.runtime;

import net.minecraft.server.world.ServerWorld;
import net.minecraft.block.Blocks;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.GameRules;
import java.util.*;

public final class Scene {
    public static final Set<BlockPos> structure = new LinkedHashSet<>();
    private static void add(int x, int y, int z) { structure.add(new BlockPos(x,y,z)); }
    public static void build(ServerWorld world) {
        for (int x=-1;x<=0;x++) for(int z=-1;z<=0;z++) world.setChunkForced(x,z,true);
        world.getGameRules().get(GameRules.DO_MOB_SPAWNING).set(false,world.getServer());
        world.getGameRules().get(GameRules.DO_DAYLIGHT_CYCLE).set(false,world.getServer());
        world.setSpawnPos(new BlockPos(0,64,-15),0);
        world.getWorldBorder().setCenter(0,0); world.getWorldBorder().setSize(32);
        structure.clear();
        for(int x=-12;x<=12;x++) for(int z=-12;z<=12;z++) {
            if(Math.abs(x)==12 || Math.abs(z)==12)
                for(int y=64;y<72;y++) if(!(z==-12 && Math.abs(x)<=1 && y<67)) add(x,y,z);
            if(Math.abs(x)>=8 && Math.abs(z)>=8)
                for(int y=64;y<76;y++) add(x,y,z);
            if((Math.abs(x)==12 || Math.abs(z)==12) && (x+z)%2==0) add(x,72,z);
            if(Math.max(Math.abs(x),Math.abs(z))<=10 && Math.max(Math.abs(x),Math.abs(z))>=9)
                add(x,72,z);
            if(Math.abs(x)<=6 && z>=3 && z<=9) add(x,73,z);
        }
        for(int x=-16;x<16;x++) for(int z=-16;z<16;z++) {
            for(int y=58;y<64;y++) world.setBlockState(new BlockPos(x,y,z),
                (y==58?Blocks.BEDROCK:Blocks.STONE).getDefaultState(),2);
            for(int y=64;y<80;y++) world.setBlockState(new BlockPos(x,y,z),
                Blocks.AIR.getDefaultState(),2);
        }
        for(var pos:structure) world.setBlockState(pos,Blocks.STONE_BRICKS.getDefaultState(),2);
    }
}
