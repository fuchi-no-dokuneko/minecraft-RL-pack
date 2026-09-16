package mc.runtime;

import com.google.gson.*;
import com.mojang.serialization.JsonOps;
import net.minecraft.item.ItemStack;
import net.minecraft.registry.Registries;

public final class ItemData {
    public static ItemStack decode(Core c,JsonObject data) {
        var value=data.deepCopy();value.add("id",value.remove("item_id"));
        var result=ItemStack.CODEC.parse(c.server.getRegistryManager().getOps(JsonOps.INSTANCE),value).getOrThrow();
        if(result.isEmpty()||result.getCount()>result.getMaxCount())throw new IllegalArgumentException("CONFIG_INVALID");
        return result;
    }
    public static JsonObject encode(Core c,ItemStack stack) {
        var value=ItemStack.CODEC.encodeStart(c.server.getRegistryManager().getOps(JsonOps.INSTANCE),stack).getOrThrow().getAsJsonObject();
        value.add("item_id",value.remove("id"));return value;
    }
    public static JsonArray inventory(Core c,HumanPlayer player) {
        var out=new JsonArray();var inv=player.getInventory();
        for(int i=0;i<inv.size();i++)if(!inv.getStack(i).isEmpty())
            out.add(Events.fields("slot",i,"stack",encode(c,inv.getStack(i))));
        return out;
    }
    public static boolean fits(HumanPlayer player,ItemStack item) {
        int remaining=item.getCount();
        for(var stack:player.getInventory().main) {
            if(stack.isEmpty())return true;
            if(ItemStack.areItemsAndComponentsEqual(stack,item))remaining-=Math.max(0,stack.getMaxCount()-stack.getCount());
        }
        return remaining<=0;
    }
}
