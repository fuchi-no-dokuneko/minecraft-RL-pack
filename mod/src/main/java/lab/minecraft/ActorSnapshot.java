package lab.minecraft;

import com.google.gson.JsonObject;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.registry.Registries;

public final class ActorSnapshot {
    public static JsonObject get(Actor a){
        JsonObject o=Json.object(a.data);
        o.addProperty("ammo",Loadout.ammo(a));o.addProperty("durability",Loadout.durability(a));
        o.addProperty("uuid",a.getUuidAsString());o.addProperty("health",a.getHealth());
        o.addProperty("max_health",a.getMaxHealth());
        o.addProperty("x",a.getX());o.addProperty("y",a.getY());o.addProperty("z",a.getZ());
        o.addProperty("yaw",a.getYaw());o.addProperty("alive",a.isAlive());
        o.addProperty("on_ground",a.isOnGround());
        o.add("velocity",Json.GSON.toJsonTree(java.util.List.of(a.getVelocity().x,a.getVelocity().y,a.getVelocity().z)));
        JsonObject eq=new JsonObject();
        for(var slot:EquipmentSlot.values()){
            var stack=a.getEquippedStack(slot);
            eq.add(slot.getName(),ItemState.get(stack));
        }
        o.add("equipment",eq);
        com.google.gson.JsonArray items=new com.google.gson.JsonArray();
        for(var stack:a.inventory)items.add(ItemState.get(stack));
        o.add("inventory",items);return o;
    }
}
