package lab.minecraft;

import com.google.gson.*;
import java.util.*;

public final class SpawnRules {
    public static final Map<String,JsonObject> configs=new LinkedHashMap<>();
    public static final List<JsonObject> effects=new ArrayList<>();
    public static JsonObject set(Hub h,JsonObject q){
        String scope=Json.str(q,"scope","global");
        String species=Json.str(q,"species","sentinel");
        if(!Set.of("global","west","east").contains(scope))throw new IllegalArgumentException("INVALID_SCOPE");
        if(!Set.of("sentinel","humanoid").contains(species))throw new IllegalArgumentException("UNKNOWN_SPECIES");
        double f=q.has("frequency")?q.get("frequency").getAsDouble():1;
        int cap=Json.num(q,"cap",20);
        if(!Double.isFinite(f)||f<0||f>100||cap<0||cap>100)throw new IllegalArgumentException("INVALID_SPAWN_CONFIG");
        JsonObject c=q.deepCopy();c.addProperty("frequency",f);c.addProperty("cap",cap);
        c.addProperty("effective_tick",h.tick());configs.put(scope,c);
        h.event("spawn_config",c);return c;
    }
    public static double multiplier(Hub h,String region){
        double global=configs.containsKey("global")?configs.get("global").get("frequency").getAsDouble():1;
        double local=configs.containsKey(region)?configs.get(region).get("frequency").getAsDouble():1;
        return global*local*RegionEffects.multiplier(region);
    }
    public static JsonObject snapshot(){return Json.object(Map.of("configs",configs,"effects",effects));}
}
