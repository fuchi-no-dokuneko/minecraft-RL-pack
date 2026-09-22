package mc.runtime;

import net.minecraft.entity.*;
import net.minecraft.entity.passive.IronGolemEntity;
import net.minecraft.entity.player.PlayerEntity;

/** Native target goals only; this object is never spawned or physically ticked. */
public final class PatrolDecision extends IronGolemEntity {
    private final HumanPlayer owner;
    PatrolDecision(HumanPlayer player,PatrolState state) {
        super(EntityType.IRON_GOLEM,player.getServerWorld());owner=player;
        setAngerTime(state.angerTicks);setAngryAt(state.angryAt);setTarget(state.target);
    }
    @Override public boolean isTeammate(Entity other) {
        return owner==null?super.isTeammate(other):other==owner||owner.isTeammate(other);
    }
    @Override public boolean canTarget(LivingEntity other) {
        return other!=owner&&super.canTarget(other);
    }
    LivingEntity select(Core c,ActorState actor) {
        var s=actor.patrol;
        refreshPositionAndAngles(owner.getX(),owner.getY(),owner.getZ(),owner.getYaw(),owner.getPitch());
        age=owner.age;getVisibilityCache().clear();
        getRandom().setSeed(c.randoms.get("patrol_target:"+actor.id).nextLong());
        if(owner.getLastAttackedTime()!=s.lastHurt) {
            s.lastHurt=owner.getLastAttackedTime();setAttacker(owner.getAttacker());
        }
        if(getTarget() instanceof PlayerEntity p&&!p.isAlive())forgive(p);
        targetSelector.tick();tickAngerLogic(owner.getServerWorld(),true);
        s.angerTicks=getAngerTime();s.angryAt=getAngryAt();return getTarget();
    }
}
