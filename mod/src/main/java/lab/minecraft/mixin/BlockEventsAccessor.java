package lab.minecraft.mixin;

import net.minecraft.server.world.ServerWorld;
import net.minecraft.server.world.BlockEvent;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;
import it.unimi.dsi.fastutil.objects.ObjectLinkedOpenHashSet;

@Mixin(ServerWorld.class)
public interface BlockEventsAccessor {
    @Accessor("syncedBlockEventQueue") ObjectLinkedOpenHashSet<BlockEvent> rl$getSyncedEvents();
    @Accessor("blockEventQueue") java.util.List<BlockEvent> rl$getBlockEvents();
}
