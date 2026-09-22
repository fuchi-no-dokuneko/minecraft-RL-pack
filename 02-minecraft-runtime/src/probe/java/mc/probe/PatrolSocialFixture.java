package mc.probe;

import mc.runtime.*;
import net.minecraft.entity.*;
import net.minecraft.entity.passive.VillagerEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.scoreboard.Team;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.village.VillageGossipType;
import net.minecraft.world.GameRules;
import java.util.UUID;

final class PatrolSocialFixture {
    static ActorState guard;static PlayerEntity enemy;static VillagerEntity villager;
    static PatrolReference reference;static Team team;
    static void setup(Core c,String name) {
        RuntimeProbe.reset();var w=c.server.getOverworld();
        guard=actor(c,"guard","human_s",-4.5);enemy=(PlayerEntity)actor(c,"enemy","human_r",-.5).entity;
        reference=new PatrolReference(w);reference.refreshPositionAndAngles(-4.5,64,-12.5,0,0);
        team=c.server.getScoreboard().addTeam("patrol_social");
        for(var e:new Entity[]{guard.entity,reference})c.server.getScoreboard().addScoreHolderToTeam(e.getNameForScoreboard(),team);
        w.getGameRules().get(GameRules.UNIVERSAL_ANGER).set(name.equals("universal"),c.server);
        w.getGameRules().get(GameRules.FORGIVE_DEAD_PLAYERS).set(true,c.server);
        if(name.startsWith("reputation")) {
            villager=EntityType.VILLAGER.create(w);villager.refreshPositionAndAngles(-2.5,64,-13.5,0,0);w.spawnEntity(villager);
            villager.getGossip().startGossip(enemy.getUuid(),VillageGossipType.MAJOR_NEGATIVE,name.endsWith("safe")?19:20);
        } else if(name.equals("universal")) {
            guard.entity.age=reference.age=10;guard.entity.setAttacker(enemy);reference.setAttacker(enemy);
        } else {
            int ticks=name.equals("expired")?1:600;
            guard.patrol.angerTicks=ticks;guard.patrol.angryAt=enemy.getUuid();reference.setAngerTime(ticks);reference.setAngryAt(enemy.getUuid());
            if(name.equals("expired"))enemy.refreshPositionAndAngles(25,64,-12.5,0,0);
        }
    }
    static ActorState actor(Core c,String key,String species,double x) {
        String id=UUID.nameUUIDFromBytes(("patrol_social:"+key).getBytes()).toString();
        var a=ActorFactory.create(c,id,species,x,-12.5);c.actors.all.put(id,a);return a;
    }
    static void clear(Core c) {
        if(villager!=null){villager.discard();villager=null;}
        if(team!=null){c.server.getScoreboard().removeTeam(team);team=null;}
        c.server.getOverworld().getGameRules().get(GameRules.UNIVERSAL_ANGER).set(false,c.server);
    }
}
