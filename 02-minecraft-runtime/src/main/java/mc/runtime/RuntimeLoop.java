package mc.runtime;

import com.google.gson.JsonObject;
import mc.contracts.WorldPacket;

public final class RuntimeLoop {
    public static void before(Core c) {
        if(c.boundary.failed)return;
        ResetCommand.tick(c);
        if(!c.ready) {
            if(Readiness.complete(c)) {
                if(!RuntimeCheckpoint.restore(c)) {
                    c.actors.reset();c.metrics.reset();
                    var baseline=new JsonObject();baseline.add("stop_spec",c.stops.baseline.deepCopy());
                    c.stops.reset(baseline);
                }
                EntityEpisodes.ready(c);c.recovery.baseline();c.ready=true;c.driver.start();
            }
            return;
        }
        WorldPacket packet;
        while((packet=c.inbox.poll())!=null)c.commands.accept(packet);
        if(c.server.getTickManager().shouldTick())Simulation.start(c);
    }
}
