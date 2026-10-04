package mc.runtime;

import com.google.gson.*;
import net.minecraft.util.math.*;
import net.minecraft.registry.Registries;
import net.minecraft.util.Identifier;
import net.minecraft.block.BlockState;

public final class WorldSettings {
    public static Region region(Rules rules,String key){return Region.bounds(rules.data.getAsJsonObject(key));}
    public static int ground(Rules rules){return rules.data.getAsJsonObject("foundation").get("top_y").getAsInt()+1;}
    public static BlockPos origin(Rules rules){return vector(rules.data.getAsJsonObject("castle_template").getAsJsonArray("placement_origin"));}
    public static BlockPos vector(JsonArray a) {
        if(a.size()!=3)bad();for(var v:a)SpawnRules.integer(v,-30000000,30000000);
        return new BlockPos(a.get(0).getAsInt(),a.get(1).getAsInt(),a.get(2).getAsInt());
    }
    public static BlockState block(String name) {
        var id=Identifier.tryParse(name);
        if(id==null||!Registries.BLOCK.containsId(id))bad();
        var state=Registries.BLOCK.get(id).getDefaultState();if(state.isAir())bad();return state;
    }
    public static BlockPos shifted(Core c,BlockPos pos) {
        var o=origin(c.rules);return pos.add(o.getX(),o.getY()-64,o.getZ());
    }
    public static void applyClock(Core c) {
        c.server.getTickManager().setTickRate((float)c.rules.number("play_tick_rate"));
        c.server.getOverworld().getGameRules().get(net.minecraft.world.GameRules.RANDOM_TICK_SPEED)
            .set(c.rules.integer("random_tick_speed"),c.server);
    }
    public static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
}
