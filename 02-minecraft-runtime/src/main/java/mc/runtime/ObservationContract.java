package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class ObservationContract {
    public static void check(JsonObject result,JsonObject args) {
        var wanted=args.has("observation")?args.getAsJsonObject("observation"):new JsonObject();
        Set<String> required=new TreeSet<>();
        for(var source:List.of(args,wanted))for(String key:List.of("required_fields","fields"))
            if(source.has(key))for(var field:source.getAsJsonArray(key))required.add(field.getAsString());
        var coverage=result.getAsJsonObject("observation").getAsJsonObject("coverage");
        var missing=new JsonArray();
        for(String field:required)if(!coverage.has(field)||!coverage.get(field).getAsString().equals("COMPLETE"))missing.add(field);
        if(!missing.isEmpty()) {
            result.addProperty("code","OBSERVATION_UNAVAILABLE");result.add("missing_fields",missing);
            result.addProperty("sampling","discard");
        }
    }
    public static JsonObject read(Core c,JsonObject args) {
        if(!args.has("snapshot_id")||args.get("snapshot_id").getAsString().equals("current"))return c.commands.ok();
        var snapshot=c.snapshots.get(args.get("snapshot_id").getAsString()).snapshot();
        for(String key:List.of("world_uuid","incarnation","episode_id","tick"))
            if(args.has(key)&&!args.get(key).equals(snapshot.get(key)))throw new IllegalArgumentException("SNAPSHOT_CONFLICT");
        if(args.has("observation")&&args.getAsJsonObject("observation").has("rgb")&&args.getAsJsonObject("observation").get("rgb").getAsBoolean())
            throw new IllegalArgumentException("OBSERVATION_UNAVAILABLE");
        var result=new JsonObject();result.addProperty("code","OK");result.add("observation",snapshot.deepCopy());return result;
    }
}
