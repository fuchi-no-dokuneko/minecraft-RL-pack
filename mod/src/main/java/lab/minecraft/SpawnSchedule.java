package lab.minecraft;

import java.util.*;
import java.math.BigDecimal;

public final class SpawnSchedule {
    public static void tick(Hub h){
        for(String region:List.of("west","east")){
            BigDecimal rate=BigDecimal.valueOf(SpawnPolicy.rate(region,"scheduled")).movePointLeft(2);
            BigDecimal value=Spawns.credit.getOrDefault(region,BigDecimal.ZERO).add(rate);
            String source=RegionEffects.multiplier(region)>1?"item":"scheduled";
            while(value.compareTo(BigDecimal.ONE)>=0){
                value=value.subtract(BigDecimal.ONE);
                try{Spawns.spawn(h,null,source,SpawnRegions.coordinate(region,0),SpawnRegions.coordinate(region,2));}
                catch(IllegalArgumentException e){}
            }
            Spawns.credit.put(region,value);
        }
    }
}
