package lab.minecraft;

import com.google.gson.*;
import net.minecraft.component.DataComponentTypes;

public final class RegulatorConfig {
    public static JsonObject read(Actor a){
        if(!a.inventory.get(7).isOf(Registry.REGULATOR))throw new IllegalArgumentException("NO_REGULATOR");
        var q=Content.item("regulator").deepCopy();var component=a.inventory.get(7).get(DataComponentTypes.CUSTOM_DATA);
        if(component!=null){var n=component.copyNbt();
            for(String key:java.util.List.of("multiplier","duration_ticks"))if(n.contains(key))q.addProperty(key,n.getInt(key));
            if(n.contains("region"))q.addProperty("region",n.getString("region"));
            if(n.contains("sources"))q.add("sources",Json.GSON.fromJson(n.getString("sources"),JsonArray.class));
        }
        int m=Json.num(q,"multiplier",2),d=Json.num(q,"duration_ticks",40);
        if(m<1||m>10||d<1||d>10000)throw new IllegalArgumentException("INVALID_REGULATOR");
        String region=Json.str(q,"region","actor_side");if(region.equals("actor_side"))region=a.getX()<8?"west":"east";
        if(!SpawnRegions.boxes.has(region))throw new IllegalArgumentException("UNKNOWN_REGION");q.addProperty("region",region);
        if(!q.has("sources"))q.add("sources",Json.GSON.toJsonTree(java.util.List.of("natural","skill","item","scheduled")));
        for(var s:q.getAsJsonArray("sources"))if(!SpawnPolicy.SOURCES.contains(s.getAsString()))throw new IllegalArgumentException("UNKNOWN_SOURCE");
        return q;
    }
}
