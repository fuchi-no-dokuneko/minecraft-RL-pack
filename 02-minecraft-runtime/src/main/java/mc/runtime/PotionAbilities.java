package mc.runtime;

import com.google.gson.*;
import net.minecraft.util.math.Vec3d;
import java.util.*;

public final class PotionAbilities {
    public static final List<String> KINDS=List.of("COMMAND","REVIVE","SUMMON");
    final Core core;
    public PotionAbilities(Core core){this.core=core;}
    public void validate(ActorState a,JsonObject args) {
        if(!a.species.equals("witch_r"))throw new IllegalArgumentException("ACTOR_KIND_UNSUPPORTED");
        int index=KINDS.indexOf(args.get("potion_kind").getAsString());
        if(index<0)throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        if(a.skills.potions[index]<1)throw new IllegalArgumentException("INSUFFICIENT_RESOURCE");
        var v=direction(args);if(!Double.isFinite(v.lengthSquared())||Math.abs(v.lengthSquared()-1)>1e-6)
            throw new IllegalArgumentException("CONFIG_INVALID");
    }
    static Vec3d direction(JsonObject args) {
        var d=args.getAsJsonObject("launch_direction");return new Vec3d(d.get("x").getAsDouble(),d.get("y").getAsDouble(),d.get("z").getAsDouble());
    }
    public void cast(ActorState a,JsonObject args) {
        cast(a,args,a.skills.requestId);
    }
    public void cast(ActorState a,JsonObject args,String requestId) {
        String kind=args.get("potion_kind").getAsString();int index=KINDS.indexOf(kind);
        var projectile=new TrainingPotion(core,a,kind,requestId);var d=direction(args);
        projectile.setVelocity(d.x,d.y,d.z,.75f,0);
        if(!core.server.getOverworld().spawnEntity(projectile))throw new IllegalStateException("SPAWN_FAILED");
        a.skills.potions[index]--;
        core.events.emit("POTION_THROW",Events.fields("actor_uuid",a.id,"potion_kind",kind,
            "entity_uuid",projectile.getUuidAsString(),"request_id",requestId,"controller",a.source));
    }
    public void refill() {
        for(var a:core.actors.all.values())if(a.species.equals("witch_r")&&a.entity.isAlive()&&core.clock.tick>=a.skills.refill) {
            for(int i=0;i<3;i++)a.skills.potions[i]=Math.min(core.rules.integer("potion_cap"),a.skills.potions[i]+1);
            a.skills.refill+=core.rules.ticks("refill_minutes");
            core.events.emit("POTION_REFILL",Events.fields("actor_uuid",a.id,"inventory",a.skills.json().get("potions")));
        }
    }
    public void hit(ActorState owner,String kind,Vec3d p,String requestId) {
        var result=switch(kind) {
            case "COMMAND" -> CommandEffect.apply(core,owner,p,requestId);
            case "REVIVE" -> ReviveArea.apply(core,p);
            case "SUMMON" -> Summoning.apply(core,owner,p);
            default -> throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        };
        core.events.emit("POTION_HIT",Events.fields("actor_uuid",owner.id,"potion_kind",kind,
            "position",new double[]{p.x,p.y,p.z},"result",result,"request_id",requestId));
    }
}
