package lab.minecraft;

import com.google.gson.*;
import java.util.*;

public final class SpawnValidation {
    public static void check(JsonObject q){
        String species=Json.str(q,"species","sentinel");
        if(!Set.of("sentinel","humanoid").contains(species))throw new IllegalArgumentException("UNKNOWN_SPECIES");
        double f=q.has("frequency")?q.get("frequency").getAsDouble():1;int cap=Json.num(q,"cap",20);
        if(!Double.isFinite(f)||f<0||f>100||cap<0||cap>100)throw new IllegalArgumentException("INVALID_SPAWN_CONFIG");
        if(q.has("weights")){
            double total=0;
            for(var e:q.getAsJsonObject("weights").entrySet()){
                if(!Set.of("sentinel","humanoid").contains(e.getKey()))throw new IllegalArgumentException("UNKNOWN_SPECIES");
                double weight=e.getValue().getAsDouble();
                if(!Double.isFinite(weight)||weight<0)throw new IllegalArgumentException("INVALID_WEIGHTS");total+=weight;
            }
            if(total<=0||!Double.isFinite(total))throw new IllegalArgumentException("INVALID_WEIGHTS");
        }
        if(q.has("sources"))for(var source:q.getAsJsonArray("sources"))
            if(!SpawnPolicy.SOURCES.contains(source.getAsString()))throw new IllegalArgumentException("UNKNOWN_SPAWN_SOURCE");
    }
}
