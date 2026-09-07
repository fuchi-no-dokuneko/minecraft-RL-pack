package lab.minecraft;

import com.google.gson.*;
import java.nio.file.*;
import java.util.*;

public final class SpawnPersistence {
    public static void load(JsonObject o)throws Exception{
        if(o.has("spawn_regions"))SpawnRegions.boxes=o.getAsJsonObject("spawn_regions");
        if(o.has("spawn_priority")){
            SpawnRegions.priority.clear();for(var e:o.getAsJsonArray("spawn_priority"))SpawnRegions.priority.add(e.getAsString());
        }
        if(o.has("spawn_ledger"))for(var source:o.getAsJsonObject("spawn_ledger").entrySet()){
            Map<String,Long> counts=new TreeMap<>();
            for(var e:source.getValue().getAsJsonObject().entrySet())counts.put(e.getKey(),e.getValue().getAsLong());
            SpawnLedger.totals.put(source.getKey(),counts);
        }
    }
}
