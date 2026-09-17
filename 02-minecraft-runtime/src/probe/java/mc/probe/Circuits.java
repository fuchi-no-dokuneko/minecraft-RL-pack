package mc.probe;

import net.minecraft.block.*;
import net.minecraft.block.enums.BlockFace;
import net.minecraft.block.entity.ChestBlockEntity;
import net.minecraft.item.*;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.*;
import java.util.*;

public final class Circuits {
    public static final List<String> NAMES=List.of("lamp","repeater","comparator","observer","piston","sticky_piston");
    public static BlockPos pos(int row,int x){return new BlockPos(x,64,-13+row*5);}
    static void set(ServerWorld w,int row,int x,BlockState state){w.setBlockState(pos(row,x),state,3);}
    public static void build(ServerWorld w) {
        for(int r=0;r<6;r++) {
            set(w,r,-12,Blocks.LEVER.getDefaultState().with(LeverBlock.FACE,BlockFace.FLOOR));
            set(w,r,-11,Blocks.REDSTONE_WIRE.getDefaultState());
            set(w,r,-10,Blocks.REDSTONE_LAMP.getDefaultState());
        }
        set(w,1,-11,Blocks.REPEATER.getDefaultState().with(RepeaterBlock.FACING,Direction.WEST).with(RepeaterBlock.DELAY,3));
        set(w,2,-12,Blocks.CHEST.getDefaultState());
        set(w,2,-11,Blocks.COMPARATOR.getDefaultState().with(ComparatorBlock.FACING,Direction.WEST));
        set(w,3,-12,Blocks.STONE.getDefaultState());
        set(w,3,-11,Blocks.OBSERVER.getDefaultState().with(ObserverBlock.FACING,Direction.WEST));
        for(int r=4;r<6;r++) {
            set(w,r,-10,(r==4?Blocks.PISTON:Blocks.STICKY_PISTON).getDefaultState().with(PistonBlock.FACING,Direction.EAST));
            set(w,r,-9,Blocks.STONE.getDefaultState());
        }
    }
    public static void input(ServerWorld w,int tick) {
        if(!Set.of(1,15,30,45,60,75).contains(tick))return;
        boolean on=tick==1||tick==30||tick==60;
        for(int r:new int[]{0,1,4,5}) {
            var p=pos(r,-12);var state=w.getBlockState(p);
            ((LeverBlock)state.getBlock()).togglePower(state,w,p,null);
        }
        set(w,3,-12,(on?Blocks.DIRT:Blocks.STONE).getDefaultState());
        var chest=(ChestBlockEntity)w.getBlockEntity(pos(2,-12));chest.clear();
        if(on)for(int i=0;i<(tick==30?27:1);i++)chest.setStack(i,new ItemStack(Items.STONE,64));
        chest.markDirty();w.updateComparators(pos(2,-12),Blocks.CHEST);
    }
}
