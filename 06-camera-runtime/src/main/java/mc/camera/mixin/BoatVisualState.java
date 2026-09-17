package mc.camera.mixin;

import net.minecraft.entity.vehicle.BoatEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(BoatEntity.class)
public interface BoatVisualState {
    @Accessor("paddlePhases") float[] phases();
    @Accessor("bubbleWobble") void bubble(float value);
    @Accessor("lastBubbleWobble") void previousBubble(float value);
}
