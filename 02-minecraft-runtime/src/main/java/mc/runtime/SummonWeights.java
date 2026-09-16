package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class SummonWeights {
    static final List<String> KINDS=List.of("skeleton_r","zombie_r","creeper_r");
    public static void validate(JsonObject rules) {
        if(!rules.has("summon_weights"))throw new IllegalArgumentException("CONFIG_MISSING");
        var weights=rules.getAsJsonObject("summon_weights");
        if(!weights.keySet().equals(new HashSet<>(KINDS)))throw new IllegalArgumentException("CONFIG_INVALID");
        for(var entry:weights.entrySet())if(!entry.getValue().isJsonPrimitive()||
            !entry.getValue().getAsJsonPrimitive().isNumber())throw new IllegalArgumentException("CONFIG_INVALID");
        Weighted.validate(pool(weights,KINDS));
    }
    static JsonArray pool(JsonObject weights,Collection<String> enabled) {
        var pool=new JsonArray();
        for(var kind:KINDS)if(enabled.contains(kind))pool.add(Events.fields("value",kind,"weight",weights.get(kind)));
        return pool;
    }
    public static JsonArray pool(Core c) {
        return pool(c.rules.data.getAsJsonObject("summon_weights"),c.rules.strings("enabled_species"));
    }
}
