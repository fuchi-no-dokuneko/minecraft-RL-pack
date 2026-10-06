package mc.runtime.mixin;

import mc.runtime.TerrainScheduleChanges;
import net.minecraft.world.tick.*;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(WorldTickScheduler.class)
public abstract class ScheduleMutation {
    @Inject(method="scheduleTick",at=@At("HEAD"))
    private void track(OrderedTick<?> tick,CallbackInfo ci) {
        TerrainScheduleChanges.scheduled(this,tick.pos());
    }
}
