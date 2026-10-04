package mc.runtime;

import net.minecraft.util.math.Vec3d;
import java.util.*;

public final class Souls {
    final Core core;
    final SoulBudget budget=new SoulBudget();
    final List<SoulOrb> ground=new ArrayList<>();
    public Souls(Core core){this.core=core;}
    public void spawn(Vec3d p,int amount,String source) {
        spawn(core.server.getOverworld(),p,amount,source);
    }
    public void spawn(net.minecraft.world.World world,Vec3d p,int amount,String source) {
        var orb=new SoulOrb(core,world,p,amount);world.spawnEntity(orb);ground.add(orb);
        core.events.emit("SOUL_SPAWN",Events.fields("soul_count",amount,"source",source,"entity_uuid",orb.getUuidAsString(),
            "dimension_id",world.getRegistryKey().getValue().toString()));
    }
    public ActorState target(SoulOrb orb) {
        return core.actors.all.values().stream().filter(v->v.entity.isAlive()&&v.entity.getWorld()==orb.getWorld()&&
            core.rules.strings("pickup_species").contains(v.species)&&v.entity.getPos().squaredDistanceTo(orb.getPos())<=100)
            .min(Comparator.comparingDouble((ActorState v)->v.entity.getPos().squaredDistanceTo(orb.getPos())).thenComparing(v->v.id)).orElse(null);
    }
    public void attract(SoulOrb orb) {
        var a=target(orb);
        if(a==null)return;
        if(a.entity.getBoundingBox().expand(.2).intersects(orb.getBoundingBox())) {
            if((long)a.skills.souls+orb.count>Integer.MAX_VALUE)return;
            a.skills.souls+=orb.count;
            core.events.emit("SOUL_PICKUP",Events.fields("actor_uuid",a.id,"amount",orb.count,"entity_uuid",orb.getUuidAsString()));
            orb.count=0;orb.discard();return;
        }
        Vec3d delta=a.entity.getPos().add(0,.3,0).subtract(orb.getPos());
        orb.addVelocity(delta.normalize().multiply(.04));
    }
    public int groundTotal(){ground.removeIf(e->e.isRemoved());return ground.stream().mapToInt(e->e.count).sum();}
    public void transfer(ActorState a,ActorState b,int amount) {
        if(amount<1||a.skills.souls<amount)throw new IllegalArgumentException("INSUFFICIENT_RESOURCE");
        if(a!=b){int result=Math.addExact(b.skills.souls,amount);a.skills.souls-=amount;b.skills.souls=result;}
        core.events.emit("SOUL_TRADE",Events.fields("from",a.id,"to",b.id,"amount",amount));
        if(a!=b)AchievementJournal.trade(core,a);
    }
}
