package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.entity.vehicle.BoatEntity;

public final class BoatVisual {
    public static JsonObject read(BoatEntity b) {
        return Events.fields("paddles",new boolean[]{b.isPaddleMoving(0),b.isPaddleMoving(1)},
            "phases",new float[]{b.interpolatePaddlePhase(0,1),b.interpolatePaddlePhase(1,1)},
            "bubble",new float[]{b.interpolateBubbleWobble(0),b.interpolateBubbleWobble(1)},
            "damage_ticks",b.getDamageWobbleTicks(),"damage_side",b.getDamageWobbleSide(),
            "damage_strength",b.getDamageWobbleStrength());
    }
}
