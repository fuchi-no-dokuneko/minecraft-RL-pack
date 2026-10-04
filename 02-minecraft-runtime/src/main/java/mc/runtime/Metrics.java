package mc.runtime;

import com.google.gson.*;
import net.minecraft.util.math.BlockPos;
import java.util.*;

public final class Metrics {
    private final Core core;
    private final Set<String> cells=new LinkedHashSet<>();
    public Metrics(Core core) { this.core=core; }
    public void reset() { cells.clear();core.occupancy.reset();update(); }
    public void update() {
        core.occupancy.update();
        for(var a:core.actors.all.values()) if(a.entity.isAlive()&&Dimensions.overworld(a.entity)&&Species.MONSTERS.contains(a.species)) {
            var p=a.entity.getBlockPos();
            if(WorldSettings.region(core.rules,"score_region").contains(p.getX(),p.getY(),p.getZ()))
                cells.add(p.getX()+","+p.getZ());
        }
    }
    public JsonArray visited() {
        var out=new JsonArray();for(String c:cells){var a=new JsonArray();
            for(String v:c.split(","))a.add(Integer.parseInt(v));out.add(a);}
        return out;
    }
    public void restore(JsonArray saved) {
        cells.clear();saved.forEach(v->{var p=v.getAsJsonArray();cells.add(p.get(0).getAsInt()+","+p.get(1).getAsInt());});
    }
    public boolean success() {
        return core.actors.all.values().stream().anyMatch(a -> Dimensions.overworld(a.entity)&&CastleGoal.eligible(core.rules,a.species)&&a.entity.isAlive() &&
            CastleGoal.contains(core.rules,a.entity.getX(),a.entity.getY(),a.entity.getZ()));
    }
}
