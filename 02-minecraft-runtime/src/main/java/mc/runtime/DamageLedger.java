package mc.runtime;

import net.minecraft.entity.LivingEntity;
import com.google.gson.*;
import java.util.*;

public final class DamageLedger {
    final Core core;
    public final List<JsonObject> entries=new ArrayList<>();
    public DamageLedger(Core core){this.core=core;}
    public void record(LivingEntity victim,DamageSample before) {
        double hp=Math.max(0,(double)before.health()-victim.getHealth());
        double shield=Math.max(0,(double)before.absorption()-victim.getAbsorptionAmount());
        if(before.data()==null||hp==0&&shield==0)return;
        var target=core.actors.find(victim);if(target==null)return;
        var data=before.data();
        data.addProperty("actor_uuid",target.id);data.addProperty("life_index",target.life);
        data.addProperty("damage",hp);data.addProperty("absorption_delta",shield);
        data.addProperty("health_before",(double)before.health());data.addProperty("health_after",(double)victim.getHealth());
        data.addProperty("instant_death",before.health()>0&&victim.getHealth()<=0);
        entries.add(core.events.emit("DAMAGE",data));
    }
    public JsonObject json() {
        double total=entries.stream().mapToDouble(e->e.getAsJsonObject("payload").get("damage").getAsDouble()).sum();
        boolean complete=entries.stream().allMatch(e->e.getAsJsonObject("payload").get("weapon_snapshot_coverage").getAsString().equals("COMPLETE"));
        return Events.fields("event_count",entries.size(),"total_damage",total,"weapon_snapshot_coverage",complete?"COMPLETE":"PENDING",
            "last_event_seq",entries.isEmpty()?0:entries.getLast().get("event_seq").getAsLong());
    }
}
