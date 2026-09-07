package lab.minecraft;

import com.google.gson.JsonObject;
import net.minecraft.block.*;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.util.math.BlockPos;
import java.util.UUID;

public final class Scene {
    public static void init(Hub h,JsonObject config){
        h.ticks.mode("FROZEN");h.actions.clear();
        for(var a:h.actors())a.discard();
        h.events.clear();h.deaths.clear();h.episode=UUID.randomUUID().toString();
        h.seed=config.has("seed")?config.get("seed").getAsLong():712367;
        Spawns.reset(h.seed);Breeding.pregnancies.clear();
        for(int x=-1;x<=1;x++)for(int z=-1;z<=1;z++)h.world().setChunkForced(x,z,true);
        for(int x=-8;x<24;x++)for(int z=-8;z<24;z++){
            put(h,x,-61,z,Blocks.GRASS_BLOCK);
            for(int y=-60;y<-53;y++)put(h,x,y,z,Blocks.AIR);
        }
        house(h,-5,-5);house(h,10,-5);
        for(int x=-8;x<24;x++)for(int z=3;z<6;z++)put(h,x,-61,z,Blocks.STONE);
        put(h,0,-60,9,Blocks.REDSTONE_LAMP);
        put(h,1,-60,9,Blocks.LEVER);
        spawn(h,"monster","sentinel","base",20,0,1,"red");
        spawn(h,"advanced","sentinel","enhanced",40,4,1,"red");
        spawn(h,"human","humanoid","base",20,0,6,"blue");
        h.event("scene_ready",config);
    }
    static void house(Hub h,int ox,int oz){
        for(int x=0;x<6;x++)for(int z=0;z<6;z++)for(int y=0;y<5;y++){
            if(x==0||x==5||z==0||z==5||y==4)put(h,ox+x,-60+y,oz+z,Blocks.OAK_PLANKS);
        }
        put(h,ox+2,-60,oz+5,Blocks.AIR);put(h,ox+2,-59,oz+5,Blocks.AIR);
        put(h,ox+1,-59,oz+5,Blocks.GLASS);put(h,ox+1,-60,oz+1,Blocks.CHEST);
    }
    public static void put(Hub h,int x,int y,int z,Block b){h.world().setBlockState(new BlockPos(x,y,z),b.getDefaultState(),3);}
    public static Actor spawn(Hub h,String id,String species,String variant,int health,double x,double z,String faction){
        Actor a=Registry.ACTOR.create(h.world());
        a.data.actor_id=id;a.data.species_id=species;a.data.variant_id=variant;a.data.faction=faction;
        a.refreshPositionAndAngles(x,-60,z,0,0);
        a.getAttributeInstance(EntityAttributes.GENERIC_MAX_HEALTH).setBaseValue(health);
        a.setHealth(health);h.world().spawnEntity(a);return a;
    }
}
