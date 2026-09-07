package lab.minecraft;

import com.google.gson.JsonObject;
import java.util.*;

public final class Breeding {
    public static final List<JsonObject> pregnancies=new ArrayList<>();
    public static void validate(Hub h,Actor a,Actor b){
        if(h.birthSlots==0)throw new IllegalArgumentException("TRAINING_SLOT_CAP:1");
        if(a==b||!a.data.species_id.equals("humanoid")||!b.data.species_id.equals("humanoid"))throw new IllegalArgumentException("INVALID_PARENTS");
        if(!a.data.mature||!b.data.mature)throw new IllegalArgumentException("IMMATURE");
        int cost=Content.value("breeding","resource_cost"),cap=Content.value("breeding","population_cap");
        if(a.data.resources<cost||b.data.resources<cost)throw new IllegalArgumentException("INSUFFICIENT_RESOURCES");
        if(h.actors().size()+pregnancies.size()>=cap)throw new IllegalArgumentException("POPULATION_CAP:"+cap);
        for(var p:pregnancies)for(var id:p.getAsJsonArray("parents"))
            if(id.getAsString().equals(a.data.actor_id)||id.getAsString().equals(b.data.actor_id))throw new IllegalArgumentException("ALREADY_PREGNANT");
    }
    public static void pair(Hub h,Actor a,Actor b){
        validate(h,a,b);int cost=Content.value("breeding","resource_cost");
        a.data.resources-=cost;b.data.resources-=cost;
        var inherited=new ArrayList<>(a.data.abilities);inherited.retainAll(b.data.abilities);
        var p=Json.object(Map.of("parents",List.of(a.data.actor_id,b.data.actor_id),"due",h.tick()+Content.value("breeding","gestation_ticks"),"seed",h.seed,
            "abilities",inherited,
            "x",a.getX(),"z",a.getZ(),"faction",a.data.faction));
        p.addProperty("slot",h.birthSlots>0?"reserved":"");if(h.birthSlots>0)h.birthSlots--;
        pregnancies.add(p);h.event("pregnancy",p);
    }
    public static void tick(Hub h){
        pregnancies.removeIf(p->{
            if(h.tick()<p.get("due").getAsLong())return false;
            String id="child-"+(++Spawns.serial)+"-"+p.getAsJsonArray("parents").get(0).getAsString();
            Actor a=Scene.spawn(h,id,"humanoid","base",20,p.get("x").getAsDouble(),p.get("z").getAsDouble()+2,p.get("faction").getAsString());
            a.data.mature=false;a.data.birth_tick=h.tick();a.data.mature_tick=h.tick()+Content.value("breeding","growth_ticks");
            a.data.lineage_seed=p.get("seed").getAsLong();a.data.training_slot=Json.str(p,"slot","");
            a.data.abilities.clear();for(var ability:p.getAsJsonArray("abilities"))a.data.abilities.add(ability.getAsString());
            for(var parent:p.getAsJsonArray("parents"))a.data.parents.add(parent.getAsString());
            h.event("birth",ActorSnapshot.get(a));return true;
        });
        for(var a:h.actors())if(!a.data.mature&&h.tick()>=a.data.mature_tick){a.data.mature=true;h.event("mature",ActorSnapshot.get(a));}
    }
}
