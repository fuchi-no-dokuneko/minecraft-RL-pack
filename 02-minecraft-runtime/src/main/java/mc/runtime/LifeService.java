package mc.runtime;

import com.google.gson.*;
import java.util.*;
import net.minecraft.entity.attribute.EntityAttributes;

public final class LifeService {
    final Core core;
    public final Map<String,Death> deaths=new LinkedHashMap<>();
    public LifeService(Core core){this.core=core;}
    public void capture() {
        for(var a:List.copyOf(core.actors.all.values())) {
            if(!a.entity.isAlive()&&a.skills.deathId.isEmpty()&&Species.MONSTERS.contains(a.species)) {
                var d=new Death(core,a);deaths.put(d.id,d);a.skills.deathId=d.id;
                a.dx=0;a.dz=0;a.skills.operation=null;core.events.emit("DEATH",d.json());
                boolean drop=core.randoms.get("drop").nextDouble()<core.rules.number("drop_probability");
                int amount=drop?core.rules.integer("drop_count"):0;
                if(amount>0)core.souls.spawn(a.entity.getWorld(),d.position,amount,"death:"+d.id);
                core.events.emit("DROP_DECISION",Events.fields("death_id",d.id,"count",amount));
            }
        }
    }
    public String eligibility(Death d) {
        var a=core.actors.require(d.actor);
        if(!d.status.equals("DEAD"))return "ALREADY_REVIVED";
        if(!core.rules.strings("enabled_species").contains(a.species))return "SPECIES_DISABLED";
        return WorldLocations.clear(Dimensions.world(core,d.dimension),d.position,a.entity.getWidth(),a.entity.getHeight())?"OK":"BLOCKED_POSITION";
    }
    public JsonObject revive(Death d) {
        var a=core.actors.require(d.actor);String code=eligibility(d);
        if(!code.equals("OK")){SpawnRecords.record(core,"REVIVE",a.species,d.position,code,a.id);return Events.fields("death_id",d.id,"code",code);}
        var old=a.entity;
        a.entity=RevivedActor.create(core,a,d);
        a.life++;a.skills.deathId="";a.skills.refill=core.clock.tick+core.rules.ticks("refill_minutes");
        NightBonus.apply(core,a);a.entity.setHealth(a.entity.getMaxHealth());
        old.discard();
        d.status="REVIVED";d.schedule="COMPLETED";
        var result=Events.fields("code","OK","death_id",d.id,"actor_uuid",a.id,"life_index",a.life,
            "entity_uuid",a.entity.getUuidAsString(),"dimension_id",d.dimension,"equipment_restored",false);
        core.events.emit("REVIVED",result);SpawnRecords.record(core,"REVIVE",a.species,d.position,"OK",a.id);return result;
    }
}
