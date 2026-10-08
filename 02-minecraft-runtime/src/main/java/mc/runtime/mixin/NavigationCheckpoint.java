package mc.runtime.mixin;

import net.minecraft.entity.ai.pathing.*;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(EntityNavigation.class)
public interface NavigationCheckpoint {
    @Accessor("currentPath") void path(Path path);
}
