package lab.minecraft;

import net.minecraft.server.world.ServerWorld;
import net.minecraft.entity.Entity;
import net.minecraft.nbt.NbtCompound;
import java.math.BigDecimal;

public final class NaturalSpawns {
    public static void accept(ServerWorld world,Entity candidate){
        Hub h=Hub.active;if(h==null||world!=h.world()){world.spawnEntityAndPassengers(candidate);return;}
        String region=SpawnRegions.at(candidate.getX(),candidate.getY(),candidate.getZ());
        SpawnLedger.record(h,"natural",region,"candidate","");
        String key="natural:"+region;
        BigDecimal credit=Spawns.credit.getOrDefault(key,BigDecimal.ZERO).add(BigDecimal.valueOf(SpawnPolicy.rate(region,"natural")));
        int count=credit.intValue();Spawns.credit.put(key,credit.subtract(BigDecimal.valueOf(count)));
        if(count==0){SpawnLedger.record(h,"natural",region,"attempt","");SpawnLedger.record(h,"natural",region,"rejected","FREQUENCY_GATE");return;}
        for(int i=0;i<count;i++){
            if(SpawnPolicy.speciesConfig(region,"natural")!=null){
                try{Spawns.spawnAt(h,null,"natural",candidate.getX(),candidate.getY(),candidate.getZ());}
                catch(IllegalArgumentException ignored){}continue;
            }
            SpawnLedger.record(h,"natural",region,"attempt","");
            try{
                SpawnPolicy.check(h,region,"natural");Entity entity=candidate;
                if(i>0){entity=candidate.getType().create(world);if(entity==null)throw new IllegalArgumentException("ENTITY_CREATE_FAILED");
                    var nbt=new NbtCompound();candidate.saveNbt(nbt);nbt.remove("UUID");entity.readNbt(nbt);}
                world.spawnEntityAndPassengers(entity);SpawnLedger.record(h,"natural",region,"success","");
                h.event("natural_entity",java.util.Map.of("uuid",entity.getUuidAsString(),"type",net.minecraft.registry.Registries.ENTITY_TYPE.getId(entity.getType()).toString(),
                    "x",entity.getX(),"y",entity.getY(),"z",entity.getZ()));
            }catch(IllegalArgumentException e){SpawnLedger.record(h,"natural",region,"rejected",e.getMessage());}
        }
    }
}
