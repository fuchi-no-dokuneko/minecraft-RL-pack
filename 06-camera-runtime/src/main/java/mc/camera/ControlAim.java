package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.util.math.*;
import net.minecraft.util.hit.*;
import net.minecraft.world.RaycastContext;

public final class ControlAim {
    public static Vec3d direction(MinecraftClient c){return Vec3d.fromPolar(c.player.getPitch(),c.player.getYaw()).normalize();}
    public static JsonObject operation(String type,JsonObject args) {
        var op=new JsonObject();op.addProperty("action_type",type);op.add("args",args);return op;
    }
    public static JsonObject player(String name) {
        var a=new JsonObject();a.addProperty("operation_id",name);return operation("player_interact",a);
    }
    public static JsonObject click(MinecraftClient c,boolean right) {
        var actor=InputChannel.actor();
        if(right)for(var e:actor.getAsJsonArray("inventory")) {
            var slot=e.getAsJsonObject();
            if(slot.get("slot").equals(actor.getAsJsonObject("player_screen").get("selected_slot"))&&
                slot.getAsJsonObject("stack").get("item_id").getAsString().equals("mc:tnt_cannon"))return player("use_item");
        }
        var p=actor.getAsJsonArray("position");
        var eye=new Vec3d(p.get(0).getAsDouble(),p.get(1).getAsDouble()+actor.get("eye_height").getAsDouble(),p.get(2).getAsDouble());
        var end=eye.add(direction(c).multiply(4.5));
        var hit=c.world.raycast(new RaycastContext(eye,end,RaycastContext.ShapeType.OUTLINE,RaycastContext.FluidHandling.NONE,c.player));
        double distance=eye.squaredDistanceTo(hit.getPos());JsonObject target=null;
        if(!right)for(var e:InputChannel.state.getAsJsonArray("actors")) {
            var a=e.getAsJsonObject();if(a.get("actor_uuid").equals(actor.get("actor_uuid")))continue;
            var entity=c.world.getEntityById(a.get("entity_id").getAsInt());if(entity==null)continue;
            var point=entity.getBoundingBox().raycast(eye,end);
            if(point.isPresent()&&eye.squaredDistanceTo(point.get())<distance){target=a;distance=eye.squaredDistanceTo(point.get());}
        }
        if(target!=null){var args=new JsonObject();args.add("target_actor_uuid",target.get("actor_uuid"));return operation("attack",args);}
        if(hit.getType()==HitResult.Type.BLOCK) {
            var op=player(right?"interact_block":"break_start");var args=op.getAsJsonObject("args");var pos=hit.getBlockPos();
            args.addProperty("x",pos.getX());args.addProperty("y",pos.getY());args.addProperty("z",pos.getZ());args.addProperty("face",hit.getSide().name());return op;
        }
        return right?player("use_item"):null;
    }
}
