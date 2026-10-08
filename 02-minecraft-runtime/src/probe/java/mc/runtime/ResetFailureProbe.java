package mc.runtime;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import java.nio.file.*;

/** A test-only fixture announces readiness; the Python client submits Reset. */
public final class ResetFailureProbe implements ModInitializer {
    boolean done;
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.reset_failure"))return;
        ServerTickEvents.END_SERVER_TICK.register(s->{
            var c=RuntimeMod.active;if(done||c==null||!c.ready)return;done=true;
            try {Files.writeString(Path.of("reset_failure-ready.json"),c.snapshot().toString());}
            catch(Exception e){throw new IllegalStateException(e);}
        });
    }
}
