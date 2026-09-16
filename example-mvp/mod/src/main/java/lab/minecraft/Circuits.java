package lab.minecraft;

import net.minecraft.block.*;
import net.minecraft.block.enums.BlockFace;
import net.minecraft.util.math.*;

public final class Circuits {
    public static void build(Hub h){
        build(h.world());
    }
    public static void build(net.minecraft.server.world.ServerWorld world){
        for(int i=0;i<5;i++){
            int z=10+i*2;
            for(int x=-7;x<=4;x++){
                world.setBlockState(new BlockPos(x,-61,z),Blocks.STONE.getDefaultState(),3);world.setBlockState(new BlockPos(x,-60,z),Blocks.AIR.getDefaultState(),3);
            }
            world.setBlockState(new BlockPos(-6,-60,z),Blocks.LEVER.getDefaultState()
                .with(LeverBlock.FACE,BlockFace.FLOOR).with(LeverBlock.FACING,Direction.EAST),3);
            world.setBlockState(new BlockPos(-5,-60,z),Blocks.REDSTONE_WIRE.getDefaultState(),3);
            BlockState component=switch(i){
                case 1 -> Blocks.REPEATER.getDefaultState().with(RepeaterBlock.FACING,Direction.WEST).with(RepeaterBlock.DELAY,2);
                case 2 -> Blocks.COMPARATOR.getDefaultState().with(ComparatorBlock.FACING,Direction.WEST);
                case 3 -> Blocks.OBSERVER.getDefaultState().with(ObserverBlock.FACING,Direction.WEST);
                default -> Blocks.REDSTONE_WIRE.getDefaultState();
            };
            world.setBlockState(new BlockPos(-4,-60,z),component,3);
            world.setBlockState(new BlockPos(-3,-60,z),Blocks.REDSTONE_WIRE.getDefaultState(),3);
            if(i==4){
                world.setBlockState(new BlockPos(-2,-60,z),Blocks.PISTON.getDefaultState().with(PistonBlock.FACING,Direction.EAST),3);
                world.setBlockState(new BlockPos(-1,-60,z),Blocks.STONE.getDefaultState(),3);
            }else world.setBlockState(new BlockPos(-2,-60,z),Blocks.REDSTONE_LAMP.getDefaultState(),3);
        }
    }
}
