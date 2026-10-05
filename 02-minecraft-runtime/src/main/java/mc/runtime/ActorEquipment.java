package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.entity.LivingEntity;

final class ActorEquipment {
    static JsonObject read(LivingEntity actor) {
        var out=new JsonObject();
        for(var slot:new EquipmentSlot[]{EquipmentSlot.MAINHAND,EquipmentSlot.OFFHAND,
                EquipmentSlot.HEAD,EquipmentSlot.CHEST,EquipmentSlot.LEGS,EquipmentSlot.FEET}) {
            var stack=actor.getEquippedStack(slot);
            if(!stack.isEmpty())out.add(slot.getName(),ItemData.encode(RuntimeMod.active,stack));
        }
        return out;
    }
}
