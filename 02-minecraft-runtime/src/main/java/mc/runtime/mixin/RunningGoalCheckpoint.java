package mc.runtime.mixin;

import net.minecraft.entity.ai.goal.PrioritizedGoal;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(PrioritizedGoal.class)
public interface RunningGoalCheckpoint {
    @Accessor("running") void running(boolean value);
}
