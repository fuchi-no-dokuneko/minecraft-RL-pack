package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.entity.Entity;
import net.minecraft.entity.attribute.EntityAttributes;
import java.util.*;

public final class HumanLife {
    public static boolean respawnFrame(ActorState a,JsonObject frame) {
        if(!(a.entity instanceof HumanPlayer)||frame.has("move")||frame.has("look")||!frame.has("operation"))return false;
        var op=frame.getAsJsonObject("operation");
        return op.get("action_type").getAsString().equals("player_interact")&&
            op.getAsJsonObject("args").get("operation_id").getAsString().equals("respawn");
    }
    public static void died(HumanPlayer player) {
        var c=RuntimeMod.active;if(c==null)return;
        var a=c.actors.find(player);if(a==null||!a.skills.deathId.isEmpty())return;
        a.skills.deathId=UUID.randomUUID().toString();
        c.events.emit("HUMAN_DIED",Events.fields("actor_uuid",a.id,"life_index",a.life,
            "death_id",a.skills.deathId,"entity_uuid",player.getUuidAsString()));
    }
    public static void respawn(Core c,ActorState a) {
        var old=(HumanPlayer)a.entity;
        var fresh=(HumanPlayer)c.server.getPlayerManager().respawnPlayer(old,false,Entity.RemovalReason.KILLED);
        fresh.networkHandler.player=fresh;
        for(var key:List.of(EntityAttributes.GENERIC_MAX_HEALTH,EntityAttributes.GENERIC_ATTACK_DAMAGE,EntityAttributes.GENERIC_ARMOR))
            fresh.getAttributeInstance(key).setBaseValue(old.getAttributeBaseValue(key));
        fresh.setHealth(fresh.getMaxHealth());fresh.simulationUpdates=old.simulationUpdates;
        a.entity=fresh;a.life++;a.dx=0;a.dz=0;a.jump=false;a.sprint=false;a.sneak=false;
        c.events.emit("HUMAN_RESPAWNED",Events.fields("actor_uuid",a.id,"life_index",a.life,
            "death_id",a.skills.deathId,"entity_uuid",fresh.getUuidAsString(),"request_id",a.skills.requestId));
        a.skills.deathId="";
    }
}
