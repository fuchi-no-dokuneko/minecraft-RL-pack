package mc.runtime.mixin;

import java.util.*;
import net.minecraft.entity.ai.goal.*;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(GoalSelector.class)
public interface SelectorCheckpoint {
    @Accessor("goalsByControl") Map<Goal.Control,PrioritizedGoal> controls();
    @Accessor("disabledControls") EnumSet<Goal.Control> disabled();
}
