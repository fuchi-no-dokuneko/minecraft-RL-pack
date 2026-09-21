package mc.runtime.mixin;

import net.minecraft.advancement.*;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;
import java.util.Map;

@Mixin(PlayerAdvancementTracker.class)
public interface AdvancementRecords {
    @Accessor("progress") Map<AdvancementEntry,AdvancementProgress> records();
}
