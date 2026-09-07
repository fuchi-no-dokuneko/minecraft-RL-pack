package lab.minecraft;

import java.util.*;

public final class Spawns {
    private static long serial=0;
    private static Random random=new Random(712367);
    private static final Map<String,Double> credit=new HashMap<>();
    public static void reset(long seed){random=new Random(seed);serial=0;credit.clear();SpawnRules.configs.clear();SpawnRules.effects.clear();}
    public static Actor spawn(Hub h,Actor parent,String source,double x,double z){
        int cap=SpawnRules.configs.containsKey("global")?SpawnRules.configs.get("global").get("cap").getAsInt():20;
        if(h.actors().size()>=cap)throw new IllegalArgumentException("POPULATION_CAP:"+cap);
        String id="spawn-"+(++serial);
        Actor a=Scene.spawn(h,id,"sentinel","base",20,x,z,parent==null?"red":parent.data.faction);
        a.data.parent_id=parent==null?"":parent.data.actor_id;a.data.source=source;a.data.birth_tick=h.tick();
        if(source.equals("skill"))a.data.expiry_tick=h.tick()+60;
        h.event("spawn",ActorSnapshot.get(a));return a;
    }
    public static void summon(Hub h,Actor a){
        long children=h.actors().stream().filter(x->x.data.parent_id.equals(a.data.actor_id)).count();
        if(children+2>4)throw new IllegalArgumentException("SUMMON_CAP:4");
        if(h.actors().size()+2>20)throw new IllegalArgumentException("POPULATION_CAP:20");
        for(int i=0;i<2;i++)spawn(h,a,"skill",a.getX()+random.nextInt(3)-1,a.getZ()+2+random.nextInt(3));
    }
    public static void tick(Hub h){
        SpawnRules.effects.removeIf(e->{if(e.get("expires").getAsLong()>h.tick())return false;h.event("region_effect_expired",e);return true;});
        for(var a:h.actors())if(a.data.expiry_tick>=0&&h.tick()>=a.data.expiry_tick){h.event("expired",ActorSnapshot.get(a));a.discard();}
        for(String region:List.of("west","east")){
            double value=credit.getOrDefault(region,0.)+SpawnRules.multiplier(h,region)/100;
            while(value>=1){value--;h.event("spawn_attempt",Map.of("source","scheduled","region",region));
                try{spawn(h,null,"scheduled",(region.equals("west")?0:16)+random.nextInt(5),15+random.nextInt(5));}
                catch(IllegalArgumentException e){h.event("spawn_rejected",Map.of("reason",e.getMessage()));}
            }credit.put(region,value);
        }
    }
}
