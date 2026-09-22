package mc.probe;

import mc.runtime.*;
import net.minecraft.entity.*;
import net.minecraft.entity.mob.*;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.block.Blocks;
import net.minecraft.util.math.BlockPos;
import java.util.*;

public final class MonsterFixture {
    static final String[] kinds={"skeleton_r","zombie_r","witch_r","creeper_r"};
    static MobEntity mob;
    static net.minecraft.entity.passive.IronGolemEntity target;
    static boolean referenceRun;
    static String actorId;
    public static Long referenceSeed(Entity owner) {
        return referenceRun&&owner==mob?RuntimeMod.active.randoms.get("projectile:"+actorId+":1").nextLong():null;
    }
    static void setup(Core c,int index,boolean reference) {
        String kind=kinds[index/2];
        var args=Events.fields("scene","gameplay","seed",11,"actors",List.of(
            Map.of("key","matrix","species",kind,"x",.5,"z",-12.5)),"config",Map.of(
            "training_potions_enabled",false,"drop_probability",0,"day_minutes",1d/1200,
            "night_bonus",List.of(0,0,0)));
        referenceRun=false;Reset.apply(c,args);var actor=c.actors.all.values().iterator().next();actorId=actor.id;
        mob=(MobEntity)actor.entity;var w=c.server.getOverworld();
        if(reference) {
            var n=new NbtCompound();mob.writeNbt(n);n.remove("UUID");
            var type=mob.getType();mob.discard();c.actors.all.clear();
            do{mob=(MobEntity)type.create(w);}while((mob.getId()&1)!=(actor.id.hashCode()&1));
            mob.readNbt(n);mob.setHeadYaw(actor.entity.getHeadYaw());mob.bodyYaw=actor.entity.bodyYaw;
            mob.removeCommandTag("mc_actor");w.spawnEntity(mob);referenceRun=true;
        }
        c.cycle.phase="NIGHT";c.cycle.night=1;c.cycle.elapsed=6000;
        w.setTimeOfDay(18000);w.calculateAmbientDarkness();
        mob.getRandom().setSeed(11);w.random.setSeed(11);
        mob.setOnGround(true);mob.setVelocity(0,0,0);mob.age=0;
        for(int x=-3;x<=3;x++)for(int z=-16;z<=-9;z++)
            if(x==-3||x==3||z==-16||z==-9)for(int y=64;y<=67;y++)
                w.setBlockState(new BlockPos(x,y,z),Blocks.STONE.getDefaultState(),2);
        target=null;
        if(index%2==1) {
            target=new net.minecraft.entity.passive.IronGolemEntity(EntityType.IRON_GOLEM,w);
            target.setAiDisabled(true);target.setPersistent();target.refreshPositionAndAngles(.5,64,-10.5,180,0);
            w.spawnEntity(target);
        }
        Trace.write("monster-initial-"+index+"-"+reference+".json",MonsterState.read(c).toString(),false);
    }
}
