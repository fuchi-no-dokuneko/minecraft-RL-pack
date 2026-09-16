package mc.runtime;

import com.google.gson.*;
import net.minecraft.util.math.*;
import java.util.*;

public final class PatrolConfig {
    public static void validate(Core c,ActorState source,JsonObject args) {
        if(!source.species.equals("human_r"))throw new IllegalArgumentException("ACTOR_KIND_UNSUPPORTED");
        var a=c.actors.require(args.get("human_s_uuid").getAsString());
        if(!a.species.equals("human_s"))throw new IllegalArgumentException("ACTOR_KIND_UNSUPPORTED");
        if(!a.entity.isAlive())throw new IllegalArgumentException("ACTOR_DEAD");
        PlayerItems.integer(args,"dwell_ticks",0,Integer.MAX_VALUE);
        if(!args.getAsJsonPrimitive("loop").isBoolean())PlayerItems.bad();
        var points=points(args);if(points.isEmpty()||points.size()>256)PlayerItems.bad();
        var w=c.server.getOverworld();
        for(var p:points) {
            if(!Double.isFinite(p.x+p.y+p.z)||p.x< -15.7||p.x>15.7||p.z< -15.7||p.z>15.7||p.y<64||p.y>95)PlayerItems.bad();
            var box=a.entity.getBoundingBox().offset(p.subtract(a.entity.getPos()));
            if(w.getBlockCollisions(a.entity,box).iterator().hasNext()||w.getBlockState(BlockPos.ofFloored(p.add(0,-.01,0))).isAir())
                throw new IllegalArgumentException("BLOCKED_POSITION");
        }
    }
    static List<Vec3d> points(JsonObject args) {
        var result=new ArrayList<Vec3d>();
        for(var e:args.getAsJsonArray("waypoints")) {
            var p=e.getAsJsonObject();result.add(new Vec3d(p.get("x").getAsDouble(),p.get("y").getAsDouble(),p.get("z").getAsDouble()));
        }
        return result;
    }
    public static void apply(Core c,ActorState source,JsonObject args) {
        var a=c.actors.require(args.get("human_s_uuid").getAsString());var s=new PatrolState();
        s.waypoints=points(args);s.dwell=args.get("dwell_ticks").getAsInt();s.loop=args.get("loop").getAsBoolean();
        s.source=source.id;a.patrol=s;
        c.events.emit("PATROL_CONFIGURED",Events.fields("actor_uuid",a.id,"source_human_r",source.id,
            "request_id",source.skills.requestId,"patrol",s.json(c)));
    }
}
