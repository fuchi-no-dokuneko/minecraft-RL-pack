package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.util.math.BlockPos;
import net.minecraft.registry.Registries;

public final class ReferenceMotion {
    static boolean ready(MinecraftClient c,JsonObject v) {
        if(v.get("case").getAsString().equals("shield")&&!c.player.getMainHandStack().isOf(net.minecraft.item.Items.SHIELD))return false;
        if(c.player.squaredDistanceTo(v.get("x").getAsDouble(),v.get("y").getAsDouble(),-12.5)>.01)return false;
        for(var item:v.getAsJsonArray("blocks")) {
            var b=item.getAsJsonObject();var pos=new BlockPos(b.get("x").getAsInt(),b.get("y").getAsInt(),b.get("z").getAsInt());
            if(!c.world.isChunkLoaded(pos)||!Registries.BLOCK.getId(c.world.getBlockState(pos).getBlock()).toString().equals(b.get("block").getAsString()))return false;
        }
        return true;
    }
    static void reset(MinecraftClient c,JsonObject v) {
        var state=(mc.camera.mixin.ReferenceState)c.player;
        state.sprintTimer(0);state.lastSprint(false);state.lastSneak(false);state.crouch(false);state.autoJump(0);
        c.player.input=new net.minecraft.client.input.KeyboardInput(c.options);
        c.player.setPose(net.minecraft.entity.EntityPose.STANDING);
        var p=c.player;p.setVelocity(0,0,0);p.setOnGround(!v.get("case").getAsString().equals("fall"));
        p.setYaw(-90);p.setPitch(0);p.setSprinting(false);p.setSneaking(false);p.fallDistance=0;
        c.options.getAutoJump().setValue(false);
        if(v.get("case").getAsString().equals("shield"))p.setCurrentHand(net.minecraft.util.Hand.MAIN_HAND);
    }
    static void input(MinecraftClient c,JsonObject v) {
        String kind=v.get("case").getAsString();
        c.options.forwardKey.setPressed(!kind.equals("fall"));
        c.options.jumpKey.setPressed(kind.equals("jump"));
        c.options.sprintKey.setPressed(kind.equals("sprint"));
        c.options.sneakKey.setPressed(kind.equals("sneak"));
        c.options.useKey.setPressed(kind.equals("shield"));
    }
    public static JsonObject state(PlayerEntity p) {
        var s=new JsonObject();var position=new JsonArray();var velocity=new JsonArray();
        for(double v:new double[]{p.getX(),p.getY(),p.getZ()})position.add(Math.round(v*1e6)/1e6d);
        for(double v:new double[]{p.getVelocity().x,p.getVelocity().y,p.getVelocity().z})velocity.add(Math.round(v*1e6)/1e6d);
        s.add("position",position);s.add("velocity",velocity);s.addProperty("ground",p.isOnGround());
        s.addProperty("sprint",p.isSprinting());s.addProperty("sneak",p.isSneaking());return s;
    }
}
