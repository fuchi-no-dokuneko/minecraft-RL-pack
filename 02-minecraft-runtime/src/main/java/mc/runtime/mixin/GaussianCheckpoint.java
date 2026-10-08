package mc.runtime.mixin;

import net.minecraft.util.math.random.GaussianGenerator;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(GaussianGenerator.class)
public interface GaussianCheckpoint {
    @Accessor("nextNextGaussian") double next();
    @Accessor("nextNextGaussian") void next(double value);
    @Accessor("hasNextGaussian") boolean cached();
    @Accessor("hasNextGaussian") void cached(boolean value);
}
