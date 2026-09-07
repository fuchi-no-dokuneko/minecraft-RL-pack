package lab.minecraft;

import java.util.*;
import java.math.BigDecimal;

public final class SpawnSchedule {
    public static void tick(Hub h){
        for(String region:List.of("west","east")){
            BigDecimal rate=BigDecimal.valueOf(SpawnRules.multiplier(h,region)).movePointLeft(2);
            BigDecimal value=Spawns.credit.getOrDefault(region,BigDecimal.ZERO).add(rate);
            String source=RegionEffects.multiplier(region)>1?"item":"scheduled";
            while(value.compareTo(BigDecimal.ONE)>=0){
                value=value.subtract(BigDecimal.ONE);h.event("spawn_attempt",Map.of("source",source,"region",region));
                try{Spawns.spawn(h,null,source,(region.equals("west")?0:16)+SpawnRandom.nextInt(5),15+SpawnRandom.nextInt(5));}
                catch(IllegalArgumentException e){h.event("spawn_rejected",Map.of("reason",e.getMessage(),"source",source,"region",region));}
            }
            Spawns.credit.put(region,value);
        }
    }
}
