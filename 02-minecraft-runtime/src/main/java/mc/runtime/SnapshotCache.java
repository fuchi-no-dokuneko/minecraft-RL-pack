package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class SnapshotCache {
    public record Entry(JsonObject snapshot,JsonObject occupancy){}
    final Map<String,Entry> entries=new LinkedHashMap<>();
    public void clear(){entries.clear();}
    public void put(JsonObject snapshot,JsonObject occupancy) {
        entries.put(snapshot.get("snapshot_id").getAsString(),new Entry(snapshot.deepCopy(),occupancy.deepCopy()));
        while(entries.size()>8)entries.remove(entries.keySet().iterator().next());
    }
    public Entry get(String id) {
        var result=entries.get(id);
        if(result==null)throw new IllegalArgumentException("SNAPSHOT_EXPIRED");
        return result;
    }
}
