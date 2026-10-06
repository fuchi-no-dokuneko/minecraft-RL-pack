package mc.runtime.mixin;

import java.util.*;
import net.minecraft.world.tick.*;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(ChunkTickScheduler.class)
public interface ChunkScheduledAccess<T> {
    @Accessor("ticks") List<Tick<T>> pendingTicks();
    @Accessor("ticks") void pendingTicks(List<Tick<T>> ticks);
    @Accessor("queuedTicks") Set<OrderedTick<?>> identities();
}
