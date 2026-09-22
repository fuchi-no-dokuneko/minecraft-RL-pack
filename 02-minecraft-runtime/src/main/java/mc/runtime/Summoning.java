package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.util.math.Vec3d;
import java.util.*;

public final class Summoning {
    public static JsonObject apply(Core c,net.minecraft.server.world.ServerWorld world,ActorState source,Vec3d p) {
        var candidates=SummonWeights.pool(c);
        if(candidates.isEmpty())return SpawnRecords.rejected(c,world,"SUMMON",p,"NO_CANDIDATE");
        var spaces=WorldLocations.nearby(world,p,c.rules.number("summon_radius"));int z=c.rules.integer("summon_z");
        if(spaces.size()<z)return SpawnRecords.rejected(c,world,"SUMMON",p,"NO_SPAWN_SPACE");
        var rng=c.randoms.get("summon");Collections.shuffle(spaces,rng);
        var ids=new ArrayList<String>();
        for(int i=0;i<z;i++) {
            String species=Weighted.draw(candidates,rng).getAsString();
            var pos=spaces.get(i);String id=new UUID(rng.nextLong(),rng.nextLong()).toString();
            var a=ActorFactory.createAt(c,world,id,species,pos,net.minecraft.entity.SpawnReason.COMMAND);c.actors.all.put(id,a);NightBonus.apply(c,a);
            ids.add(id);c.events.emit("SPAWN",Events.fields("actor_uuid",id,"species",species,
                "source","SUMMON","parent_actor_uuid",source.id,"seed",c.seed,"dimension_id",world.getRegistryKey().getValue().toString(),"position",new double[]{pos.x,pos.y,pos.z}));
            SpawnRecords.record(c,"SUMMON",species,pos,"OK",id);
        }
        return Events.fields("code","OK","count",z,"actor_uuids",ids);
    }
}
