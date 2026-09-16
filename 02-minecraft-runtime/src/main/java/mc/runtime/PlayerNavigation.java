package mc.runtime;

import net.minecraft.entity.ai.pathing.*;
import net.minecraft.entity.mob.MobEntity;
import net.minecraft.util.math.BlockPos;

public final class PlayerNavigation extends MobNavigation {
    public PlayerNavigation(MobEntity entity) {super(entity,entity.getWorld());}
    @Override protected PathNodeNavigator createPathNodeNavigator(int range) {
        nodeMaker=new LandPathNodeMaker() {
            @Override public PathNodeType getNodeType(PathContext context,int x,int y,int z,MobEntity mob) {
                if(!mob.getWorld().getWorldBorder().contains(new BlockPos(x,y,z)))return PathNodeType.BLOCKED;
                return super.getNodeType(context,x,y,z,mob);
            }
        };
        nodeMaker.setCanEnterOpenDoors(true);
        return new PathNodeNavigator(nodeMaker,range);
    }
}
