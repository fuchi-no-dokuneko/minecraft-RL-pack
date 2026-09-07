package lab.minecraft;

import java.util.*;
import net.minecraft.util.math.BlockPos;

public final class RenderProbes {
    public static List<Object> get(Hub h){
        List<Object> result=new ArrayList<>();
        int[][] positions={{-5,-60,-5},{10,-60,-5},{0,-61,4},{0,-60,9},{7,-60,2},{8,-60,2}};
        for(var p:positions){
            var pos=new BlockPos(p[0],p[1],p[2]);
            result.add(Map.of("x",p[0],"y",p[1],"z",p[2],"state",h.world().getBlockState(pos).toString()));
        }
        return result;
    }
}
