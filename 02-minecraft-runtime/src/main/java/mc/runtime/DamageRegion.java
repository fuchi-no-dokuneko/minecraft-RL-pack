package mc.runtime;

import com.google.gson.JsonObject;

public final class DamageRegion {
    public static Region read(JsonObject args,JsonObject snapshot) {
        if(!args.has("region_id"))return Region.read(args);
        if(args.has("region"))throw new IllegalArgumentException("CONFIG_INVALID");
        String id=args.get("region_id").getAsString();
        if(id.equals("score"))return Region.score();
        for(var entry:snapshot.getAsJsonObject("effective_config").getAsJsonArray("spawn_regions")) {
            var value=entry.getAsJsonObject();
            if(value.get("region_id").getAsString().equals(id))return Region.read(value);
        }
        throw new IllegalArgumentException("REGION_UNKNOWN");
    }
}
