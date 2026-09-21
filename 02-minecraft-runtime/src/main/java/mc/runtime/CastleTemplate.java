package mc.runtime;

import java.util.*;
import net.minecraft.util.math.BlockPos;

public final class CastleTemplate {
    private static final com.google.gson.JsonObject METADATA=describe();
    public static com.google.gson.JsonObject metadata(){return METADATA.deepCopy();}
    private static com.google.gson.JsonObject describe() {
        var blocks=blocks();
        var bounds=Events.fields("dimension_id","minecraft:overworld");
        bounds.addProperty("xmin",blocks.stream().mapToInt(BlockPos::getX).min().orElseThrow());
        bounds.addProperty("ymin",blocks.stream().mapToInt(BlockPos::getY).min().orElseThrow());
        bounds.addProperty("zmin",blocks.stream().mapToInt(BlockPos::getZ).min().orElseThrow());
        bounds.addProperty("xmax",blocks.stream().mapToInt(BlockPos::getX).max().orElseThrow()+1);
        bounds.addProperty("ymax",blocks.stream().mapToInt(BlockPos::getY).max().orElseThrow()+1);
        bounds.addProperty("zmax",blocks.stream().mapToInt(BlockPos::getZ).max().orElseThrow()+1);
        return Events.fields("template_id","castle_smoke","placement_origin",new int[]{0,64,0},
            "ground_y",64,"entrance",new double[]{.5,64,-5.5},"center",new double[]{.5,64,.5},
            "world_bounds",bounds,"structure_count",blocks.size());
    }
    public static Set<BlockPos> blocks() {
        var blocks=new LinkedHashSet<BlockPos>();
        for(int x=-12;x<=12;x++)for(int z=-6;z<=12;z++) {
            boolean wall=Math.abs(x)==12||z==-6||z==12;
            boolean tower=Math.abs(x)>=8&&(z<=-2||z>=8);
            for(int y=64;y<76;y++) {
                if((wall||tower)&&!(z==-6&&Math.abs(x)<=1&&y<67))blocks.add(new BlockPos(x,y,z));
            }
            if(tower||wall&&(x+z)%2==0)blocks.add(new BlockPos(x,76,z));
            if(Math.abs(x)<=10&&z>=-4&&z<=10&&(Math.abs(x)>=9||z<=-3||z>=9))
                blocks.add(new BlockPos(x,76,z));
        }
        return blocks;
    }
    public static double[] start(long seed) {
        return switch((int)Math.floorMod(seed,4)) {
            case 0 -> new double[]{-2.1,-14.5};
            case 1 -> new double[]{.5,-14.5};
            case 2 -> new double[]{3.1,-14.5};
            default -> new double[]{.5,-12.5};
        };
    }
}
