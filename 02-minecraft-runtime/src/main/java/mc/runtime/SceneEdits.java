package mc.runtime;

import com.google.gson.*;
import net.minecraft.block.BlockState;
import net.minecraft.registry.Registries;
import net.minecraft.util.Identifier;
import net.minecraft.util.math.BlockPos;
import java.util.*;

public final class SceneEdits {
    static final Map<BlockPos,BlockState> previous=new LinkedHashMap<>();
    public static void validate(Core c,JsonArray blocks) {
        if(blocks.size()>4096)throw new IllegalArgumentException("CONFIG_INVALID");
        var positions=new HashSet<BlockPos>();
        for(var item:blocks) {
            var b=item.getAsJsonObject();
            for(String k:List.of("x","y","z")) {
                double n=b.get(k).getAsDouble();if(!Double.isFinite(n)||n%1!=0||Math.abs(n)>256)bad();
            }
            if(b.get("y").getAsInt()<58)bad();
            SceneBlockState.read(b);
            if(!positions.add(new BlockPos(b.get("x").getAsInt(),b.get("y").getAsInt(),b.get("z").getAsInt())))bad();
            SceneContainers.validate(c,b);
        }
    }
    static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
    public static void restore(Core c) {
        previous.forEach((p,state)->c.server.getOverworld().setBlockState(p,state,3));previous.clear();
    }
    public static void apply(Core c) {
        var w=c.server.getOverworld();
        for(var item:c.rules.data.getAsJsonArray("scene_blocks")) {
            var b=item.getAsJsonObject();var p=new BlockPos(b.get("x").getAsInt(),b.get("y").getAsInt(),b.get("z").getAsInt());
            Readiness.include(w,new net.minecraft.util.math.ChunkPos(p));
            previous.putIfAbsent(p,w.getBlockState(p));
            w.setBlockState(p,SceneBlockState.read(b),3);
        }
        c.rules.data.getAsJsonArray("scene_blocks").forEach(b->SceneContainers.apply(c,b.getAsJsonObject()));
    }
}
