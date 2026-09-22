package mc.camera;

import net.minecraft.client.network.ClientPlayerEntity;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.item.Items;
import net.minecraft.util.Hand;

final class ReferenceEquipment {
    static boolean ready(ClientPlayerEntity p,String kind) {
        if(kind.startsWith("shield"))return p.getMainHandStack().isOf(Items.SHIELD);
        return !kind.equals("glide")||p.getEquippedStack(EquipmentSlot.CHEST).isOf(Items.ELYTRA);
    }
    static void reset(ClientPlayerEntity p,String kind) {
        p.setSwimming(false);p.stopFallFlying();p.clearActiveItem();p.setAir(300);
        if(kind.startsWith("shield"))p.setCurrentHand(Hand.MAIN_HAND);
        if(kind.equals("glide"))p.startFallFlying();
    }
}
