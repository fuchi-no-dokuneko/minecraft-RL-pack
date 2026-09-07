package lab.minecraft;

import lab.minecraft.rpc.Wire;
import net.minecraft.item.*;
import net.minecraft.entity.*;
import net.minecraft.util.math.BlockPos;

public final class InventoryActions {
    public static void use(Hub h,Actor a,Wire.ActorAction q){
        switch(q.getKind()){
            case "craft" -> {
                if(a.inventory.get(2).getCount()<2||a.inventory.get(3).isEmpty())throw new IllegalArgumentException("MISSING_MATERIALS");
                if(!a.inventory.get(0).isEmpty())throw new IllegalArgumentException("SLOT_OCCUPIED");
                a.inventory.get(2).decrement(2);a.inventory.get(3).decrement(1);a.inventory.set(0,new ItemStack(Registry.GUN));
            }
            case "equip" -> {
                if(a.inventory.get(0).isEmpty())throw new IllegalArgumentException("EMPTY_SLOT");
                if(!a.getMainHandStack().isEmpty())throw new IllegalArgumentException("SLOT_OCCUPIED");
                a.equipStack(EquipmentSlot.MAINHAND,a.inventory.get(0));a.inventory.set(0,ItemStack.EMPTY);
            }
            case "unequip" -> {
                if(!a.inventory.get(0).isEmpty())throw new IllegalArgumentException("SLOT_OCCUPIED");
                a.inventory.set(0,a.getMainHandStack());a.equipStack(EquipmentSlot.MAINHAND,ItemStack.EMPTY);
            }
            case "drop" -> {
                var stack=a.inventory.get(0);if(stack.isEmpty())throw new IllegalArgumentException("EMPTY_SLOT");
                h.world().spawnEntity(new ItemEntity(h.world(),a.getX(),a.getY(),a.getZ(),stack));a.inventory.set(0,ItemStack.EMPTY);
            }
            case "dig" -> {
                var pos=BlockPos.ofFloored(a.getX()+q.getDx(),a.getY(),a.getZ()+q.getDz());
                if(h.world().getBlockState(pos).getHardness(h.world(),pos)<0)throw new IllegalArgumentException("UNBREAKABLE");
                h.world().breakBlock(pos,true,a);
            }
            case "place" -> {
                var stack=a.inventory.get(4);if(stack.isEmpty())throw new IllegalArgumentException("NO_BLOCKS");
                var pos=BlockPos.ofFloored(a.getX()+q.getDx(),a.getY(),a.getZ()+q.getDz());
                if(!h.world().isAir(pos))throw new IllegalArgumentException("POSITION_OCCUPIED");
                Scene.put(h,pos.getX(),pos.getY(),pos.getZ(),net.minecraft.block.Blocks.STONE);stack.decrement(1);
            }
        }
    }
}
