package mc.runtime;

import com.google.gson.JsonObject;

public final class PlayerVitals {
    public static JsonObject read(HumanPlayer p) {
        var out=Events.fields("air",p.getAir(),"max_air",p.getMaxAir(),"fall_distance",p.fallDistance,
            "on_ground",p.isOnGround(),"submerged",p.isSubmergedInWater(),
            "swimming",p.isSwimming(),"gliding",p.isFallFlying());
        if(p.fishHook!=null&&!p.fishHook.isRemoved())out.add("fishing",FishingView.read(p.fishHook));
        return out;
    }
}
