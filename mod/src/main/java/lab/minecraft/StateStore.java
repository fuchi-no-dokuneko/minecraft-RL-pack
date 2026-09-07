package lab.minecraft;

import com.google.gson.*;
import net.minecraft.nbt.*;
import net.minecraft.util.WorldSavePath;
import java.nio.file.*;

public final class StateStore {
    private static Path file(Hub h){return h.server.getSavePath(WorldSavePath.ROOT).resolve("data/rl-state.dat");}
    public static void save(Hub h){
        try{
            var o=Json.object(java.util.Map.of("episode",h.episode,"seed",h.seed,
                "deaths",h.deaths,"configs",SpawnRules.configs,
                "effects",SpawnRules.effects,"pregnancies",Breeding.pregnancies,
                "spawn",java.util.Map.of("serial",Spawns.serial,"random",SpawnRandom.state,"credit",Spawns.credit)));
            o.addProperty("birth_slots",h.birthSlots);o.add("spawn_regions",SpawnRegions.boxes);
            o.add("spawn_priority",Json.GSON.toJsonTree(SpawnRegions.priority));o.add("spawn_ledger",Json.GSON.toJsonTree(SpawnLedger.totals));
            o.add("events",Json.GSON.toJsonTree(h.events));
            NbtCompound nbt=new NbtCompound();nbt.putString("state",o.toString());
            Files.createDirectories(file(h).getParent());NbtIo.writeCompressed(nbt,file(h));
        }catch(Exception e){throw new IllegalStateException("STATE_SAVE_FAILED",e);}
    }
    public static void load(Hub h){
        if(!Files.exists(file(h)))return;
        try{
            var nbt=NbtIo.readCompressed(file(h),NbtSizeTracker.ofUnlimitedBytes());
            var o=Json.parse(nbt.getString("state"));h.episode=o.get("episode").getAsString();h.seed=o.get("seed").getAsLong();
            h.birthSlots=Json.num(o,"birth_slots",-1);SpawnPersistence.load(o);
            if(o.has("events"))for(var event:o.getAsJsonArray("events"))h.events.add(event.getAsJsonObject());
            if(o.has("spawn")){
                var spawn=o.getAsJsonObject("spawn");Spawns.serial=spawn.get("serial").getAsLong();SpawnRandom.state=spawn.get("random").getAsLong();
                spawn.getAsJsonObject("credit").entrySet().forEach(e->Spawns.credit.put(e.getKey(),e.getValue().getAsBigDecimal()));
            }
            o.getAsJsonObject("deaths").entrySet().forEach(e->h.deaths.put(e.getKey(),e.getValue().getAsJsonObject()));
            o.getAsJsonObject("configs").entrySet().forEach(e->SpawnRules.configs.put(e.getKey(),e.getValue().getAsJsonObject()));
            for(var e:o.getAsJsonArray("effects"))SpawnRules.effects.add(e.getAsJsonObject());
            for(var e:o.getAsJsonArray("pregnancies"))Breeding.pregnancies.add(e.getAsJsonObject());
        }catch(Exception e){throw new IllegalStateException("STATE_LOAD_FAILED",e);}
    }
}
