package mc.runtime;

import com.google.gson.JsonArray;
import net.minecraft.entity.Entity;
import net.minecraft.util.math.BlockPos;

public record SpatialPoint(BlockPos position,String dimension) {
    public static SpatialPoint of(Entity e){return new SpatialPoint(e.getBlockPos(),e.getWorld().getRegistryKey().getValue().toString());}
    public static SpatialPoint read(JsonArray p) {
        return new SpatialPoint(new BlockPos(p.get(0).getAsInt(),p.get(1).getAsInt(),p.get(2).getAsInt()),
            p.size()>3?p.get(3).getAsString():Dimensions.OVERWORLD);
    }
    public JsonArray json() {
        var out=new JsonArray();out.add(position.getX());out.add(position.getY());out.add(position.getZ());out.add(dimension);return out;
    }
}
