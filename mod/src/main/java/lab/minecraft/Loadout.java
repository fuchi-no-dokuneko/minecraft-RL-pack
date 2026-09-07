package lab.minecraft;

import net.minecraft.item.ItemStack;
import net.minecraft.entity.EquipmentSlot;

public final class Loadout {
    public static void init(Actor a){
        a.equipStack(EquipmentSlot.MAINHAND,new ItemStack(Registry.GUN));
        a.inventory.set(1,new ItemStack(Registry.AMMO,20));
        a.inventory.set(6,new ItemStack(Registry.ARMOR));
        a.inventory.set(7,new ItemStack(Registry.REGULATOR));
    }
    public static int ammo(Actor a){var s=a.inventory.get(1);return s.isOf(Registry.AMMO)?s.getCount():0;}
    public static int durability(Actor a){
        var gun=a.getMainHandStack();if(!gun.isOf(Registry.GUN))gun=a.inventory.get(0);
        return gun.isOf(Registry.GUN)?gun.getMaxDamage()-gun.getDamage():0;
    }
    public static void clear(Actor a){
        for(int i=0;i<a.inventory.size();i++)a.inventory.set(i,ItemStack.EMPTY);
        for(var slot:EquipmentSlot.values())a.equipStack(slot,ItemStack.EMPTY);
    }
}
