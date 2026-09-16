package mc.runtime;

import com.google.gson.JsonObject;

public final class TntRules {
    public static void check(JsonObject j) {
        for(String k:java.util.List.of("tnt_speed_blocks_per_tick","tnt_power","tnt_damage_scale","tnt_cooldown_ticks")) {
            if(!j.has(k))throw new IllegalArgumentException("CONFIG_MISSING");
            double n=j.get(k).getAsDouble();
            if(!Double.isFinite(n)||n<0||!k.equals("tnt_damage_scale")&&n==0)throw new IllegalArgumentException("CONFIG_INVALID");
        }
        if(j.get("tnt_cooldown_ticks").getAsDouble()%1!=0||!j.getAsJsonPrimitive("tnt_break_blocks").isBoolean())
            throw new IllegalArgumentException("CONFIG_INVALID");
    }
}
