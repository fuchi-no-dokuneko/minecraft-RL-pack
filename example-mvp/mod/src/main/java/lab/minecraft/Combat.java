package lab.minecraft;

import lab.minecraft.rpc.Wire;
import java.util.Map;

public final class Combat {
    static void validate(Hub h,Actor a,Wire.ActorAction q){
        Actor target=h.actor(q.getTargetId());
        double range=q.getKind().equals("shoot")?16:3;
        if(a.distanceTo(target)>range)throw new IllegalArgumentException("OUT_OF_RANGE");
        if(a.data.faction.equals(target.data.faction))throw new IllegalArgumentException("FRIENDLY_TARGET");
        if(h.tick()<a.data.shoot_ready)throw new IllegalArgumentException("COOLDOWN");
        if(q.getKind().equals("shoot")){
            if(!a.getMainHandStack().isOf(Registry.GUN))throw new IllegalArgumentException("NO_EQUIPPED_GUN");
            if(Loadout.ammo(a)<=0)throw new IllegalArgumentException("NO_AMMO");
            if(Loadout.durability(a)<=0)throw new IllegalArgumentException("BROKEN_GUN");
        }
    }
    static void hit(Hub h,Actor a,Wire.ActorAction q){
        validate(h,a,q);Actor target=h.actor(q.getTargetId());
        a.data.shoot_ready=h.tick()+5;
        if(q.getKind().equals("shoot")){
            a.inventory.get(1).decrement(1);a.getMainHandStack().setDamage(a.getMainHandStack().getDamage()+1);
            a.data.ammo=Loadout.ammo(a);a.data.durability=Loadout.durability(a);
            Bullet.fire(h,a,target);return;
        }
        target.timeUntilRegen=0;
        target.damage(h.world().getDamageSources().mobAttack(a),4);
        h.event("hit",Map.of("source",a.data.actor_id,"target",target.data.actor_id,"health",target.getHealth()));
    }
}
