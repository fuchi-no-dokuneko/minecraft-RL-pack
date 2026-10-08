package mc.runtime;

import java.util.List;

public final class Simulation {
    public static void start(Core core) {
        core.boundary.simulating=true;
        core.terrain.schedules.capture();
        core.terrain.events.capture();
        PlayActions.start(core);
        core.clock.tick++;core.cycle.tick();ReviveSchedule.tick(core);core.potions.refill();
        ActionTrace.step(core);
        core.storage.apply();
        for(var actor:List.copyOf(core.actors.all.values()))
            if(actor.skills.operation!=null&&actor.skills.operation.get("action_type").getAsString().equals("storage"))ActionCommit.run(core,actor);
        for(var actor:List.copyOf(core.actors.all.values()))ActionCommit.run(core,actor);
        PlayActions.applied(core);
        core.spawns.tick();
        Hunger.apply(core);core.actors.inputs();PatrolSystem.tick(core);core.actors.simulateHumans();
    }
    public static void finish(Core core) {
        TntCannon.advance(core);Hunger.apply(core);core.life.capture();core.metrics.update();PlayActions.expire(core);core.clock.finish();
    }
}
