package mc.runtime;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;

public final class RuntimeMod implements ModInitializer {
    public static volatile Core active;
    public void onInitialize() {
        Observers.install();
        FrameSignals.install();
        EntityEpisodes.install();
        TerrainSchedules.install();
        LaunchCapture.install();
        ServerLifecycleEvents.SERVER_STARTED.register(server -> {
            active = new Core(server);
            active.start();
        });
        ServerTickEvents.START_SERVER_TICK.register(server -> {
            if (active != null) RuntimeSafety.tick(active,true);
        });
        ServerTickEvents.END_SERVER_TICK.register(server -> {
            if (active != null) RuntimeSafety.tick(active,false);
        });
        ServerLifecycleEvents.SERVER_STOPPING.register(server -> {
            if (active != null) { active.close(); active = null; }
        });
    }
}
