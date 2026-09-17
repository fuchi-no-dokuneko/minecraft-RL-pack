package mc.probe.mixin;

import net.minecraft.world.tick.*;
import it.unimi.dsi.fastutil.longs.Long2ObjectMap;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(WorldTickScheduler.class)
public interface ScheduleAccess<T> {
    @Accessor("chunkTickSchedulers") Long2ObjectMap<ChunkTickScheduler<T>> schedulers();
}
