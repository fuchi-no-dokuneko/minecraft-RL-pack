package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.entity.LivingEntity;

public final class ActorAnimation {
    public static JsonObject read(LivingEntity entity) {
        var limbs=entity.limbAnimator;
        return Events.fields("speed",limbs.getSpeed(),"previous_speed",limbs.getSpeed(0),"position",limbs.getPos());
    }
}
