package mc.runtime;

import com.google.gson.*;
import java.util.*;
import java.math.BigDecimal;
import net.minecraft.util.math.Vec3d;

public final class SpawnManager {
    final Core core;
    List<SpawnRegion> regions=List.of();
    final Map<String,BigDecimal> credit=new HashMap<>();
    public final SpawnLedger ledger;
    public final SpawnEffects effects;
    public SpawnManager(Core c){core=c;ledger=new SpawnLedger(c);effects=new SpawnEffects(c);}
    public void reload(){regions=SpawnRegion.read(core.rules);}
    public void reset(){reload();credit.clear();ledger.clear();effects.entries.clear();}
    public SpawnRegion require(String id){return regions.stream().filter(r->r.id().equals(id)).findFirst().orElseThrow(()->new IllegalArgumentException("REGION_UNKNOWN"));}
    public SpawnRegion owner(Vec3d p){return regions.stream().filter(r->r.bounds().contains(p.x,p.y,p.z)).findFirst().orElse(null);}
    public long alive(String species,SpawnRegion r) {
        return core.actors.all.values().stream().filter(a->a.species.equals(species)&&a.entity.isAlive()&&
            (r==null||Dimensions.overworld(a.entity)&&r.equals(owner(a.entity.getPos())))).count();
    }
    public long remaining(String species,SpawnRegion r) {
        long cap=(long)SpawnRules.number(core.rules.data.getAsJsonObject("world_cap"),species,0);
        return Math.max(0,Math.min(cap-alive(species,null),r.cap(species)-alive(species,r)));
    }
    public BigDecimal rate(SpawnRegion r,String s) {
        return BigDecimal.valueOf(SpawnRules.rate(core.rules.data,s)).multiply(BigDecimal.valueOf(r.multiplier(s)))
            .multiply(BigDecimal.valueOf(effects.multiplier(r.id())));
    }
    public void tick() {
        effects.expire();var minute=BigDecimal.valueOf(1200);
        for(var r:regions)for(String s:new TreeSet<>(Species.MONSTERS)) {
            String key=r.id()+":"+s;var value=credit.getOrDefault(key,BigDecimal.ZERO).add(rate(r,s));
            int attempts=value.divideToIntegralValue(minute).intValueExact();
            credit.put(key,value.remainder(minute));
            for(int i=0;i<attempts;i++)NaturalSpawns.attempt(core,r,s);
        }
    }
    public JsonObject json(){return SpawnView.read(this);}
}
