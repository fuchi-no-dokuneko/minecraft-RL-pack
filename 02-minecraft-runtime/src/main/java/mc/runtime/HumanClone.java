package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.util.math.Vec3d;
import net.minecraft.entity.SpawnReason;
import java.util.UUID;

public final class HumanClone {
    public static JsonObject create(Core c,JsonObject args,String request) {
        var source=c.actors.require(args.get("source_actor_uuid").getAsString());
        if(!(source.entity instanceof HumanPlayer))throw new IllegalArgumentException("ACTOR_KIND_UNSUPPORTED");
        var p=args.getAsJsonObject("position");
        double x=p.get("x").getAsDouble(),y=p.get("y").getAsDouble(),z=p.get("z").getAsDouble();
        if(!Double.isFinite(x)||!Double.isFinite(y)||!Double.isFinite(z))throw new IllegalArgumentException("CONFIG_INVALID");
        var position=new Vec3d(x,y,z);
        if(!Locations.legal(c,position))throw new IllegalArgumentException("BLOCKED_POSITION");
        c.boundary.committed=true;
        var random=c.randoms.get("clone");String id=new UUID(random.nextLong(),random.nextLong()).toString();
        var actor=ActorFactory.createAt(c,id,source.species,position,SpawnReason.COMMAND);
        c.actors.all.put(id,actor);
        c.occupancy.update();
        var event=Events.fields("actor_uuid",id,"source_actor_uuid",source.id,"species",source.species,
            "entity_uuid",actor.entity.getUuidAsString(),"source_type","CLONE_TEMPLATE","request_id",request);
        c.events.emit("HUMAN_CLONED",event);
        var result=c.commands.ok();result.add("actor",actor.json());result.addProperty("applied_tick",c.clock.tick);
        return result;
    }
}
