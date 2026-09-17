package mc.runtime.mixin;

import net.minecraft.server.network.ServerPlayerEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(ServerPlayerEntity.class)
public interface PlayerCheckpoint {
    @Accessor("joinInvulnerabilityTicks") int joinTicks();
    @Accessor("joinInvulnerabilityTicks") void joinTicks(int ticks);
}
