package mc.runtime.mixin;

import java.util.concurrent.atomic.AtomicLong;
import net.minecraft.util.math.random.*;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(CheckedRandom.class)
public interface RandomCheckpoint {
    @Accessor("seed") AtomicLong seed();
    @Accessor("gaussianGenerator") GaussianGenerator gaussian();
}
