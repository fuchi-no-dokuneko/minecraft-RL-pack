package mc.runtime;

import com.google.gson.JsonArray;
import net.minecraft.server.world.ServerWorld;

final class CameraEquipment {
    static JsonArray read(Core c,ServerWorld world) {
        var rows=new JsonArray();
        for(var actor:c.actors.all.values())if(actor.entity.isAlive()&&actor.entity.getWorld()==world)
            rows.add(Events.fields("actor_uuid",actor.id,"entity_id",actor.entity.getId(),
                "entity_uuid",actor.entity.getUuidAsString(),"equipment",ActorEquipment.read(actor.entity)));
        return rows;
    }
}
