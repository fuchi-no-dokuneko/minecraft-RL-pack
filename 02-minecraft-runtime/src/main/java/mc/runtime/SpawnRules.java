package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class SpawnRules {
    public static final double MAX_RATE=1200000;
    public static void check(JsonObject j) {
        values(j.getAsJsonObject("global_spawn_rate"),false);values(j.getAsJsonObject("world_cap"),true);
        Set<String> ids=new HashSet<>();var regions=j.getAsJsonArray("spawn_regions");
        if(regions.size()>64)bad();
        for(var item:regions) {
            var r=item.getAsJsonObject();String id=r.get("region_id").getAsString();
            if(id.isBlank()||!ids.add(id))bad();
            if(!Region.read(r).dimension().equals(Dimensions.OVERWORLD))throw new IllegalArgumentException("DIMENSION_MISMATCH");
            integer(r.get("priority"),Integer.MIN_VALUE,Integer.MAX_VALUE);
            values(r.getAsJsonObject("multipliers"),false);values(r.getAsJsonObject("cap"),true);
            for(String s:Species.MONSTERS)if(rate(j,s)*number(r.getAsJsonObject("multipliers"),s,1)>MAX_RATE)bad();
        }
        integer(j.get("spawn_modifier_duration_ticks"),1,Integer.MAX_VALUE);
        finite(j.get("spawn_item_multiplier"));
    }
    static void values(JsonObject map,boolean integer) {
        for(var e:map.entrySet()) {
            if(!Species.MONSTERS.contains(e.getKey()))bad();finite(e.getValue());
            if(integer)integer(e.getValue(),0,Integer.MAX_VALUE);
        }
    }
    public static void finite(JsonElement e) {
        if(!e.isJsonPrimitive()||!e.getAsJsonPrimitive().isNumber()||!Double.isFinite(e.getAsDouble())||e.getAsDouble()<0)bad();
    }
    public static void integer(JsonElement e,int min,int max) {
        double n=e.getAsDouble();if(!Double.isFinite(n)||n%1!=0||n<min||n>max)bad();
    }
    public static double number(JsonObject map,String key,double fallback){return map.has(key)?map.get(key).getAsDouble():fallback;}
    public static double rate(JsonObject rules,String species){return number(rules.getAsJsonObject("global_spawn_rate"),species,0);}
    static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
}
