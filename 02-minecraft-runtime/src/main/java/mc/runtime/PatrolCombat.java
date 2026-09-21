package mc.runtime;

public final class PatrolCombat {
    public static void tick(Core c,ActorState a) {
        var s=a.patrol;var p=(HumanPlayer)a.entity;var target=s.target;
        var delta=target.getPos().subtract(p.getPos());
        float yaw=(float)Math.toDegrees(Math.atan2(-delta.x,delta.z));
        p.setYaw(yaw);p.setHeadYaw(yaw);p.bodyYaw=yaw;
        if(PatrolRanged.tick(c,a))return;
        double range=p.getEntityInteractionRange();
        if(p.squaredDistanceTo(target)<=range*range&&p.canSee(target)) {
            s.pathStatus="IN_RANGE";
            if(p.getAttackCooldownProgress(.5f)>=1) {
                p.attack(target);var enemy=c.actors.find(target);
                c.events.emit("PATROL_ATTACK",Events.fields("actor_uuid",a.id,
                    "target_actor_uuid",enemy==null?null:enemy.id,"item",p.getMainHandStack().isEmpty()?null:ItemData.encode(c,p.getMainHandStack())));
            }
        } else PatrolSystem.move(c,a,target.getPos());
    }
}
