package mc.runtime;

import net.minecraft.nbt.NbtCompound;
import net.minecraft.util.math.BlockPos;
import com.google.gson.*;
import java.util.*;

public final class CheckpointMetrics {
    public static void write(Core c,NbtCompound n) {
        n.putLong("event_sequence",c.events.sequence);
        StateJson.put(n,"events",c.events.entries);StateJson.put(n,"damage",c.damage.entries);
        StateJson.put(n,"occupancy",c.occupancy.state());StateJson.put(n,"visited",c.metrics.visited());
    }
    public static void read(Core c,NbtCompound n) {
        c.events.sequence=n.getLong("event_sequence");
        StateJson.get(n,"events").getAsJsonArray().forEach(e->c.events.entries.add(e.getAsJsonObject()));
        StateJson.get(n,"damage").getAsJsonArray().forEach(e->c.damage.entries.add(e.getAsJsonObject()));
        var occupancy=StateJson.get(n,"occupancy").getAsJsonObject();
        occupancy.entrySet().forEach(entry->{
            var value=entry.getValue().getAsJsonObject();
            c.occupancy.history.put(entry.getKey(),points(value.getAsJsonArray("visited")));
            c.occupancy.previous.put(entry.getKey(),points(value.getAsJsonArray("previous")));
        });
        c.metrics.restore(StateJson.get(n,"visited").getAsJsonArray());
    }
    static Set<BlockPos> points(JsonArray values) {
        var out=new LinkedHashSet<BlockPos>();
        values.forEach(v->{var p=v.getAsJsonArray();out.add(new BlockPos(p.get(0).getAsInt(),p.get(1).getAsInt(),p.get(2).getAsInt()));});return out;
    }
}
