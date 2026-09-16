package mc.runtime;

import com.google.gson.JsonArray;
import net.minecraft.entity.mob.*;
import net.minecraft.util.math.Vec3d;

public final class CommandEffect {
    public static JsonArray apply(Core c,Vec3d p) {
        var out=new JsonArray();double r=c.rules.number("command_radius");
        for(var a:c.actors.all.values())if(a.entity.isAlive()&&Species.MONSTERS.contains(a.species)&&a.entity.getPos().squaredDistanceTo(p)<=r*r) {
            a.skills.commandTarget=p;a.skills.commandUntil=c.clock.tick+c.rules.integer("command_duration_ticks");
            a.skills.path="MOVING";((MobEntity)a.entity).getNavigation().startMovingTo(p.x,p.y,p.z,1);
            out.add(Events.fields("actor_uuid",a.id,"until",a.skills.commandUntil));
        }
        return out;
    }
    public static boolean tick(Core c,ActorState a) {
        var s=a.skills;if(s.commandTarget==null)return false;
        var mob=(MobEntity)a.entity;
        if(c.clock.tick>=s.commandUntil) {
            s.commandTarget=null;s.path="EXPIRED";mob.getNavigation().stop();
            c.events.emit("COMMAND_EXPIRED",Events.fields("actor_uuid",a.id));return false;
        }
        double tolerance=c.rules.number("target_tolerance");
        if(a.entity.getPos().squaredDistanceTo(s.commandTarget)<=tolerance*tolerance) {
            s.path="ARRIVED";mob.getNavigation().stop();mob.forwardSpeed=0;mob.sidewaysSpeed=0;
            if(mob instanceof CreeperEntity creeper)((mc.runtime.mixin.CreeperBlast)creeper).blast();
            return true;
        }
        if(mob.getNavigation().isIdle()) {
            boolean moving=mob.getNavigation().startMovingTo(s.commandTarget.x,s.commandTarget.y,s.commandTarget.z,1);
            s.path=moving?"MOVING":"PATH_BLOCKED";
        }
        mob.getNavigation().tick();mob.getMoveControl().tick();mob.getLookControl().tick();mob.getJumpControl().tick();
        return true;
    }
}
