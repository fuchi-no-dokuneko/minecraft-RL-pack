package lab.minecraft.gametest;

import net.minecraft.block.*;
import net.minecraft.block.enums.BlockFace;
import net.minecraft.test.TestContext;
import net.minecraft.util.math.*;

public final class CircuitCase {
    public static void run(TestContext c,int kind){
        for(int x=0;x<=6;x++)c.setBlockState(x,1,0,Blocks.STONE);
        var lever=Blocks.LEVER.getDefaultState().with(LeverBlock.FACE,BlockFace.FLOOR).with(LeverBlock.FACING,Direction.EAST);
        c.setBlockState(0,2,0,lever);c.setBlockState(1,2,0,Blocks.REDSTONE_WIRE);
        BlockState component=switch(kind){
            case 1->Blocks.REPEATER.getDefaultState().with(RepeaterBlock.FACING,Direction.WEST).with(RepeaterBlock.DELAY,2);
            case 2->Blocks.COMPARATOR.getDefaultState().with(ComparatorBlock.FACING,Direction.WEST);
            case 3->Blocks.OBSERVER.getDefaultState().with(ObserverBlock.FACING,Direction.WEST);
            default->Blocks.REDSTONE_WIRE.getDefaultState();
        };
        c.setBlockState(2,2,0,component);c.setBlockState(3,2,0,Blocks.REDSTONE_WIRE);
        c.setBlockState(4,2,0,kind==4?Blocks.PISTON.getDefaultState().with(PistonBlock.FACING,Direction.EAST):Blocks.REDSTONE_LAMP.getDefaultState());
        if(kind==4)c.setBlockState(5,2,0,Blocks.STONE);
        c.runAtTick(1,()->c.setBlockState(0,2,0,lever.with(LeverBlock.POWERED,true)));
        c.runAtTick(6,()->{
            if(kind==4){c.expectBlockProperty(new BlockPos(4,2,0),PistonBlock.EXTENDED,true);c.expectBlock(Blocks.STONE,6,2,0);}
            else c.expectBlockProperty(new BlockPos(4,2,0),RedstoneLampBlock.LIT,true);
            c.complete();
        });
    }
}
