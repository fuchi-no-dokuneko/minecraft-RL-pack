package lab.minecraft.gametest;

import lab.minecraft.*;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.block.LeverBlock;
import net.minecraft.test.TestContext;
import net.minecraft.util.math.BlockPos;

public final class ReferenceCase {
    private static TestContext context;
    private static long start;
    public static void init(){
        ServerTickEvents.START_WORLD_TICK.register(world->{
            if(context==null||world!=context.getWorld())return;
            long at=world.getTime()-start;
            if(at==0||at==12||at==24||at==36)for(int z=10;z<=18;z+=2){
                var p=new BlockPos(-6,-60,z);var state=world.getBlockState(p);
                world.setBlockState(p,state.with(LeverBlock.POWERED,at%24==0),3);
                world.updateNeighbors(p,state.getBlock());world.updateNeighbors(p.down(),state.getBlock());
            }
        });
        ServerTickEvents.END_SERVER_TICK.register(server->{
            if(context==null||context.getWorld().getTime()==start)return;
            var world=context.getWorld();ReferenceTrace.capture(world,start);
            if(world.getTime()-start>=48){ReferenceTrace.save();context.complete();context=null;}
        });
    }
    public static void run(TestContext c){
        if(Hub.active!=null)throw new AssertionError("REFERENCE_HAS_TICK_CONTROLLER");
        var world=c.getWorld();
        for(int x=-1;x<=1;x++)for(int z=-1;z<=1;z++)world.setChunkForced(x,z,true);
        Circuits.build(world);
        c.runAtTick(20,()->{context=c;start=world.getTime();ReferenceTrace.begin(world,start);});
    }
}
