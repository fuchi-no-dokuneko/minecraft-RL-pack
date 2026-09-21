package mc.runtime;

import net.minecraft.entity.EntityType;
import net.minecraft.entity.mob.ZombieEntity;
import net.minecraft.registry.tag.FluidTags;

/** Unspawned navigation body; copying fluid state never simulates a second mob. */
public final class PathPlanner extends ZombieEntity {
    public PathPlanner(HumanPlayer player){super(EntityType.ZOMBIE,player.getServerWorld());}
    public void synchronize(HumanPlayer player) {
        refreshPositionAndAngles(player.getX(),player.getY(),player.getZ(),player.getYaw(),0);
        setOnGround(player.isOnGround());setPose(player.getPose());
        touchingWater=player.isTouchingWater();
        fluidHeight.put(FluidTags.WATER,player.getFluidHeight(FluidTags.WATER));
        fluidHeight.put(FluidTags.LAVA,player.getFluidHeight(FluidTags.LAVA));
    }
}
