package lab.minecraft;

import com.google.gson.JsonObject;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.registry.Registries;

public final class ActorSnapshot {
    public static JsonObject get(Actor a){
        JsonObject o=Json.object(a.data);
        o.addProperty("uuid",a.getUuidAsString());o.addProperty("health",a.getHealth());
        o.addProperty("max_health",a.getMaxHealth());
        o.addProperty("x",a.getX());o.addProperty("y",a.getY());o.addProperty("z",a.getZ());
        o.addProperty("yaw",a.getYaw());o.addProperty("alive",a.isAlive());
        JsonObject eq=new JsonObject();
        for(var slot:EquipmentSlot.values()){
            var stack=a.getEquippedStack(slot);
            eq.add(slot.getName(),Json.object(java.util.Map.of("id",Registries.ITEM.getId(stack.getItem()).toString(),
                "count",stack.getCount(),"damage",stack.getDamage())));
        }
        o.add("equipment",eq);
        com.google.gson.JsonArray items=new com.google.gson.JsonArray();
        for(var stack:a.inventory)items.add(Json.object(java.util.Map.of("id",Registries.ITEM.getId(stack.getItem()).toString(),"count",stack.getCount(),"damage",stack.getDamage())));
        o.add("inventory",items);return o;
    }
}
