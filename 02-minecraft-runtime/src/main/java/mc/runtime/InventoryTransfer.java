package mc.runtime;

import net.minecraft.item.ItemStack;
import java.util.*;

public final class InventoryTransfer {
    public static List<ItemStack> copy(HumanPlayer player) {
        return player.getInventory().main.stream().map(ItemStack::copy).collect(java.util.stream.Collectors.toCollection(ArrayList::new));
    }
    public static void remove(List<ItemStack> inventory,ItemStack type,int count) {
        int total=inventory.stream().filter(s->ItemStack.areItemsAndComponentsEqual(s,type)).mapToInt(ItemStack::getCount).sum();
        if(total<count)throw new IllegalArgumentException("INSUFFICIENT_RESOURCE");
        for(var stack:inventory)if(ItemStack.areItemsAndComponentsEqual(stack,type)) {
            int take=Math.min(count,stack.getCount());stack.decrement(take);count-=take;if(count==0)return;
        }
    }
    public static void add(List<ItemStack> inventory,ItemStack type,int count) {
        int capacity=0;for(var stack:inventory)
            capacity+=stack.isEmpty()?type.getMaxCount():ItemStack.areItemsAndComponentsEqual(stack,type)?Math.max(0,stack.getMaxCount()-stack.getCount()):0;
        if(capacity<count)throw new IllegalArgumentException("NO_CAPACITY");
        for(var stack:inventory)if(!stack.isEmpty()&&ItemStack.areItemsAndComponentsEqual(stack,type)) {
            int add=Math.min(count,stack.getMaxCount()-stack.getCount());stack.increment(add);count-=add;
        }
        for(int i=0;i<inventory.size()&&count>0;i++)if(inventory.get(i).isEmpty()) {
            int add=Math.min(count,type.getMaxCount());inventory.set(i,type.copyWithCount(add));count-=add;
        }
    }
    public static void apply(HumanPlayer player,List<ItemStack> values) {
        for(int i=0;i<values.size();i++)player.getInventory().setStack(i,values.get(i).copy());
        player.getInventory().markDirty();
    }
}
