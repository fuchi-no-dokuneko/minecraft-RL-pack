package mc.runtime;

import com.google.gson.*;

public final class MetricQuery {
    public static JsonObject read(Core c,String operation,JsonObject args) {
        String id=args.has("snapshot_id")?args.get("snapshot_id").getAsString():c.snapshot().get("snapshot_id").getAsString();
        var entry=c.snapshots.get(id);var snapshot=entry.snapshot();JsonObject result;
        try {
            result=operation.equals("GetOccupancy")?
                Events.fields("species",OccupancyView.read(entry.occupancy(),Region.read(c,args)),"region",Region.read(c,args).json()):
                DistanceQuery.read(operation,snapshot,args);
            result.addProperty("code","OK");
        } catch(IllegalArgumentException error) {result=Events.fields("code",error.getMessage(),"distance",null);}
        for(String key:java.util.List.of("snapshot_id","world_uuid","incarnation","episode_id","tick"))result.add(key,snapshot.get(key));
        return result;
    }
}
