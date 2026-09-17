package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;
import net.minecraft.util.math.*;
import net.minecraft.entity.Entity;

public final class EntityAim {
    public static JsonObject select(MinecraftClient c,Vec3d eye,Vec3d end,double distance,boolean right) {
        int own=InputChannel.actor().get("entity_id").getAsInt();Entity target=null;Vec3d contact=null;
        for(var entity:c.world.getOtherEntities(c.player,new Box(eye,end).expand(1),e->e.getId()!=own&&e.canHit())) {
            var point=entity.getBoundingBox().expand(entity.getTargetingMargin()).raycast(eye,end);
            if(point.isPresent()&&eye.squaredDistanceTo(point.get())<distance){target=entity;contact=point.get();distance=eye.squaredDistanceTo(contact);}
        }
        if(target==null)return null;
        if(!right)for(var value:InputChannel.state.getAsJsonArray("actors")) {
            var a=value.getAsJsonObject();if(a.get("entity_id").getAsInt()==target.getId()) {
                var args=new JsonObject();args.add("target_actor_uuid",a.get("actor_uuid"));return ControlAim.operation("attack",args);
            }
        }
        var op=ControlAim.player(right?"interact_entity":"attack_entity");var args=op.getAsJsonObject("args");
        args.addProperty("entity_uuid",target.getUuidAsString());
        if(right) {
            var relative=contact.subtract(target.getPos());var hit=new JsonObject();
            hit.addProperty("x",relative.x);hit.addProperty("y",relative.y);hit.addProperty("z",relative.z);args.add("hit",hit);
        }
        return op;
    }
}
