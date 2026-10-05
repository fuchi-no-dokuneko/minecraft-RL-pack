package mc.camera;

import com.google.gson.*;
import com.mojang.serialization.JsonOps;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.entity.LivingEntity;
import net.minecraft.item.ItemStack;
import java.util.*;

final class ReplicaEquipment {
    record State(JsonObject data,Map<EquipmentSlot,ItemStack> stacks){}
    static final Map<LivingEntity,State> previous=new WeakHashMap<>();
    static final EquipmentSlot[] slots={EquipmentSlot.MAINHAND,EquipmentSlot.OFFHAND,
        EquipmentSlot.HEAD,EquipmentSlot.CHEST,EquipmentSlot.LEGS,EquipmentSlot.FEET};
    static boolean apply(LivingEntity entity,JsonObject actor) {
        if(!actor.has("equipment"))return true;
        var data=actor.getAsJsonObject("equipment");
        var state=previous.get(entity);
        try {
            if(state==null||!data.equals(state.data())) {
            var decoded=new EnumMap<EquipmentSlot,ItemStack>(EquipmentSlot.class);
            for(var slot:slots) {
                var stack=ItemStack.EMPTY;
                if(data.has(slot.getName())) {
                    var item=data.getAsJsonObject(slot.getName()).deepCopy();item.add("id",item.remove("item_id"));
                    stack=ItemStack.CODEC.parse(entity.getWorld().getRegistryManager().getOps(JsonOps.INSTANCE),item).getOrThrow();
                }
                decoded.put(slot,stack);
            }
            state=new State(data.deepCopy(),decoded);previous.put(entity,state);
            }
            state.stacks().forEach((slot,stack)->{
                if(!ItemStack.areEqual(entity.getEquippedStack(slot),stack))entity.equipStack(slot,stack.copy());
            });
            return true;
        }catch(Exception error){System.err.println("CAMERA_EQUIPMENT_PENDING "+error);return false;}
    }
    static JsonObject read(LivingEntity entity) {
        var out=new JsonObject();
        for(var slot:slots) {
            var stack=entity.getEquippedStack(slot);if(stack.isEmpty())continue;
            var item=ItemStack.CODEC.encodeStart(entity.getWorld().getRegistryManager().getOps(JsonOps.INSTANCE),stack).getOrThrow().getAsJsonObject();
            item.add("item_id",item.remove("id"));out.add(slot.getName(),item);
        }
        return out;
    }
}
