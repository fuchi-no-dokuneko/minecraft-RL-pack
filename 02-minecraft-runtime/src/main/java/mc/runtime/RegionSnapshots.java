package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class RegionSnapshots {
    final Map<String,RegionBuilder.Data> data=new LinkedHashMap<>();
    public void clear(){data.clear();}
    public JsonObject read(Core c,JsonObject args) {
        RegionBuilder.Data snapshot;
        if(args.has("snapshot_id"))snapshot=data.get(args.get("snapshot_id").getAsString());
        else {
            if(args.has("expected_tick")&&args.get("expected_tick").getAsLong()!=c.clock.tick)throw new IllegalArgumentException("TICK_CONFLICT");
            snapshot=RegionBuilder.build(c,Region.read(args),RegionFields.read(args));
            data.put(snapshot.meta().get("snapshot_id").getAsString(),snapshot);
            while(data.size()>2)data.remove(data.keySet().iterator().next());
        }
        if(snapshot==null)throw new IllegalArgumentException("SNAPSHOT_EXPIRED");
        var result=snapshot.meta().deepCopy();var coverage=result.getAsJsonObject("coverage");var missing=new JsonArray();
        if(args.has("required_fields"))for(var field:args.getAsJsonArray("required_fields")) {
            String name=field.getAsString();if(!coverage.has(name))throw new IllegalArgumentException("FIELD_UNKNOWN");
            if(!coverage.get(name).getAsString().equals("COMPLETE"))missing.add(name);
        }
        if(!missing.isEmpty()) {
            result.addProperty("code","OBSERVATION_UNAVAILABLE");result.add("missing_fields",missing);return result;
        }
        int start=integer(args,"cursor",0),size=integer(args,"page_size",256);
        if(start<0||start>snapshot.rows().size()||size<1||size>256)throw new IllegalArgumentException("CONFIG_INVALID");
        int end=Math.min(start+size,snapshot.rows().size());var page=new JsonArray();
        for(int i=start;i<end;i++)page.add(snapshot.rows().get(i).deepCopy());
        result.addProperty("code","OK");result.add("records",page);result.addProperty("cursor",start);
        result.add("next_cursor",end<snapshot.rows().size()?new JsonPrimitive(end):JsonNull.INSTANCE);return result;
    }
    static int integer(JsonObject args,String key,int fallback) {
        if(!args.has(key))return fallback;double n=args.get(key).getAsDouble();
        if(!Double.isFinite(n)||n%1!=0||n>Integer.MAX_VALUE)throw new IllegalArgumentException("CONFIG_INVALID");return (int)n;
    }
}
