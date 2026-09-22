package mc.probe;

import com.google.gson.*;
import net.minecraft.entity.player.PlayerEntity;

public final class PlayerMotionState {
    static JsonObject read(PlayerEntity p) {
        var s=new JsonObject();var position=new JsonArray();var velocity=new JsonArray();
        for(double v:new double[]{p.getX(),p.getY(),p.getZ()})position.add(Math.round(v*1e6)/1e6d);
        for(double v:new double[]{p.getVelocity().x,p.getVelocity().y,p.getVelocity().z})velocity.add(Math.round(v*1e6)/1e6d);
        s.add("position",position);s.add("velocity",velocity);s.addProperty("ground",p.isOnGround());
        s.addProperty("sprint",p.isSprinting());s.addProperty("sneak",p.isSneaking());
        s.addProperty("swim",p.isSwimming());s.addProperty("glide",p.isFallFlying());return s;
    }
}
