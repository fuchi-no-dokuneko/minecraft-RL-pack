package mc.runtime.mixin;

import net.minecraft.entity.ai.pathing.PathNodeType;
import net.minecraft.entity.ai.pathing.PathNodeTypeCache;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(PathNodeTypeCache.class)
public interface PathCacheReset {
    @Accessor("cache") PathNodeType[] entries();
}
