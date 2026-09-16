package mc.runtime;

import com.google.gson.*;
import java.util.*;

public record SpawnRegion(String id,Region bounds,int priority,JsonObject multipliers,JsonObject caps) {
    public double multiplier(String s){return multipliers.has(s)?multipliers.get(s).getAsDouble():1;}
    public int cap(String s){return caps.has(s)?caps.get(s).getAsInt():0;}
    public static List<SpawnRegion> read(Rules rules) {
        var rows=new ArrayList<SpawnRegion>();
        for(var item:rules.data.getAsJsonArray("spawn_regions")) {
            var r=item.getAsJsonObject();rows.add(new SpawnRegion(r.get("region_id").getAsString(),Region.read(r),
                r.get("priority").getAsInt(),r.getAsJsonObject("multipliers"),r.getAsJsonObject("cap")));
        }
        rows.sort(Comparator.comparingInt(SpawnRegion::priority).reversed().thenComparing(SpawnRegion::id));return rows;
    }
}
