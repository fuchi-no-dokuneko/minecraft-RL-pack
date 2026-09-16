package lab.minecraft;

import com.google.gson.JsonObject;

public final class Births {
    public static void create(Hub h,JsonObject p){
        double x=p.get("x").getAsDouble(),z=p.get("z").getAsDouble()+2;
        String region=SpawnRegions.at(x,-60,z);SpawnLedger.record(h,"birth",region,"attempt","");
        String id="child-"+(++Spawns.serial)+"-"+p.getAsJsonArray("parents").get(0).getAsString();
        Actor a=Scene.spawn(h,id,"humanoid","base",20,x,z,p.get("faction").getAsString());
        a.data.source="birth";a.data.mature=false;a.data.birth_tick=h.tick();
        a.data.mature_tick=h.tick()+Content.value("breeding","growth_ticks");
        a.data.lineage_seed=p.get("seed").getAsLong();a.data.training_slot=Json.str(p,"slot","");
        a.data.abilities.clear();for(var ability:p.getAsJsonArray("abilities"))a.data.abilities.add(ability.getAsString());
        for(var parent:p.getAsJsonArray("parents"))a.data.parents.add(parent.getAsString());
        h.event("birth",ActorSnapshot.get(a));SpawnLedger.record(h,"birth",region,"success","");
    }
}
