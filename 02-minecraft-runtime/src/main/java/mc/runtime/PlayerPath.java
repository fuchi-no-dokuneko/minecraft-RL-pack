package mc.runtime;

import net.minecraft.entity.EntityType;
import net.minecraft.entity.mob.ZombieEntity;
import net.minecraft.entity.ai.pathing.Path;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.util.math.*;

/** Uses an unspawned vanilla path planner; only the real player's input moves. */
public final class PlayerPath {
    private final ZombieEntity planner;
    private final PlayerNavigation navigation;
    private Path path;
    private BlockPos goal;
    private long refresh;
    public PlayerPath(HumanPlayer player) {
        planner=new ZombieEntity(EntityType.ZOMBIE,player.getServerWorld());
        planner.getAttributeInstance(EntityAttributes.GENERIC_FOLLOW_RANGE).setBaseValue(64);
        navigation=new PlayerNavigation(planner);navigation.setCanSwim(true);
    }
    public boolean move(Core c,ActorState a,Vec3d target) {
        var p=(HumanPlayer)a.entity;var desired=BlockPos.ofFloored(target);
        if(path==null||!desired.equals(goal)||c.clock.tick>=refresh) {
            planner.refreshPositionAndAngles(p.getX(),p.getY(),p.getZ(),p.getYaw(),0);
            planner.setOnGround(p.isOnGround());goal=desired;refresh=c.clock.tick+20;
            path=navigation.findPathTo(goal,0);
        }
        if(path==null||!path.reachesTarget())return false;
        while(!path.isFinished()&&near(p.getPos(),path.getNodePosition(p),.3))path.next();
        Vec3d point=path.isFinished()?target:path.getNodePosition(p);
        var delta=point.subtract(p.getPos());double length=Math.hypot(delta.x,delta.z);
        if(length>0) {double amount=Math.min(1,length/.25);a.dx=delta.x/length*amount;a.dz=delta.z/length*amount;}
        a.jump=point.y>p.getY()+.4&&p.isOnGround();return true;
    }
    public static boolean near(Vec3d a,Vec3d b,double horizontal) {
        return Math.hypot(a.x-b.x,a.z-b.z)<=horizontal&&Math.abs(a.y-b.y)<.6;
    }
}
