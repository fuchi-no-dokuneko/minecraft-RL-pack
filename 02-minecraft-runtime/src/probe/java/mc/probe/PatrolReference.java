package mc.probe;

import net.minecraft.entity.EntityType;
import net.minecraft.entity.passive.IronGolemEntity;
import net.minecraft.server.world.ServerWorld;

public final class PatrolReference extends IronGolemEntity {
    PatrolReference(ServerWorld world){super(EntityType.IRON_GOLEM,world);getRandom().setSeed(11);}
    void select(){getVisibilityCache().clear();targetSelector.tick();tickAngerLogic((ServerWorld)getWorld(),true);}
}
