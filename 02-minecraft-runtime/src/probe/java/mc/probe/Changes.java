package mc.probe;

import net.minecraft.block.BlockState;
import net.minecraft.util.math.BlockPos;
import java.util.*;

public final class Changes {
    public static void record(BlockPos p,BlockState before,BlockState after,String kind,String flag,Object value) {
        if(Trace.recording&&p.getX()>=-14&&p.getX()<=-6&&p.getY()>=63&&p.getY()<=66&&Math.abs(p.getZ())<=15)
            Trace.events.add(Map.of("kind",kind,"position",List.of(p.getX(),p.getY(),p.getZ()),
                "before",Trace.state(before),"after",Trace.state(after),flag,value));
    }
}
