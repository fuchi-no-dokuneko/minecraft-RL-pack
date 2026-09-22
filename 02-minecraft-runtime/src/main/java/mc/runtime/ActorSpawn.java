package mc.runtime;

import net.minecraft.entity.SpawnReason;
import net.minecraft.entity.mob.MobEntity;
import net.minecraft.util.math.random.Random;
import net.minecraft.world.World;

public final class ActorSpawn {
    private record Context(World world,Random random) {}
    private static final ThreadLocal<Context> current=new ThreadLocal<>();
    public static void initialize(Core c,String id,MobEntity mob,SpawnReason reason) {
        var world=(net.minecraft.server.world.ServerWorld)mob.getWorld();var previous=current.get();
        current.set(new Context(world,Random.create(c.randoms.get("actor_spawn:"+id).nextLong())));
        try{mob.initialize(world,world.getLocalDifficulty(mob.getBlockPos()),reason,null);}
        finally{if(previous==null)current.remove();else current.set(previous);}
    }
    public static Random random(World world) {
        var context=current.get();return context!=null&&context.world==world?context.random:null;
    }
}
