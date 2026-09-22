package mc.runtime;

import net.minecraft.nbt.NbtCompound;
import com.google.gson.*;

public final class CheckpointConfig {
    public static void write(Core c,NbtCompound n) {
        n.putString("episode",c.episode);n.putString("scene",c.scene);n.putLong("seed",c.seed);n.putLong("tick",c.clock.tick);
        StateJson.put(n,"rules",c.rules.data);StateJson.put(n,"reset_rules",c.resetRules.data);
        StateJson.put(n,"initial_actors",c.initialActors);
        StateJson.put(n,"reset_stop",c.stops.baseline);
        StateJson.put(n,"task_definition",c.taskDefinition);
        StateJson.put(n,"cycle",c.cycle.json());
        StateJson.put(n,"stop",Events.fields("castle",c.stops.castle,"limit",c.stops.limit,"actor",c.stops.actor,"completed",c.stops.completed));
    }
    public static void read(Core c,NbtCompound n) {
        c.episode=n.getString("episode");c.scene=n.getString("scene");c.seed=n.getLong("seed");c.clock.tick=n.getLong("tick");
        c.rules=c.baseline.with(StateJson.get(n,"rules").getAsJsonObject());
        c.resetRules=c.baseline.with(StateJson.get(n,"reset_rules").getAsJsonObject());
        var actors=StateJson.get(n,"initial_actors");c.initialActors=actors.isJsonNull()?null:actors.getAsJsonArray();
        var cycle=StateJson.get(n,"cycle").getAsJsonObject();
        c.cycle.phase=cycle.get("phase").getAsString();c.cycle.elapsed=cycle.get("phase_elapsed_ticks").getAsLong();
        c.cycle.night=cycle.get("night_index").getAsInt();c.cycle.stage=cycle.get("night_stage").getAsInt();
        var stop=StateJson.get(n,"stop").getAsJsonObject();
        c.stops.castle=stop.get("castle").getAsBoolean();c.stops.limit=stop.get("limit").getAsLong();
        c.stops.actor=stop.get("actor").getAsString();c.stops.completed=stop.get("completed").getAsString();
        c.stops.baseline=n.contains("reset_stop")?StateJson.get(n,"reset_stop").getAsJsonObject():
            Events.fields("castle_success",c.stops.castle,"tick_limit",c.stops.limit,"actor_uuid",c.stops.actor);
        c.taskDefinition=n.contains("task_definition")?StateJson.get(n,"task_definition").getAsJsonObject():new JsonObject();
        c.spawns.reload();
    }
}
