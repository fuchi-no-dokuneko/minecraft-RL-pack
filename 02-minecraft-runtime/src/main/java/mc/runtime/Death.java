package mc.runtime;

import net.minecraft.util.math.Vec3d;
import com.google.gson.JsonObject;
import java.util.UUID;

public final class Death {
    public final String id=UUID.randomUUID().toString(),actor,species,dimension;
    public final int life;
    public final long tick;
    public final Vec3d position;
    public String status="DEAD",schedule="WAIT_CD";
    public Death(Core c,ActorState a){actor=a.id;species=a.species;life=a.life;tick=c.clock.tick;position=a.entity.getPos();dimension=a.entity.getWorld().getRegistryKey().getValue().toString();}
    public JsonObject json(){return Events.fields("death_id",id,"actor_uuid",actor,"species",species,"life_index",life,
        "death_tick",tick,"dimension_id",dimension,"position",new double[]{position.x,position.y,position.z},"status",status,"schedule",schedule);}
}
