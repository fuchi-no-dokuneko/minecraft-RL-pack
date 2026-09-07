package lab.minecraft;

import net.minecraft.entity.*;
import net.minecraft.item.ItemStack;
import java.util.*;

public final class DropLedger {
    public static void drop(Actor a,ItemStack stack,String kind,String slot){
        if(stack.isEmpty())return;var item=a.dropStack(stack);
        if(item!=null)item.setVelocity(0,0,0);
        Hub h=Hub.active;if(item==null||h==null)return;
        var record=h.deaths.get(a.data.actor_id);
        if(record==null)return;
        if(!record.has("drops"))record.add("drops",new com.google.gson.JsonArray());
        var value=Json.object(Map.of("item_uuid",item.getUuidAsString(),"kind",kind,"slot",slot,"item",ItemState.get(stack)));
        record.getAsJsonArray("drops").add(value);h.event("equipment_drop",value);
    }
    public static void reclaim(Hub h,Actor a,com.google.gson.JsonObject death){
        if(!death.has("drops"))return;
        for(var value:death.getAsJsonArray("drops")){
            var drop=value.getAsJsonObject();var e=h.world().getEntity(UUID.fromString(drop.get("item_uuid").getAsString()));
            if(!(e instanceof ItemEntity item)||!item.isAlive())continue;
            var stack=item.getStack();
            if(drop.get("kind").getAsString().equals("inventory"))a.inventory.set(Integer.parseInt(drop.get("slot").getAsString()),stack);
            else a.equipStack(EquipmentSlot.byName(drop.get("slot").getAsString()),stack);
            item.discard();h.event("equipment_reclaimed",drop);
        }
    }
}
