package mc.runtime.mixin;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;
import net.minecraft.world.tick.*;
import it.unimi.dsi.fastutil.longs.Long2ObjectMap;

@Mixin(WorldTickScheduler.class)
public interface ScheduledAccess<T> {
    @Accessor("chunkTickSchedulers") Long2ObjectMap<ChunkTickScheduler<T>> schedulers();
}
