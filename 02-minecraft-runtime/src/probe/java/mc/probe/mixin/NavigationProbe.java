package mc.probe.mixin;

import net.minecraft.entity.ai.pathing.EntityNavigation;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(EntityNavigation.class)
public interface NavigationProbe {
    @Accessor("tickCount") int ticks();
    @Accessor("pathStartTime") int started();
    @Accessor("currentNodeMs") long waited();
    @Accessor("currentNodeTimeout") double timeout();
    @Accessor("lastActiveTickMs") long active();
    @Accessor("lastRecalculateTime") long recalculated();
}
