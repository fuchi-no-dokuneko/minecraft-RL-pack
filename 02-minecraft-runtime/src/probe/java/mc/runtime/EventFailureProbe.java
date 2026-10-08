package mc.runtime;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import java.nio.file.*;

public final class EventFailureProbe implements ModInitializer {
    boolean done;
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.event_failure"))return;
        ServerTickEvents.END_SERVER_TICK.register(s->{
            var c=RuntimeMod.active;if(c==null||!c.ready)return;
            NativeFaultFixture.tick(c);if(done)return;done=true;
            try{Files.writeString(Path.of("event_failure-ready.json"),c.snapshot().toString());}
            catch(Exception e){throw new IllegalStateException(e);}
        });
    }
}
