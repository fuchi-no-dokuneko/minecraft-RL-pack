package lab.minecraft;

import com.google.gson.JsonObject;
import java.util.*;

public final class Breeding {
    public static final List<JsonObject> pregnancies=new ArrayList<>();
    public static void pair(Hub h,Actor a,Actor b){
        if(a==b||!a.data.species_id.equals("humanoid")||!b.data.species_id.equals("humanoid"))throw new IllegalArgumentException("INVALID_PARENTS");
        if(!a.data.mature||!b.data.mature)throw new IllegalArgumentException("IMMATURE");
        if(a.data.resources<2||b.data.resources<2)throw new IllegalArgumentException("INSUFFICIENT_RESOURCES");
        if(h.actors().size()+pregnancies.size()>=20)throw new IllegalArgumentException("POPULATION_CAP:20");
        a.data.resources-=2;b.data.resources-=2;
        var p=Json.object(Map.of("parents",List.of(a.data.actor_id,b.data.actor_id),"due",h.tick()+10,"seed",h.seed,
            "x",a.getX(),"z",a.getZ(),"faction",a.data.faction));
        pregnancies.add(p);h.event("pregnancy",p);
    }
    public static void tick(Hub h){
        pregnancies.removeIf(p->{
            if(h.tick()<p.get("due").getAsLong())return false;
            String id="child-"+p.get("due").getAsLong()+"-"+p.getAsJsonArray("parents").get(0).getAsString();
            Actor a=Scene.spawn(h,id,"humanoid","base",20,p.get("x").getAsDouble(),p.get("z").getAsDouble()+2,p.get("faction").getAsString());
            a.data.mature=false;a.data.birth_tick=h.tick();a.data.mature_tick=h.tick()+20;
            for(var parent:p.getAsJsonArray("parents"))a.data.parents.add(parent.getAsString());
            h.event("birth",ActorSnapshot.get(a));return true;
        });
        for(var a:h.actors())if(!a.data.mature&&h.tick()>=a.data.mature_tick){a.data.mature=true;h.event("mature",ActorSnapshot.get(a));}
    }
}
