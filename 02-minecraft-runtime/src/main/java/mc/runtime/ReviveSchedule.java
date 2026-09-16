package mc.runtime;

import java.util.Set;

public final class ReviveSchedule {
    public static void tick(Core c) {
        for(var d:c.life.deaths.values()) {
            var a=c.actors.require(d.actor);
            if(!d.status.equals("DEAD")||!Set.of("skeleton_r","zombie_r").contains(a.species))continue;
            if(c.clock.tick<d.tick+c.rules.integer("revive_cd_ticks"))continue;
            if(!c.cycle.phase.equals("NIGHT")){d.schedule="WAIT_NIGHT";continue;}
            var result=c.life.revive(d);d.schedule=result.get("code").getAsString();
        }
    }
}
