package lab.minecraft;

import com.google.gson.*;
import net.minecraft.util.math.*;
import net.minecraft.registry.Registries;
import net.minecraft.nbt.NbtCompound;
import java.util.*;

public final class RegionState {
    public static JsonObject get(Hub h,BlockPos lo,BlockPos hi){
        var box=BlockBox.create(lo,hi);List<JsonObject> entities=new ArrayList<>(),actors=new ArrayList<>();
        for(var e:h.world().iterateEntities())if(box.contains(e.getBlockPos())){
            if(e instanceof Actor a){
                var value=ActorSnapshot.get(a);var nbt=new NbtCompound();a.writeNbt(nbt);
                value.addProperty("nbt",nbt.toString());actors.add(value);continue;
            }
            var nbt=new NbtCompound();e.writeNbt(nbt);
            entities.add(Json.object(Map.of("uuid",e.getUuidAsString(),"type",Registries.ENTITY_TYPE.getId(e.getType()).toString(),"nbt",nbt.toString())));
        }
        actors.sort(Comparator.comparing(a->a.get("actor_id").getAsString()));
        entities.sort(Comparator.comparing(e->e.get("uuid").getAsString()));
        var result=Json.object(PendingUpdates.get(h,lo,hi));
        result.add("actors",Json.GSON.toJsonTree(actors));result.add("entities",Json.GSON.toJsonTree(entities));
        result.add("region_effects",Json.GSON.toJsonTree(SpawnRules.effects));
        result.add("spawn_config",SpawnRules.snapshot());
        result.add("pregnancies",Json.GSON.toJsonTree(Breeding.pregnancies));
        result.add("deaths",Json.GSON.toJsonTree(h.deaths));
        result.add("spawn_state",Json.object(Map.of("serial",Spawns.serial,"random",SpawnRandom.state,"credit",Spawns.credit)));
        result.addProperty("birth_slots",h.birthSlots);
        result.addProperty("episode_id",h.episode);return result;
    }
}
