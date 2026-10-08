package mc.probe;

import java.util.List;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.loader.api.FabricLoader;

/** The vanilla redstone JVM must never load classes requiring mc_runtime. */
public final class ProbeMod implements ModInitializer {
    public void onInitialize() {
        new RedstoneProbe().onInitialize();
        if(!FabricLoader.getInstance().isModLoaded("mc_runtime"))return;
        for(String name:List.of("SystemProbe","HungerProbe","StorageItems","PatrolProbe",
            "AutomationProbe","PotionDimensionsProbe","DimensionReloadProbe","PotionSwitchProbe",
            "MonsterProbe","PlayerProbe","PlayerItemsProbe","PlayerNativeProbe","PlayerTimedProbe","TntObjectProbe",
            "mc.runtime.ScheduleResetProbe","mc.runtime.CrashUndoProbe","mc.runtime.ResetFailureProbe","mc.runtime.SceneUndoProbe",
            "mc.runtime.EventFailureProbe","mc.runtime.SceneScheduleProbe")) {
            try {
                var probe=(ModInitializer)Class.forName(name.contains(".")?name:"mc.probe."+name)
                    .getDeclaredConstructor().newInstance();
                probe.onInitialize();
            }catch(ReflectiveOperationException e){throw new IllegalStateException("Probe initialization: "+name,e);}
        }
    }
}
