package lab.minecraft;

import com.google.gson.*;
import java.util.*;

public final class SpawnRules {
    public static final Map<String,JsonObject> configs=new LinkedHashMap<>();
    public static final List<JsonObject> effects=new ArrayList<>();
    public static JsonObject set(Hub h,JsonObject q){
        SpawnValidation.check(q);JsonObject box=null;
        String scope="global";
        if(q.has("scope")){
            if(q.get("scope").isJsonObject()){
                box=q.getAsJsonObject("scope");SpawnRegions.check(box);scope=Json.str(box,"id","box");
                if(scope.equals("global")||!scope.matches("[a-z][a-z0-9_]{0,31}"))throw new IllegalArgumentException("INVALID_SCOPE");
            }else scope=q.get("scope").getAsString();
        }
        if(box==null&&!scope.equals("global")&&!SpawnRegions.boxes.has(scope))throw new IllegalArgumentException("INVALID_SCOPE");
        JsonObject c=q.deepCopy();c.addProperty("scope",scope);
        c.addProperty("frequency",q.has("frequency")?q.get("frequency").getAsDouble():1);
        c.addProperty("cap",Json.num(q,"cap",20));c.addProperty("effective_tick",h.tick());
        if(box!=null)SpawnRegions.boxes.add(scope,box.deepCopy());configs.put(scope,c);
        h.event("spawn_config",c);return c;
    }
    public static double multiplier(Hub h,String region){return SpawnPolicy.rate(region,"scheduled");}
    public static JsonObject snapshot(){return snapshot(new JsonObject());}
    public static JsonObject snapshot(JsonObject q){
        var result=Json.object(Map.of("configs",configs,"effects",effects,"regions",SpawnRegions.boxes,
            "priority",SpawnRegions.priority,"ledger",SpawnLedger.totals));
        if(q.has("point")){
            var p=q.getAsJsonArray("point");String region=SpawnRegions.at(p.get(0).getAsDouble(),p.get(1).getAsDouble(),p.get(2).getAsDouble());
            String source=Json.str(q,"source","scheduled");
            result.add("effective",Json.object(Map.of("region",region,"source",source,"multiplier",SpawnPolicy.rate(region,source))));
        }
        return result;
    }
}
