package mc.runtime;

import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.mob.WitchEntity;
import net.minecraft.util.math.Vec3d;

public final class BuiltinPotions {
    static boolean eligible(Core c,net.minecraft.server.world.ServerWorld world,String kind,Vec3d p) {
        return switch(kind) {
            case "COMMAND"->c.actors.all.values().stream().anyMatch(a->a.entity.getWorld()==world&&a.entity.isAlive()&&
                Species.MONSTERS.contains(a.species)&&a.entity.getPos().squaredDistanceTo(p)<=Math.pow(c.rules.number("command_radius"),2));
            case "REVIVE"->c.life.deaths.values().stream().anyMatch(d->world.getRegistryKey().getValue().toString().equals(d.dimension)&&d.status.equals("DEAD")&&
                d.position.squaredDistanceTo(p)<=Math.pow(c.rules.number("revive_radius"),2)&&c.life.eligibility(d).equals("OK"));
            default->!SummonWeights.pool(c).isEmpty()&&
                WorldLocations.nearby(world,p,c.rules.number("summon_radius")).size()>=c.rules.integer("summon_z");
        };
    }
    public static void attack(Core c,ActorState actor,LivingEntity target) {
        var witch=(WitchEntity)actor.entity;
        if(!actor.source.equals("BUILTIN")||witch.isDrinking()||!target.isAlive())return;
        var p=target.getPos();String chosen=null;
        for(int i=0;i<PotionAbilities.KINDS.size();i++) {
            String kind=PotionAbilities.KINDS.get(i);
            if(actor.skills.potions[i]>0&&eligible(c,(net.minecraft.server.world.ServerWorld)witch.getWorld(),kind,p)){chosen=kind;break;}
        }
        if(chosen==null)return;
        var velocity=target.getVelocity();double x=p.x+velocity.x-witch.getX(),z=p.z+velocity.z-witch.getZ();
        var direction=new Vec3d(x,target.getEyeY()-1.1-witch.getY()+Math.sqrt(x*x+z*z)*.2,z).normalize();
        var args=Events.fields("potion_kind",chosen,"launch_direction",Events.fields("x",direction.x,"y",direction.y,"z",direction.z));
        c.potions.validate(actor,args);c.potions.cast(actor,args,"");
        var tracked=c.actors.find(target);
        c.events.emit("BUILTIN_POTION_DECISION",Events.fields("actor_uuid",actor.id,"potion_kind",chosen,
            "target_actor_uuid",tracked==null?null:tracked.id,"target_entity_uuid",target.getUuidAsString(),
            "intended_position",new double[]{p.x,p.y,p.z}));
    }
}
