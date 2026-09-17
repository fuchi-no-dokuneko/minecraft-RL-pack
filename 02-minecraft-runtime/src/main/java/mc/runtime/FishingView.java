package mc.runtime;

import com.google.gson.JsonObject;
import mc.runtime.mixin.FishingState;
import net.minecraft.entity.projectile.FishingBobberEntity;

public final class FishingView {
    public static JsonObject read(FishingBobberEntity b) {
        var state=(FishingState)b;
        return Events.fields("entity_uuid",b.getUuidAsString(),"entity_id",b.getId(),
            "entity_age",b.age,"yaw",b.getYaw(),"pitch",b.getPitch(),
            "position",new double[]{b.getX(),b.getY(),b.getZ()},"open_water",b.isInOpenWater(),
            "bite",state.hookTicks()>0,"hook_ticks",state.hookTicks(),"wait_ticks",state.waitTicks(),
            "travel_ticks",state.travelTicks(),"hooked_entity_uuid",b.getHookedEntity()==null?null:b.getHookedEntity().getUuidAsString());
    }
}
