package mc.runtime;

import com.google.gson.*;
import net.minecraft.entity.LivingEntity;
import net.minecraft.util.math.Vec3d;
import java.util.*;

public final class PatrolState {
    public List<Vec3d> waypoints=List.of();
    public int index,dwell,lastHurt=-1;
    public long until;
    public boolean loop;
    public String mode="PATROL",source="",pathStatus="IDLE";
    public LivingEntity target;
    public PlayerPath path;
    public PatrolDecision decision;
    public int angerTicks;
    public UUID angryAt;
    public JsonObject json(Core c) {
        var points=new JsonArray();waypoints.forEach(p->points.add(Events.fields("x",p.x,"y",p.y,"z",p.z)));
        var enemy=c.actors.find(target);
        return Events.fields("waypoints",points,"waypoint_index",index,"dwell_ticks",dwell,"dwell_until",until,
            "loop",loop,"state",mode,"source_human_r",source,"path_status",pathStatus,
            "anger_ticks",angerTicks,"angry_at",angryAt,
            "target_actor_uuid",enemy==null?null:enemy.id,"target_entity_uuid",target==null?null:target.getUuidAsString());
    }
    public void mode(Core c,ActorState a,String next) {
        if(mode.equals(next))return;mode=next;path=null;
        c.events.emit("PATROL_STATE",Events.fields("actor_uuid",a.id,"state",mode,"waypoint_index",index));
    }
}
