package mc.runtime;

import net.minecraft.entity.EquipmentSlot;
import net.minecraft.entity.effect.StatusEffects;
import net.minecraft.item.*;

public final class PlayerFlight {
    public static boolean ready(HumanPlayer p) {
        var item=p.getEquippedStack(EquipmentSlot.CHEST);
        return !p.isOnGround()&&!p.isFallFlying()&&!p.isTouchingWater()&&!p.hasStatusEffect(StatusEffects.LEVITATION)
            &&item.isOf(Items.ELYTRA)&&ElytraItem.isUsable(item);
    }
    public static void validate(HumanPlayer p) {
        if(!ready(p))throw new IllegalArgumentException("ACTION_UNSUPPORTED");
    }
}
