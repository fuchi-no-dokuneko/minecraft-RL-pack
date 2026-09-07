package lab.minecraft;

import com.google.gson.JsonObject;
import net.minecraft.util.math.BlockPos;
import net.minecraft.registry.Registries;
import net.minecraft.world.LightType;

public final class BlockSnapshot {
    public static JsonObject get(Hub h,BlockPos p){
        return get(h.world(),p);
    }
    public static JsonObject get(net.minecraft.server.world.ServerWorld world,BlockPos p){
        var state=world.getBlockState(p);var entity=world.getBlockEntity(p);
        JsonObject b=new JsonObject();
        b.addProperty("x",p.getX());b.addProperty("y",p.getY());b.addProperty("z",p.getZ());
        b.addProperty("id",Registries.BLOCK.getId(state.getBlock()).toString());
        b.addProperty("state",state.toString());
        b.addProperty("redstone_power",world.getReceivedRedstonePower(p));
        b.addProperty("block_light",world.getLightLevel(LightType.BLOCK,p));
        b.addProperty("sky_light",world.getLightLevel(LightType.SKY,p));
        b.addProperty("biome",world.getBiome(p).getKey().map(k->k.getValue().toString()).orElse("unknown"));
        b.addProperty("surface_y",world.getTopY(net.minecraft.world.Heightmap.Type.MOTION_BLOCKING,p.getX(),p.getZ()));
        b.addProperty("block_entity",entity==null?"":entity.createNbtWithId(world.getRegistryManager()).toString());
        return b;
    }
}
