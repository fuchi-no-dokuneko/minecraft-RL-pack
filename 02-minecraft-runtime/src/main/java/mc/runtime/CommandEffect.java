package mc.runtime;

import com.google.gson.JsonArray;
import net.minecraft.entity.mob.*;
import net.minecraft.util.math.Vec3d;

public final class CommandEffect {
    public static JsonArray apply(Core c,net.minecraft.server.world.ServerWorld world,ActorState source,Vec3d p,String requestId) {
        var out=new JsonArray();double r=c.rules.number("command_radius");
        for(var a:c.actors.all.values())if(a.entity.getWorld()==world&&a.entity.isAlive()&&Species.MONSTERS.contains(a.species)&&a.entity.getPos().squaredDistanceTo(p)<=r*r) {
            a.skills.commandTarget=p;a.skills.commandUntil=c.clock.tick+c.rules.integer("command_duration_ticks");
            a.skills.commandDimension=world.getRegistryKey().getValue().toString();
            a.skills.path="MOVING";var navigation=((MobEntity)a.entity).getNavigation();
            navigation.stop();navigation.startMovingTo(p.x,p.y,p.z,0,1);
            var event=c.events.emit("COMMAND_TARGET",Events.fields("actor_uuid",a.id,"until",a.skills.commandUntil,
                "position",new double[]{p.x,p.y,p.z},"source_actor_uuid",source.id,"request_id",requestId));
            a.skills.commandEvent=event.get("event_id").getAsString();
            out.add(event);
        }
        return out;
    }
    public static boolean tick(Core c,ActorState a) {
        var s=a.skills;if(s.commandTarget==null)return false;
        var mob=(MobEntity)a.entity;
        if(c.clock.tick>=s.commandUntil||!a.entity.getWorld().getRegistryKey().getValue().toString().equals(s.commandDimension)) {
            s.commandTarget=null;s.path="EXPIRED";mob.getNavigation().stop();
            c.events.emit("COMMAND_EXPIRED",Events.fields("actor_uuid",a.id));return false;
        }
        mob.forwardSpeed=0;mob.sidewaysSpeed=0;mob.setJumping(false);
        double tolerance=c.rules.number("target_tolerance");
        if(a.entity.getPos().squaredDistanceTo(s.commandTarget)<=tolerance*tolerance) {
            s.path="ARRIVED";mob.getNavigation().stop();mob.forwardSpeed=0;mob.sidewaysSpeed=0;
            if(mob instanceof CreeperEntity creeper)((mc.runtime.mixin.CreeperBlast)creeper).blast();
            return true;
        }
        if(mob.getNavigation().isIdle()) {
            boolean moving=mob.getNavigation().startMovingTo(s.commandTarget.x,s.commandTarget.y,s.commandTarget.z,0,1);
            s.path=moving?"MOVING":"PATH_BLOCKED";
        }
        mob.getNavigation().tick();mob.getMoveControl().tick();mob.getLookControl().tick();mob.getJumpControl().tick();
        return true;
    }
}
