package lab.minecraft;

import java.util.*;

public final class Spawns {
    public static long serial=0;
    public static final Map<String,java.math.BigDecimal> credit=new HashMap<>();
    public static void reset(long seed){SpawnRandom.state=seed==0?1:seed;serial=0;credit.clear();SpawnRules.configs.clear();SpawnRules.effects.clear();}
    public static Actor spawn(Hub h,Actor parent,String source,double x,double z){
        return spawnAt(h,parent,source,x,-60,z);
    }
    public static Actor spawnAt(Hub h,Actor parent,String source,double x,double y,double z){
        String region=SpawnRegions.at(x,y,z);SpawnLedger.record(h,source,region,"attempt","");
        try{
            SpawnPolicy.check(h,region,source);String species=SpawnPolicy.species(region,source);
            String id="spawn-"+(++serial);
            Actor a=Scene.spawn(h,id,species,"base",Content.health(species,"base"),x,z,parent==null?"red":parent.data.faction);
            a.setPosition(x,y,z);
            a.data.parent_id=parent==null?"":parent.data.actor_id;a.data.source=source;a.data.birth_tick=h.tick();
            if(source.equals("skill"))a.data.expiry_tick=h.tick()+Content.value("summon","lifetime_ticks");
            h.event("spawn",ActorSnapshot.get(a));SpawnLedger.record(h,source,region,"success","");return a;
        }catch(IllegalArgumentException e){SpawnLedger.record(h,source,region,"rejected",e.getMessage());throw e;}
    }
    public static void checkSummon(Hub h,Actor a){
        SpawnPolicy.check(h,SpawnRegions.at(a.getX(),a.getY(),a.getZ()),"skill");
        long children=h.actors().stream().filter(x->x.data.parent_id.equals(a.data.actor_id)).count();
        int count=Content.value("summon","count"),cap=Content.value("summon","alive_cap");
        if(children+count>cap)throw new IllegalArgumentException("SUMMON_CAP:"+cap);
        int total=SpawnRules.configs.containsKey("global")?SpawnRules.configs.get("global").get("cap").getAsInt():20;
        if(h.actors().size()+count>total)throw new IllegalArgumentException("POPULATION_CAP:"+total);
    }
    public static void summon(Hub h,Actor a){
        checkSummon(h,a);
        for(int i=0;i<Content.value("summon","count");i++)spawn(h,a,"skill",a.getX()+SpawnRandom.nextInt(3)-1,a.getZ()+2+SpawnRandom.nextInt(3));
    }
    public static void tick(Hub h){
        SpawnRules.effects.removeIf(e->{if(e.get("expires").getAsLong()>h.tick())return false;h.event("region_effect_expired",e);return true;});
        for(var a:h.actors())if(a.data.expiry_tick>=0&&h.tick()>=a.data.expiry_tick){h.event("expired",ActorSnapshot.get(a));a.discard();}
        SpawnSchedule.tick(h);
    }
}
