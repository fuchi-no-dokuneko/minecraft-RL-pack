package lab.minecraft;

import java.util.*;
import java.math.BigDecimal;

public final class SpawnSchedule {
    public static void tick(Hub h){
        for(String region:SpawnRegions.boxes.keySet()){
            String source=RegionEffects.multiplier(region,"item")>1?"item":"scheduled";
            BigDecimal rate=BigDecimal.valueOf(SpawnPolicy.rate(region,source)).movePointLeft(2);
            BigDecimal value=Spawns.credit.getOrDefault(region,BigDecimal.ZERO).add(rate);
            while(value.compareTo(BigDecimal.ONE)>=0){
                value=value.subtract(BigDecimal.ONE);
                try{Spawns.spawn(h,null,source,SpawnRegions.coordinate(region,0),SpawnRegions.coordinate(region,2));}
                catch(IllegalArgumentException e){}
            }
            Spawns.credit.put(region,value);
        }
    }
}
