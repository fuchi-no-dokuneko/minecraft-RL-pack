package mc.camera;

import com.google.gson.JsonObject;
import mc.camera.mixin.LimbState;
import net.minecraft.entity.LivingEntity;

public final class ReplicaAnimation {
    public static void apply(LivingEntity entity,JsonObject state) {
        if(state.has("entity_age"))entity.age=state.get("entity_age").getAsInt();
        if(!state.has("limb_animation"))return;
        var data=state.getAsJsonObject("limb_animation");var access=(LimbState)entity.limbAnimator;
        entity.limbAnimator.setSpeed(data.get("speed").getAsFloat());
        access.previousSpeed(data.get("previous_speed").getAsFloat());access.position(data.get("position").getAsFloat());
    }
    public static JsonObject read(LivingEntity entity) {
        var j=new JsonObject();var limbs=entity.limbAnimator;
        j.addProperty("speed",limbs.getSpeed());j.addProperty("previous_speed",limbs.getSpeed(0));j.addProperty("position",limbs.getPos());return j;
    }
}
