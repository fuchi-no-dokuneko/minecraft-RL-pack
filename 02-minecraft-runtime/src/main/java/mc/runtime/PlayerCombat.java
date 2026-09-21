package mc.runtime;

import com.google.gson.JsonObject;

public final class PlayerCombat {
    public static void validate(Core c,ActorState a,JsonObject args) {
        if(!a.species.equals("human_r"))throw new IllegalArgumentException("ACTOR_KIND_UNSUPPORTED");
        var b=c.actors.require(args.get("target_actor_uuid").getAsString());
        if(a.entity.getWorld()!=b.entity.getWorld())throw new IllegalArgumentException("DIMENSION_MISMATCH");
        if(!b.entity.isAlive())throw new IllegalArgumentException("ACTOR_DEAD");
        var p=(HumanPlayer)a.entity;
        if(p.squaredDistanceTo(b.entity)>p.getEntityInteractionRange()*p.getEntityInteractionRange()||!p.canSee(b.entity))
            throw new IllegalArgumentException("OUT_OF_RANGE");
        if(p.getAttackCooldownProgress(.5f)<1)throw new IllegalArgumentException("COOLDOWN");
    }
    public static void attack(Core c,ActorState a,JsonObject args) {
        var b=c.actors.require(args.get("target_actor_uuid").getAsString());
        ((HumanPlayer)a.entity).attack(b.entity);
        c.events.emit("PLAYER_ATTACK",Events.fields("actor_uuid",a.id,"target_actor_uuid",b.id,"request_id",a.skills.requestId));
    }
}
