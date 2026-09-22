package mc.runtime;

import net.minecraft.entity.LivingEntity;

public final class PatrolTargets {
    public static LivingEntity select(ActorState a) {
        var p=(HumanPlayer)a.entity;var s=a.patrol;
        if(s.decision==null||s.decision.getWorld()!=p.getWorld())s.decision=new PatrolDecision(p,s);
        return s.decision.select(RuntimeMod.active,a);
    }
}
