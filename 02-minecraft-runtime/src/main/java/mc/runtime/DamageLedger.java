package mc.runtime;

import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.damage.DamageSource;
import com.google.gson.*;
import java.util.*;

public final class DamageLedger {
    final Core core;
    public final List<JsonObject> entries=new ArrayList<>();
    public DamageLedger(Core core){this.core=core;}
    public void record(LivingEntity victim,DamageSource source,float before,float absorption) {
        float hp=Math.max(0,before-victim.getHealth()),shield=Math.max(0,absorption-victim.getAbsorptionAmount());
        if(hp==0&&shield==0)return;
        var target=core.actors.find(victim);if(target==null)return;
        var actor=core.actors.find(source.getAttacker());var p=victim.getPos();
        var data=Events.fields("actor_uuid",target.id,"life_index",target.life,"damage",hp,
            "absorption_delta",shield,"instant_death",before>0&&victim.getHealth()<=0,
            "source_actor_uuid",actor==null?null:actor.id,"damage_type",source.getName(),
            "position",new double[]{p.x,p.y,p.z});
        if(source.getSource() instanceof TntShot shot) {
            data.add("weapon_snapshot",shot.weapon.deepCopy());data.addProperty("request_id",shot.requestId);
        }
        entries.add(core.events.emit("DAMAGE",data));
    }
    public JsonObject json() {
        double total=entries.stream().mapToDouble(e->e.getAsJsonObject("payload").get("damage").getAsDouble()).sum();
        return Events.fields("event_count",entries.size(),"total_damage",total,"weapon_snapshot_coverage","PENDING");
    }
}
