package lab.minecraft;

import com.google.gson.*;
import java.util.*;

public final class SpawnPolicy {
    public static final Set<String> SOURCES=Set.of("natural","skill","item","scheduled","birth");
    public static boolean applies(JsonObject c,String source){
        if(c==null)return false;if(!c.has("sources"))return true;
        for(var s:c.getAsJsonArray("sources"))if(s.getAsString().equals(source))return true;
        return false;
    }
    public static double rate(String region,String source){
        double value=1;
        for(String id:region.equals("global")?List.of("global"):List.of("global",region)){
            var c=SpawnRules.configs.get(id);if(applies(c,source))value*=c.get("frequency").getAsDouble();
        }
        return value*RegionEffects.multiplier(region,source);
    }
    public static void check(Hub h,String region,String source){
        if(rate(region,source)==0)throw new IllegalArgumentException("SOURCE_DISABLED:"+source);
        for(String id:region.equals("global")?List.of("global"):List.of("global",region)){
            var c=SpawnRules.configs.get(id);int cap=c==null?20:c.get("cap").getAsInt();
            if(c!=null&&!applies(c,source))continue;
            long count=0;
            for(var e:h.world().iterateEntities())if(e instanceof net.minecraft.entity.mob.MobEntity&&e.isAlive()&&
                (id.equals("global")||SpawnRegions.contains(id,e.getX(),e.getY(),e.getZ())))count++;
            if(count+Breeding.pregnancies.size()>=cap)throw new IllegalArgumentException("POPULATION_CAP:"+cap);
        }
    }
    public static String species(String region,String source){
        var c=speciesConfig(region,source);if(c==null)return "sentinel";
        if(!c.has("weights"))return Json.str(c,"species","sentinel");
        var weights=c.getAsJsonObject("weights");double total=0;
        for(var v:weights.entrySet())total+=v.getValue().getAsDouble();
        double pick=SpawnRandom.nextInt(1000000)*total/1000000;
        for(var e:weights.entrySet()){pick-=e.getValue().getAsDouble();if(pick<0)return e.getKey();}
        throw new IllegalStateException("INVALID_WEIGHTS");
    }
    public static JsonObject speciesConfig(String region,String source){
        for(String id:List.of(region,"global")){
            var c=SpawnRules.configs.get(id);
            if(applies(c,source)&&(c.has("species")||c.has("weights")))return c;
        }
        return null;
    }
}
