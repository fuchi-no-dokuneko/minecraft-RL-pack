package mc.runtime;

import com.google.gson.JsonObject;
import java.util.*;

public final class Reset {
    public static void apply(Core core,JsonObject args) {
        if(core.clock.pending!=null||PlayActions.queued!=null)throw new IllegalArgumentException("BUSY");
        args=core.stops.resetArgs(args);
        String scene=args.has("scene")?args.get("scene").getAsString():core.scene;
        if(!Set.of("castle_smoke","gameplay").contains(scene))throw new IllegalArgumentException("CONFIG_INVALID");
        long seed=args.has("seed")?args.get("seed").getAsLong():core.seed;
        var base=args.has("scene")?core.baseline:core.resetRules;
        var rules=args.has("config")?base.with(args.getAsJsonObject("config")):base;
        var stock=Stock.read(core,rules.data.getAsJsonArray("initial_stock"));
        SceneEdits.validate(core,rules.data.getAsJsonArray("scene_blocks"));
        var actors=args.has("actors")?args.getAsJsonArray("actors").deepCopy():args.has("scene")?null:core.initialActors;
        if(actors!=null)ActorLayout.validate(actors,rules);
        HumanTemplate.validate(core,rules);
        if(args.has("stop_spec"))StopRules.validate(args.getAsJsonObject("stop_spec"));
        InitialStop.validate(core,scene,rules,actors,args);
        var task=TaskConfig.prepare(core,args);
        try {
        core.recovery.beforeReset();core.terrain.restoring=true;
        ActorRemoval.recordReset(core);
        PlayActions.clear();core.clock.mode="FROZEN";
        core.server.getTickManager().setFrozen(true);core.server.getTickManager().step();
        core.initialActors=actors;
        core.taskDefinition=task;
        core.scene=scene;core.seed=seed;core.rules=rules;core.resetRules=rules;core.clock.tick=0;
        core.episode=UUID.randomUUID().toString();core.events.reset();core.randoms.reset();
        core.server.getOverworld().random.setSeed(seed);
        core.snapshots.clear();core.regions.clear();
        core.economy.reset();core.spawns.reset();
        core.storage.reset(stock);
        core.life.deaths.clear();core.souls.ground.clear();core.damage.entries.clear();core.cycle.reset();
        core.terrain.restore();
        core.terrain.schedules.restore();
        core.terrain.events.restore();
        SceneEdits.restore(core);Scene.build(core.server.getOverworld());SceneEdits.apply(core);
        EconomyStations.build(core);core.actors.reset();core.metrics.reset();
        core.stops.reset(args);
        core.recovery.baseline();
        } catch(RuntimeException error){ResetFault.quarantine(core,error);throw error;}
        finally {core.terrain.restoring=false;}
    }
}
