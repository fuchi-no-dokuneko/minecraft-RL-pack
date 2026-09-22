package mc.runtime;

import net.minecraft.nbt.NbtCompound;
import net.minecraft.util.math.Vec3d;
import java.util.*;

public final class PatrolCheckpoint {
    public static void read(Core c,NbtCompound n) {
        var a=c.actors.require(n.getString("actor"));var saved=StateJson.get(n,"patrol").getAsJsonObject();var p=a.patrol;
        var points=new ArrayList<Vec3d>();
        saved.getAsJsonArray("waypoints").forEach(v->{var q=v.getAsJsonObject();points.add(new Vec3d(q.get("x").getAsDouble(),q.get("y").getAsDouble(),q.get("z").getAsDouble()));});
        p.waypoints=points;p.index=saved.get("waypoint_index").getAsInt();p.dwell=saved.get("dwell_ticks").getAsInt();
        p.until=saved.get("dwell_until").getAsLong();p.loop=saved.get("loop").getAsBoolean();p.mode=saved.get("state").getAsString();
        p.source=saved.get("source_human_r").getAsString();p.pathStatus=saved.get("path_status").getAsString();
        p.angerTicks=saved.has("anger_ticks")?saved.get("anger_ticks").getAsInt():0;
        if(saved.has("angry_at")&&!saved.get("angry_at").isJsonNull())p.angryAt=UUID.fromString(saved.get("angry_at").getAsString());
        if(saved.has("target_actor_uuid")) {
            var target=c.actors.all.get(saved.get("target_actor_uuid").getAsString());if(target!=null)p.target=target.entity;
        } else if(saved.has("target_entity_uuid"))p.target=(net.minecraft.entity.LivingEntity)((net.minecraft.server.world.ServerWorld)a.entity.getWorld()).getEntity(UUID.fromString(saved.get("target_entity_uuid").getAsString()));
    }
}
