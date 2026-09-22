package mc.runtime;

import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.Vec3d;

public final class PotionImpact {
    static void apply(Core c,ServerWorld world,ActorState owner,String kind,Vec3d p,String request) {
        var result=switch(kind) {
            case "COMMAND" -> CommandEffect.apply(c,world,owner,p,request);
            case "REVIVE" -> ReviveArea.apply(c,world,p);
            case "SUMMON" -> Summoning.apply(c,world,owner,p);
            default -> throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        };
        c.events.emit("POTION_HIT",Events.fields("actor_uuid",owner.id,"potion_kind",kind,
            "dimension_id",world.getRegistryKey().getValue().toString(),
            "position",new double[]{p.x,p.y,p.z},"result",result,"request_id",request));
    }
}
