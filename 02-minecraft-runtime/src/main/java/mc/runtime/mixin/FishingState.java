package mc.runtime.mixin;

import net.minecraft.entity.projectile.FishingBobberEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(FishingBobberEntity.class)
public interface FishingState {
    @Accessor("hookCountdown") int hookTicks();
    @Accessor("waitCountdown") int waitTicks();
    @Accessor("fishTravelCountdown") int travelTicks();
}
