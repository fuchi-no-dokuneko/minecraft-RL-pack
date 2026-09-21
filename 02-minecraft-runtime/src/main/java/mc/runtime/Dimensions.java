package mc.runtime;

import net.minecraft.registry.*;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.Identifier;

public final class Dimensions {
    public static final String OVERWORLD="minecraft:overworld";
    public static ServerWorld world(Core c,String id) {
        var value=Identifier.tryParse(id);
        if(value==null)throw new IllegalArgumentException("CONFIG_INVALID");
        var w=c.server.getWorld(RegistryKey.of(RegistryKeys.WORLD,value));
        if(w==null)throw new IllegalArgumentException("DIMENSION_MISMATCH");
        return w;
    }
    public static boolean overworld(net.minecraft.entity.Entity e) {
        return e.getWorld().getRegistryKey()==net.minecraft.world.World.OVERWORLD;
    }
}
