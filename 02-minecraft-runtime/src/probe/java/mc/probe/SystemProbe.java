package mc.probe;

import net.fabricmc.api.ModInitializer;

public final class SystemProbe implements ModInitializer {
    public void onInitialize() {
        if(Boolean.getBoolean("mc.probe.system"))SystemRun.install();
    }
}
