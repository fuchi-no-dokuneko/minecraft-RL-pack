package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class RuleValidation {
    public static void check(JsonObject j) {
        SceneRules.check(j);
        if(!j.has("training_potions_enabled"))throw new IllegalArgumentException("CONFIG_MISSING");
        if(!j.getAsJsonPrimitive("training_potions_enabled").isBoolean())bad();
        EconomyRules.check(j);TntRules.check(j);SpawnRules.check(j);SummonWeights.validate(j);MonsterAttributes.validate(j);
        SoulBaseline.validate(j);
        if(!j.getAsJsonPrimitive("shared_storage_enabled").isBoolean()||!j.get("initial_stock").isJsonArray())bad();
        for(String k:List.of("day_minutes","refill_minutes","command_radius","target_tolerance",
            "revive_radius","summon_radius"))number(j,k,false);
        for(String k:List.of("potion_cap","command_duration_ticks","revive_cd_ticks","summon_z","drop_count")) {
            number(j,k,false);if(j.get(k).getAsDouble()%1!=0)bad();
        }
        for(String k:List.of("day_minutes","refill_minutes"))if(j.get(k).getAsDouble()*1200%1!=0)bad();
        number(j,"drop_probability",true);if(j.get("drop_probability").getAsDouble()>1)bad();
        number(j,"initial_potions",true);
        double initial=j.get("initial_potions").getAsDouble();
        if(initial%1!=0||initial>j.get("potion_cap").getAsInt())bad();
        var nights=j.getAsJsonArray("night_minutes");if(nights.isEmpty())bad();
        for(var v:nights)if(!finite(v)||v.getAsDouble()<=0||v.getAsDouble()*1200%1!=0)bad();
        var bonus=j.getAsJsonArray("night_bonus");if(bonus.size()!=3)bad();
        for(var v:bonus)if(!finite(v)||v.getAsDouble()<0)bad();
        for(String k:List.of("enabled_species","pickup_species"))for(var v:j.getAsJsonArray(k)) {
            String s=v.getAsString();
            if(!Species.MONSTERS.contains(s)&&!(k.equals("pickup_species")&&Set.of("human_r","human_s").contains(s)))bad();
        }
        if(!j.getAsJsonPrimitive("hunger_enabled").isBoolean())bad();
    }
    private static boolean finite(JsonElement e) {
        return e.isJsonPrimitive()&&e.getAsJsonPrimitive().isNumber()&&Double.isFinite(e.getAsDouble());
    }
    private static void number(JsonObject j,String k,boolean zero) {
        if(!j.has(k))throw new IllegalArgumentException("CONFIG_MISSING");
        if(!finite(j.get(k))||j.get(k).getAsDouble()<0||!zero&&j.get(k).getAsDouble()==0)bad();
    }
    private static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
}
