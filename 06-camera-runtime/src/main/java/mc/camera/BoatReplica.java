package mc.camera;

import com.google.gson.JsonObject;
import mc.camera.mixin.BoatVisualState;
import net.minecraft.entity.Entity;
import net.minecraft.entity.vehicle.BoatEntity;

public final class BoatReplica {
    public static void apply(Entity e,JsonObject view) {
        if(!(e instanceof BoatEntity b)||!view.has("boat_animation"))return;
        var a=view.getAsJsonObject("boat_animation");var state=(BoatVisualState)b;
        var paddles=a.getAsJsonArray("paddles");b.setPaddleMovings(paddles.get(0).getAsBoolean(),paddles.get(1).getAsBoolean());
        var phases=a.getAsJsonArray("phases");for(int i=0;i<2;i++)state.phases()[i]=phases.get(i).getAsFloat();
        var bubble=a.getAsJsonArray("bubble");state.previousBubble(bubble.get(0).getAsFloat());state.bubble(bubble.get(1).getAsFloat());
        b.setDamageWobbleTicks(a.get("damage_ticks").getAsInt());b.setDamageWobbleSide(a.get("damage_side").getAsInt());
        b.setDamageWobbleStrength(a.get("damage_strength").getAsFloat());
    }
}
