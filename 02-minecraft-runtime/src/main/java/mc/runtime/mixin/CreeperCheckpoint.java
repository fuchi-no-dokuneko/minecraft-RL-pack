package mc.runtime.mixin;

import net.minecraft.entity.mob.CreeperEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(CreeperEntity.class)
public interface CreeperCheckpoint {
    @Accessor("currentFuseTime") int fuse();
    @Accessor("currentFuseTime") void fuse(int value);
    @Accessor("lastFuseTime") int previous();
    @Accessor("lastFuseTime") void previous(int value);
    @Accessor("headsDropped") int heads();
    @Accessor("headsDropped") void heads(int value);
}
