package mc.runtime;

import com.google.gson.JsonObject;

public final class DamageRegion {
    public static Region read(JsonObject args,JsonObject snapshot) {
        var score=Region.bounds(snapshot.getAsJsonObject("effective_config").getAsJsonObject("score_region"));
        if(!args.has("region_id"))return args.has("region")?Region.read(args):score;
        if(args.has("region"))throw new IllegalArgumentException("CONFIG_INVALID");
        String id=args.get("region_id").getAsString();
        if(id.equals("score"))return score;
        for(var entry:snapshot.getAsJsonObject("effective_config").getAsJsonArray("spawn_regions")) {
            var value=entry.getAsJsonObject();
            if(value.get("region_id").getAsString().equals(id))return Region.read(value);
        }
        throw new IllegalArgumentException("REGION_UNKNOWN");
    }
}
