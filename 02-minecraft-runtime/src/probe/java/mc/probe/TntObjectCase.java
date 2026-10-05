package mc.probe;

import mc.runtime.*;
import net.minecraft.entity.*;
import net.minecraft.item.Items;
import net.minecraft.registry.Registries;
import net.minecraft.util.Identifier;
import net.minecraft.util.math.*;
import net.minecraft.block.Blocks;
import java.util.*;

final class TntObjectCase {
    static final String[] kinds={"armor_stand","painting","item_frame","boat","minecart","item",
        "soul_stone","snowball","skeleton","zombie","witch","creeper","cow","villager"};
    static Object run(Core c,String kind,int speed) {
        Reset.apply(c,Events.fields("scene","gameplay","actors",List.of(Map.of("key","r","species","human_r","x",.5,"z",-14.5)),
            "config",Map.of("tnt_speed_blocks_per_tick",speed,"tnt_break_blocks",false,"tnt_damage_scale",0,"pickup_species",List.of())));
        var w=c.server.getOverworld();
        for(int x=-4;x<5;x++)for(int y=64;y<76;y++)for(int z=-16;z<-5;z++)
            w.setBlockState(new BlockPos(x,y,z),Blocks.AIR.getDefaultState(),2);
        Entity e=kind.equals("soul_stone")?new SoulOrb(c,w,new Vec3d(.5,68,-10.5),1):
            Registries.ENTITY_TYPE.get(Identifier.of("minecraft",kind)).create(w);
        if(e==null)throw new IllegalStateException("ENTITY_NOT_CREATED "+kind);
        if(e instanceof ItemEntity item)item.setStack(Items.PAPER.getDefaultStack());
        e.refreshPositionAndAngles(.5,68,-10.5,0,0);e.setNoGravity(true);w.spawnEntity(e);
        var center=e.getBoundingBox().getCenter();var a=c.actors.all.values().iterator().next();
        a.entity.refreshPositionAndAngles(center.x,center.y-a.entity.getStandingEyeHeight(),center.z-5,0,0);
        a.entity.setHeadYaw(0);a.entity.bodyYaw=0;
        a.entity.setStackInHand(net.minecraft.util.Hand.MAIN_HAND,mc.content.Content.TNT_CANNON.getDefaultStack());
        var wall=BlockPos.ofFloored(center.add(0,0,3));w.setBlockState(wall,Blocks.STONE.getDefaultState(),2);
        var shot=new TntShot(c,a);TntChunks.load(shot,shot.getPos(),shot.getPos());w.spawnEntity(shot);
        for(int i=0;i<10&&!shot.isRemoved();i++)shot.advance();
        var hits=new ArrayList<com.google.gson.JsonObject>();
        for(var row:c.events.after(0))if(row.getAsJsonObject().get("event_type").getAsString().equals("TNT_HIT"))hits.add(row.getAsJsonObject());
        boolean object=!(e instanceof LivingEntity)||kind.equals("armor_stand");
        if(hits.size()!=1)throw new IllegalStateException("HIT_COUNT "+kind+shot.json()+shot.getVelocity()+e.getBoundingBox());
        var hit=hits.getFirst().getAsJsonObject("payload");
        if(!hit.get("hit_kind").getAsString().equals(object?"ENTITY":"BLOCK")||
            object&&!hit.get("target").getAsString().equals(e.getUuidAsString()))throw new IllegalStateException("WRONG_TARGET "+kind+hit);
        return Events.fields("kind",kind,"speed",speed,"expected",object?"ENTITY":"BLOCK","hit",hit,"tick",c.clock.tick);
    }
}
