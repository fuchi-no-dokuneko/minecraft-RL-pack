package mc.runtime;

import com.google.gson.*;
import net.minecraft.item.ItemStack;
import java.util.*;

public final class Stock {
    public static final class Key {
        final ItemStack item;
        Key(ItemStack item){this.item=item.copyWithCount(1);}
        public boolean equals(Object other){return other instanceof Key k&&ItemStack.areItemsAndComponentsEqual(item,k.item);}
        public int hashCode(){return ItemStack.hashCode(item);}
    }
    final Map<Key,Integer> quantities=new LinkedHashMap<>();
    public Stock copy(){var copy=new Stock();copy.quantities.putAll(quantities);return copy;}
    public void change(ItemStack type,int delta) {
        var key=new Key(type);long next=(long)quantities.getOrDefault(key,0)+delta;
        if(next<0)throw new IllegalArgumentException("INSUFFICIENT_RESOURCE");
        if(next>Integer.MAX_VALUE)throw new IllegalArgumentException("NO_CAPACITY");
        if(next==0)quantities.remove(key);else quantities.put(key,(int)next);
    }
    public static ItemStack type(Core c,JsonObject value) {
        EconomyRules.positiveInt(value.get("count"));
        var single=value.deepCopy();single.addProperty("count",1);return ItemData.decode(c,single);
    }
    public static Stock read(Core c,JsonArray data) {
        var stock=new Stock();for(var value:data){var item=value.getAsJsonObject();stock.change(type(c,item),item.get("count").getAsInt());}
        return stock;
    }
    public JsonArray json(Core c) {
        var result=new JsonArray();quantities.forEach((key,count)->{
            var value=ItemData.encode(c,key.item);value.addProperty("count",count);result.add(value);});return result;
    }
}
