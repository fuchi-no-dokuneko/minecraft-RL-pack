package mc.runtime;

import java.util.*;
import net.minecraft.entity.*;
import net.minecraft.util.math.*;
import net.minecraft.world.Heightmap;

public final class NaturalSpawns {
    public static void attempt(Core c,SpawnRegion r,String species) {
        String code="OK",id=null;
        if(!c.rules.strings("enabled_species").contains(species))code="SPECIES_DISABLED";
        else if(c.spawns.remaining(species,r)==0)code="CAP_REACHED";
        else {
            var rng=c.randoms.get("natural:"+r.id()+":"+species);var b=r.bounds();var w=c.server.getOverworld();
            int x=b.xmin()+rng.nextInt(b.xmax()-b.xmin()),z=b.zmin()+rng.nextInt(b.zmax()-b.zmin());
            if(!w.isChunkLoaded(ChunkPos.toLong(Math.floorDiv(x,16),Math.floorDiv(z,16))))code="CHUNK_UNAVAILABLE";
            else {
                int y=w.getTopY(Heightmap.Type.MOTION_BLOCKING_NO_LEAVES,x,z);var p=new Vec3d(x+.5,y,z+.5);
                if(!r.equals(c.spawns.owner(p)))code="REGION_PRIORITY";
                else if(!Locations.legal(c,p))code="NO_SPAWN_SPACE";
                else if(!SpawnRestriction.canSpawn(type(species),w,SpawnReason.NATURAL,BlockPos.ofFloored(p),net.minecraft.util.math.random.Random.create(rng.nextLong())))code="VANILLA_SPAWN_CONDITION";
                else {
                    id=new UUID(rng.nextLong(),rng.nextLong()).toString();
                    var a=ActorFactory.createAt(c,id,species,p,SpawnReason.NATURAL);c.actors.all.put(id,a);NightBonus.apply(c,a);
                    c.events.emit("SPAWN",Events.fields("actor_uuid",id,"species",species,"source","NATURAL","region_id",r.id(),"seed",c.seed,"position",new double[]{p.x,p.y,p.z}));
                }
            }
        }
        c.spawns.ledger.record("NATURAL",species,r.id(),code,id);
    }
    public static EntityType<?> type(String species) {
        return switch(species){case "skeleton_r"->EntityType.SKELETON;case "zombie_r"->EntityType.ZOMBIE;
            case "witch_r"->EntityType.WITCH;case "creeper_r"->EntityType.CREEPER;default->throw new IllegalArgumentException("CONFIG_INVALID");};
    }
}
