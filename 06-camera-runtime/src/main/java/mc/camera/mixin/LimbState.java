package mc.camera.mixin;

import net.minecraft.entity.LimbAnimator;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(LimbAnimator.class)
public interface LimbState {
    @Accessor("prevSpeed") void previousSpeed(float value);
    @Accessor("pos") void position(float value);
}
