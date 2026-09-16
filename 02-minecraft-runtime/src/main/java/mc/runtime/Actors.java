package mc.runtime;

import com.google.gson.*;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.mob.WitchEntity;
import java.util.*;

public final class Actors {
    final Core core;
    public final Map<String, ActorState> all = new LinkedHashMap<>();
    public Actors(Core core) { this.core=core; }
    public void reset() {
        all.values().forEach(a -> a.entity.discard()); all.clear();
        String id=UUID.nameUUIDFromBytes((core.worldId+":witch").getBytes()).toString();
        var entity = new WitchEntity(EntityType.WITCH,core.server.getOverworld());
        entity.refreshPositionAndAngles(.5,64,-14.5,0,0);
        entity.setPersistent(); entity.setAiDisabled(true);
        core.server.getOverworld().spawnEntity(entity);
        all.put(id,new ActorState(id,"witch_r",entity));
    }
    public ActorState require(String id) {
        var actor=all.get(id);
        if(actor==null) throw new IllegalArgumentException("ACTOR_UNKNOWN");
        return actor;
    }
    public void clearInputs() {
        all.values().forEach(a->{ a.dx=0;a.dz=0;a.entity.forwardSpeed=0;a.entity.sidewaysSpeed=0; });
    }
    public void inputs() {
        for(var a:all.values()) {
            double yaw=Math.toRadians(a.entity.getYaw());
            a.entity.setMovementSpeed((float)a.entity.getAttributeValue(
                net.minecraft.entity.attribute.EntityAttributes.GENERIC_MOVEMENT_SPEED));
            a.entity.forwardSpeed=(float)(-Math.sin(yaw)*a.dx+Math.cos(yaw)*a.dz);
            a.entity.sidewaysSpeed=(float)(Math.cos(yaw)*a.dx+Math.sin(yaw)*a.dz);
        }
    }
    public JsonArray snapshot() {
        var array=new JsonArray();all.values().forEach(a->array.add(a.json()));return array;
    }
}
