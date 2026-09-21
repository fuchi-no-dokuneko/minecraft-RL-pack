package mc.runtime;

import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.mob.*;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.entity.ai.TargetPredicate;
import java.util.Comparator;

public final class PatrolTargets {
    private static final TargetPredicate SEARCH=TargetPredicate.createAttackable()
        .setBaseMaxDistance(16).ignoreVisibility();
    static boolean eligible(HumanPlayer p,LivingEntity e) {
        return e!=null&&e!=p&&e.isAlive()&&!e.isSpectator()&&!(e instanceof CreeperEntity)&&
            !(e instanceof PlayerEntity player&&player.isCreative())&&!p.isTeammate(e)&&p.squaredDistanceTo(e)<=256;
    }
    public static LivingEntity select(ActorState a) {
        var p=(HumanPlayer)a.entity;var s=a.patrol;
        if(p.getLastAttackedTime()!=s.lastHurt) {
            s.lastHurt=p.getLastAttackedTime();
            if(eligible(p,p.getAttacker()))return p.getAttacker();
        }
        if(eligible(p,s.target))return s.target;
        // Same ordinary hostile predicate as 1.21.1 IronGolemEntity's MobEntity target goal.
        return p.getServerWorld().getEntitiesByClass(MobEntity.class,p.getBoundingBox().expand(16,4,16),
            e->e instanceof Monster&&eligible(p,e)&&SEARCH.test(p,e)).stream()
            .min(Comparator.comparingDouble((MobEntity e)->p.squaredDistanceTo(e)).thenComparing(e->e.getUuidAsString())).orElse(null);
    }
}
