package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class SpawnLedger {
    final Core core;
    final Map<String,long[]> counters=new TreeMap<>();
    public SpawnLedger(Core c){core=c;}
    public void clear(){counters.clear();}
    public void record(String source,String species,String region,String code,String actor) {
        record(source,species,region,code,actor,Dimensions.OVERWORLD);
    }
    public void record(String source,String species,String region,String code,String actor,String dimension) {
        var n=counters.computeIfAbsent(source+":"+region+":"+species,k->new long[3]);
        n[0]++;n[code.equals("OK")?1:2]++;
        core.events.emit("SPAWN_ATTEMPT",Events.fields("source",source,"species",species,"region_id",region,
            "code",code,"dimension_id",dimension,"actor_uuid",actor,"attempts",n[0],"successes",n[1],"rejections",n[2]));
    }
    public JsonObject json() {
        var out=new JsonObject();counters.forEach((k,v)->out.add(k,Events.fields("attempts",v[0],"successes",v[1],"rejections",v[2])));return out;
    }
}
