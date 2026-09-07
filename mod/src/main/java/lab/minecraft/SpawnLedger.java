package lab.minecraft;

import java.util.*;

public final class SpawnLedger {
    public static final Map<String,Map<String,Long>> totals=new TreeMap<>();
    public static void record(Hub h,String source,String region,String result,String reason){
        var counts=totals.computeIfAbsent(source,k->new TreeMap<>());counts.merge(result,1L,Long::sum);
        if(!reason.isEmpty())counts.merge("reason:"+reason,1L,Long::sum);
        h.event("spawn_"+result,Map.of("source",source,"region",region,"reason",reason));
    }
}
