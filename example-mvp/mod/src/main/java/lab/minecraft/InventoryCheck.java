package lab.minecraft;

import lab.minecraft.rpc.Wire;
import net.minecraft.item.*;
import net.minecraft.entity.*;

public final class InventoryCheck {
    public static EquipmentSlot equipment(String name){
        return switch(name){case "","mainhand"->EquipmentSlot.MAINHAND;case "chest"->EquipmentSlot.CHEST;default->throw new IllegalArgumentException("INVALID_EQUIPMENT_SLOT");};
    }
    public static ItemEntity pickup(Hub h,Actor a,Wire.ActorAction q){
        return h.world().getEntitiesByClass(ItemEntity.class,a.getBoundingBox().expand(2),e->e.isAlive()&&
            (q.getTargetId().isEmpty()||e.getUuidAsString().equals(q.getTargetId())||ItemState.identity(e.getStack()).equals(q.getTargetId())))
            .stream().min(java.util.Comparator.comparingDouble(a::squaredDistanceTo)).orElseThrow(()->new IllegalArgumentException("NO_NEARBY_ITEM"));
    }
    public static void validate(Hub h,Actor a,Wire.ActorAction q){
        int slot=q.getSlot(),target=q.getTargetSlot();
        if(slot<0||slot>=9||target<0||target>=9)throw new IllegalArgumentException("INVALID_INVENTORY_SLOT");
        var stack=a.inventory.get(slot);
        switch(q.getKind()){
            case "craft" -> {
                if(!a.inventory.get(2).isOf(Items.IRON_INGOT)||a.inventory.get(2).getCount()<2||!a.inventory.get(3).isOf(Items.STICK))throw new IllegalArgumentException("MISSING_MATERIALS");
                if(!a.inventory.get(0).isEmpty())throw new IllegalArgumentException("SLOT_OCCUPIED");
            }
            case "equip" -> {
                if(stack.isEmpty())throw new IllegalArgumentException("EMPTY_SLOT");
                var eq=stack.isOf(Registry.ARMOR)?EquipmentSlot.CHEST:EquipmentSlot.MAINHAND;
                if(!a.getEquippedStack(eq).isEmpty())throw new IllegalArgumentException("SLOT_OCCUPIED");
            }
            case "unequip","pickup" -> {
                if(!stack.isEmpty())throw new IllegalArgumentException("SLOT_OCCUPIED");
                if(q.getKind().equals("pickup"))pickup(h,a,q);
                else if(a.getEquippedStack(equipment(q.getEquipmentSlot())).isEmpty())throw new IllegalArgumentException("EMPTY_EQUIPMENT");
            }
            case "drop","inventory_move" -> {
                if(stack.isEmpty())throw new IllegalArgumentException("EMPTY_SLOT");
                if(q.getKind().equals("inventory_move")&&!a.inventory.get(target).isEmpty())throw new IllegalArgumentException("SLOT_OCCUPIED");
            }
        }
    }
}
