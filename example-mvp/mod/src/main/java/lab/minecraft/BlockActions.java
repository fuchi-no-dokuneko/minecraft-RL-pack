package lab.minecraft;

import lab.minecraft.rpc.Wire;
import net.minecraft.util.math.BlockPos;

public final class BlockActions {
    public static void use(Hub h,Actor a,Wire.ActorAction q){
        var pos=BlockPos.ofFloored(a.getX()+q.getDx(),a.getY(),a.getZ()+q.getDz());
        if(q.getKind().equals("dig")){
            if(h.world().getBlockState(pos).getHardness(h.world(),pos)<0)throw new IllegalArgumentException("UNBREAKABLE");
            h.world().breakBlock(pos,true,a);
        }else{
            var stack=a.inventory.get(4);if(stack.isEmpty())throw new IllegalArgumentException("NO_BLOCKS");
            if(!h.world().isAir(pos))throw new IllegalArgumentException("POSITION_OCCUPIED");
            Scene.put(h,pos.getX(),pos.getY(),pos.getZ(),net.minecraft.block.Blocks.STONE);stack.decrement(1);
        }
    }
}
