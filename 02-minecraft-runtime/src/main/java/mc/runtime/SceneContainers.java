package mc.runtime;

import com.google.gson.*;
import net.minecraft.block.BlockEntityProvider;
import net.minecraft.inventory.Inventory;
import net.minecraft.util.math.BlockPos;

public final class SceneContainers {
    public static void validate(Core c,JsonObject block) {
        if(!block.has("items"))return;
        var state=SceneBlockState.read(block);
        if(!(state.getBlock() instanceof BlockEntityProvider provider))bad();
        var entity=((BlockEntityProvider)state.getBlock()).createBlockEntity(BlockPos.ORIGIN,state);
        if(!(entity instanceof Inventory))bad();
        var inventory=(Inventory)entity;var slots=new java.util.HashSet<Integer>();
        if(!block.get("items").isJsonArray())bad();
        for(var value:block.getAsJsonArray("items")) {
            var row=value.getAsJsonObject();PlayerItems.integer(row,"slot",0,inventory.size()-1);
            if(!slots.add(row.get("slot").getAsInt()))bad();
            var stack=ItemData.decode(c,row.getAsJsonObject("stack"));
            if(stack.getCount()>inventory.getMaxCount(stack))bad();
        }
    }
    public static void apply(Core c,JsonObject block) {
        if(!block.has("items"))return;
        var pos=new BlockPos(block.get("x").getAsInt(),block.get("y").getAsInt(),block.get("z").getAsInt());
        var inventory=(Inventory)c.server.getOverworld().getBlockEntity(pos);
        inventory.clear();
        for(var value:block.getAsJsonArray("items")) {
            var row=value.getAsJsonObject();inventory.setStack(row.get("slot").getAsInt(),ItemData.decode(c,row.getAsJsonObject("stack")));
        }
        inventory.markDirty();
    }
    static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
}
