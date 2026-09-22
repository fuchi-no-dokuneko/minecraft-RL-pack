package mc.camera.mixin;

import net.minecraft.client.network.ClientPlayerEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(ClientPlayerEntity.class)
public interface ReferenceState {
    @Accessor("ticksLeftToDoubleTapSprint") void sprintTimer(int n);
    @Accessor("lastSprinting") void lastSprint(boolean value);
    @Accessor("lastSneaking") void lastSneak(boolean value);
    @Accessor("inSneakingPose") void crouch(boolean value);
    @Accessor("ticksToNextAutojump") void autoJump(int n);
}
