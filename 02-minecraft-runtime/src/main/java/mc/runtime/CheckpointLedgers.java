package mc.runtime;

import net.minecraft.nbt.NbtCompound;
import com.google.gson.*;
import java.math.BigDecimal;

public final class CheckpointLedgers {
    public static void write(Core c,NbtCompound n) {
        StateJson.put(n,"deaths",c.life.deaths.values());StateJson.put(n,"economy_counters",c.economy.counters);
        StateJson.put(n,"transactions",c.economy.transactions);StateJson.put(n,"spawn_credit",c.spawns.credit);
        StateJson.put(n,"spawn_ledger",c.spawns.ledger.counters);StateJson.put(n,"spawn_effects",c.spawns.effects.entries);
        var random=new JsonObject();c.randoms.streams.forEach((key,r)->random.addProperty(key,r.state));StateJson.put(n,"random",random);
    }
    public static void read(Core c,NbtCompound n) {
        StateJson.get(n,"deaths").getAsJsonArray().forEach(v->{var d=StateJson.GSON.fromJson(v,Death.class);c.life.deaths.put(d.id,d);});
        StateJson.get(n,"economy_counters").getAsJsonObject().entrySet().forEach(e->c.economy.counters.put(e.getKey(),e.getValue().getAsLong()));
        StateJson.get(n,"transactions").getAsJsonArray().forEach(v->c.economy.transactions.add(v.getAsJsonObject()));
        StateJson.get(n,"spawn_credit").getAsJsonObject().entrySet().forEach(e->c.spawns.credit.put(e.getKey(),new BigDecimal(e.getValue().getAsString())));
        StateJson.get(n,"spawn_ledger").getAsJsonObject().entrySet().forEach(e->c.spawns.ledger.counters.put(e.getKey(),StateJson.GSON.fromJson(e.getValue(),long[].class)));
        StateJson.get(n,"spawn_effects").getAsJsonArray().forEach(v->c.spawns.effects.entries.add(StateJson.GSON.fromJson(v,SpawnEffects.Effect.class)));
        StateJson.get(n,"random").getAsJsonObject().entrySet().forEach(e->{var r=new StateRandom(0);r.state=e.getValue().getAsLong();c.randoms.streams.put(e.getKey(),r);});
        c.economy.begin();
    }
}
