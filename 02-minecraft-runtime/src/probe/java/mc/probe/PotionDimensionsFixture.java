package mc.probe;

import mc.runtime.*;
import net.minecraft.block.Blocks;
import net.minecraft.entity.SpawnReason;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.*;
import net.minecraft.world.World;
import java.util.*;

final class PotionDimensionsFixture {
    static ServerWorld nether;static ActorState caster,target,shadow;static String request,oldEntity;
    static void load(Core c) {
        RuntimeProbe.reset();nether=c.server.getWorld(World.NETHER);
        nether.setChunkForced(0,0,true);nether.getChunk(0,0);
    }
    static void start(Core c,String name) {
        start(c,name,10);
    }
    static void start(Core c,String name,int ticks) {
        RuntimeProbe.reset();
        for(var world:List.of(c.server.getOverworld(),nether))
            for(int x=1;x<13;x++)for(int z=1;z<13;z++)for(int y=69;y<77;y++)
                world.setBlockState(new BlockPos(x,y,z),(y==69?Blocks.STONE:Blocks.AIR).getDefaultState(),2);
        caster=actor(c,nether,"caster","witch_r",new Vec3d(4.5,70,2.5));caster.source="EXTERNAL_WAIT";
        Arrays.fill(caster.skills.potions,1);
        target=actor(c,nether,"target","zombie_r",new Vec3d(4.5,70,4.5));
        shadow=actor(c,c.server.getOverworld(),"shadow","zombie_r",new Vec3d(4.5,70,4.5));
        oldEntity=target.entity.getUuidAsString();
        if(name.startsWith("REVIVE")) {
            for(var a:List.of(target,shadow))a.entity.damage(a.entity.getWorld().getDamageSources().genericKill(),Float.MAX_VALUE);
            c.life.capture();
            if(name.endsWith("BLOCKED"))nether.setBlockState(new BlockPos(4,70,4),Blocks.STONE.getDefaultState(),2);
        }
        String kind=name.startsWith("REVIVE")?"REVIVE":name;
        double v=Math.sqrt(.5);var args=Events.fields("potion_kind",kind,
            "launch_direction",Events.fields("x",0,"y",-v,"z",v));
        request=UUID.randomUUID().toString();c.potions.validate(caster,args);c.potions.cast(caster,args,request);
        c.clock.accelerated=true;c.clock.step(mc.contracts.WorldPacket.newBuilder().setOperation("Step")
            .setBodyJson("{\"args\":{}}").setIdentity(mc.contracts.Identity.newBuilder().setRequestId(request)).build(),ticks);
    }
    static ActorState actor(Core c,ServerWorld world,String key,String kind,Vec3d p) {
        var id=UUID.nameUUIDFromBytes(("potion_dimensions:"+key).getBytes()).toString();
        var a=ActorFactory.createAt(c,world,id,kind,p,SpawnReason.COMMAND);c.actors.all.put(id,a);return a;
    }
}
