package lab.minecraft;

import com.google.gson.JsonObject;
import net.minecraft.item.ItemStack;
import net.minecraft.registry.Registries;
import net.minecraft.component.DataComponentTypes;

public final class ItemState {
    public static String identity(ItemStack stack){
        var value=stack.get(DataComponentTypes.CUSTOM_DATA);
        return value==null?"":value.copyNbt().getString("equipment_id");
    }
    public static JsonObject get(ItemStack stack){
        return Json.object(java.util.Map.of("id",Registries.ITEM.getId(stack.getItem()).toString(),
            "count",stack.getCount(),"damage",stack.getDamage(),"equipment_id",identity(stack)));
    }
}
