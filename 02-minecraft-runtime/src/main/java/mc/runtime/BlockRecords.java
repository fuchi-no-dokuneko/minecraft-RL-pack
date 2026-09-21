package mc.runtime;

import com.google.gson.*;
import net.minecraft.registry.Registries;
import net.minecraft.util.math.*;
import net.minecraft.world.LightType;
import net.minecraft.block.BlockState;

public final class BlockRecords {
    public static JsonObject state(BlockState state) {
        var properties=new JsonObject();state.getEntries().forEach((p,v)->properties.addProperty(p.getName(),v.toString()));
        return Events.fields("block_id",Registries.BLOCK.getId(state.getBlock()).toString(),"properties",properties);
    }
    public static void add(net.minecraft.server.world.ServerWorld w,BlockPos p,JsonArray records) {
        var s=w.getBlockState(p);var power=new JsonObject();
        for(var direction:Direction.values())power.addProperty(direction.name(),s.getWeakRedstonePower(w,p,direction));
        var row=Events.fields("kind","block","position",new int[]{p.getX(),p.getY(),p.getZ()},"state",state(s),
            "redstone",Events.fields("received",w.getReceivedRedstonePower(p),"emitted",power),
            "light",Events.fields("sky",w.getLightLevel(LightType.SKY,p),"block",w.getLightLevel(LightType.BLOCK,p)));
        var be=w.getBlockEntity(p);
        if(be!=null) {
            var nbt=be.createNbtWithIdentifyingData(w.getRegistryManager());
            row.add("block_entity",NbtJson.encode(nbt));
            // Serialize unopened loot containers without triggering loot generation.
            if(be instanceof net.minecraft.inventory.Inventory)row.add("container",NbtJson.encode(nbt));
        }
        records.add(row);
    }
}
