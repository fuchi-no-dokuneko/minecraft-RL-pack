package mc.runtime;

import com.google.gson.JsonObject;
import java.util.*;

public final class Reset {
    public static void apply(Core core,JsonObject args) {
        if(core.clock.pending!=null)throw new IllegalArgumentException("BUSY");
        String scene=args.has("scene")?args.get("scene").getAsString():core.scene;
        if(!Set.of("castle_smoke","gameplay").contains(scene))throw new IllegalArgumentException("CONFIG_INVALID");
        long seed=args.has("seed")?args.get("seed").getAsLong():11;
        var rules=args.has("config")?core.baseline.with(args.getAsJsonObject("config")):core.baseline;
        var actors=args.has("actors")?args.getAsJsonArray("actors").deepCopy():null;
        if(actors!=null)ActorLayout.validate(actors);
        if(args.has("stop_spec"))StopRules.validate(args.getAsJsonObject("stop_spec"));
        core.initialActors=actors;
        core.scene=scene;core.seed=seed;core.rules=rules;core.clock.tick=0;
        core.episode=UUID.randomUUID().toString();core.events.reset();core.randoms.reset();
        core.snapshots.clear();
        core.economy.reset();
        core.life.deaths.clear();core.souls.ground.clear();core.damage.entries.clear();core.cycle.reset();
        Scene.build(core.server.getOverworld());EconomyStations.build(core);core.actors.reset();core.metrics.reset();
        core.stops.reset(args);
    }
}
