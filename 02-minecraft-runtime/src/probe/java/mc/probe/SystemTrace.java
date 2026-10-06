package mc.probe;

import mc.runtime.*;
import com.google.gson.*;
import java.util.*;

public final class SystemTrace {
    static String file;static long cursor;
    public static void open(int cycle){file="system-trace-"+cycle+".jsonl";cursor=0;Trace.write(file,"",false);PathSearch.open(cycle);}
    public static void row(Core c) {
        var actors=new JsonArray();
        c.actors.all.values().stream().sorted(Comparator.comparing(a->a.id)).forEach(a->{
            var all=a.json();var row=new JsonObject();
            for(String k:List.of("actor_uuid","species","life_index","life_state","health","max_health","position","velocity","skills","inventory","food","exhaustion","simulation_updates"))
                if(all.has(k))row.add(k,all.get(k));actors.add(row);
        });
        var entities=new ArrayList<JsonObject>();int[] observers={0};
        c.server.getOverworld().iterateEntities().forEach(e->{
            if(e.isRemoved()||c.actors.find(e)!=null)return;
            if(e.getCommandTags().contains("mc_observer")){observers[0]++;return;}
            var p=e.getPos();var v=e.getVelocity();
            var row=Events.fields("type",net.minecraft.registry.Registries.ENTITY_TYPE.getId(e.getType()).toString(),
                "position",new double[]{p.x,p.y,p.z},"velocity",new double[]{v.x,v.y,v.z});
            if(e instanceof SoulOrb soul)row.addProperty("souls",soul.count);
            else if(e instanceof net.minecraft.entity.ExperienceOrbEntity xp)row.add("xp",SystemXp.read(xp));
            if(e instanceof net.minecraft.entity.ItemEntity item)row.add("item",ItemData.encode(c,item.getStack()));
            if(e instanceof TntShot shot)row.add("tnt",shot.json());
            entities.add(row);
        });
        entities.sort(Comparator.comparing(e->e.get("type").toString()+e.get("position").toString()));
        var events=new JsonArray();
        for(;;){var page=c.events.after(cursor);for(var e:page){events.add(e);cursor=e.getAsJsonObject().get("event_seq").getAsLong();}if(page.size()<100)break;}
        var row=Events.fields("tick",c.clock.tick,"actors",actors,"entities",entities,"events",events,
            "day_cycle",c.cycle.json(),"ground_souls",c.souls.groundTotal(),"deaths",Snapshot.build(c).get("deaths"));
        row.add("brains",SystemBrains.read(c));
        row.addProperty("observer_count",observers[0]);
        Trace.write(file,row+"\n",true);
    }
}
