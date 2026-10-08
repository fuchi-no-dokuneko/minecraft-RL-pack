package mc.runtime.mixin;

import net.minecraft.entity.mob.MobEntity;
import net.minecraft.entity.ai.goal.GoalSelector;
import net.minecraft.entity.ai.control.BodyControl;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(MobEntity.class)
public interface MobGoalsCheckpoint {
    @Accessor("goalSelector") GoalSelector goals();
    @Accessor("targetSelector") GoalSelector targets();
    @Accessor("bodyControl") BodyControl body();
}
