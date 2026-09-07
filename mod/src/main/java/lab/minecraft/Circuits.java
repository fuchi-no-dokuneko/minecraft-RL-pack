package lab.minecraft;

import net.minecraft.block.*;
import net.minecraft.block.enums.WallMountLocation;
import net.minecraft.util.math.*;

public final class Circuits {
    public static void build(Hub h){
        for(int i=0;i<5;i++){
            int z=10+i*2;
            for(int x=-7;x<=4;x++){
                Scene.put(h,x,-61,z,Blocks.STONE);Scene.put(h,x,-60,z,Blocks.AIR);
            }
            h.world().setBlockState(new BlockPos(-6,-60,z),Blocks.LEVER.getDefaultState()
                .with(LeverBlock.FACE,WallMountLocation.FLOOR).with(LeverBlock.FACING,Direction.EAST),3);
            Scene.put(h,-5,-60,z,Blocks.REDSTONE_WIRE);
            BlockState component=switch(i){
                case 1 -> Blocks.REPEATER.getDefaultState().with(RepeaterBlock.FACING,Direction.WEST).with(RepeaterBlock.DELAY,2);
                case 2 -> Blocks.COMPARATOR.getDefaultState().with(ComparatorBlock.FACING,Direction.WEST);
                case 3 -> Blocks.OBSERVER.getDefaultState().with(ObserverBlock.FACING,Direction.WEST);
                default -> Blocks.REDSTONE_WIRE.getDefaultState();
            };
            h.world().setBlockState(new BlockPos(-4,-60,z),component,3);
            Scene.put(h,-3,-60,z,Blocks.REDSTONE_WIRE);
            if(i==4){
                h.world().setBlockState(new BlockPos(-2,-60,z),Blocks.PISTON.getDefaultState().with(PistonBlock.FACING,Direction.EAST),3);
                Scene.put(h,-1,-60,z,Blocks.STONE);
            }else Scene.put(h,-2,-60,z,Blocks.REDSTONE_LAMP);
        }
    }
}
