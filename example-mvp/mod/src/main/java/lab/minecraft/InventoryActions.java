package lab.minecraft;

import lab.minecraft.rpc.Wire;
import net.minecraft.item.*;
import net.minecraft.entity.*;
import net.minecraft.util.math.BlockPos;

public final class InventoryActions {
    public static void use(Hub h,Actor a,Wire.ActorAction q){
        InventoryCheck.validate(h,a,q);int slot=q.getSlot();
        switch(q.getKind()){
            case "craft" -> {a.inventory.get(2).decrement(2);a.inventory.get(3).decrement(1);a.inventory.set(0,new ItemStack(Registry.GUN));}
            case "equip" -> {
                var stack=a.inventory.get(slot);var eq=stack.isOf(Registry.ARMOR)?EquipmentSlot.CHEST:EquipmentSlot.MAINHAND;
                a.equipStack(eq,stack);a.inventory.set(slot,ItemStack.EMPTY);
            }
            case "unequip" -> {
                var eq=InventoryCheck.equipment(q.getEquipmentSlot());
                a.inventory.set(slot,a.getEquippedStack(eq));a.equipStack(eq,ItemStack.EMPTY);
            }
            case "drop" -> {
                h.world().spawnEntity(new ItemEntity(h.world(),a.getX(),a.getY(),a.getZ(),a.inventory.get(slot)));
                a.inventory.set(slot,ItemStack.EMPTY);
            }
            case "pickup" -> {
                var item=InventoryCheck.pickup(h,a,q);a.inventory.set(slot,item.getStack());item.discard();
            }
            case "inventory_move" -> {a.inventory.set(q.getTargetSlot(),a.inventory.get(slot));a.inventory.set(slot,ItemStack.EMPTY);}
            case "dig","place" -> BlockActions.use(h,a,q);
        }
    }
}
