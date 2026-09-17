package mc.runtime;

import net.minecraft.nbt.*;
import net.minecraft.entity.*;
import net.minecraft.server.network.ConnectedClientData;
import com.mojang.authlib.GameProfile;

public final class ActorCheckpoint {
    public static NbtList write(Core c) {
        var list=new NbtList();
        for(var a:c.actors.all.values()) {
            var n=new NbtCompound();n.putString("actor",a.id);n.putString("species",a.species);
            n.putInt("life",a.life);n.putInt("age",a.entity.age);n.putString("source",a.source);
            n.putLong("updates",a.entity instanceof HumanPlayer p?p.simulationUpdates:0);
            ActorTransient.write(a.entity,n);
            var entity=new NbtCompound();a.entity.writeNbt(entity);
            entity.putString("id",EntityType.getId(a.entity.getType()).toString());n.put("entity",entity);
            StateJson.put(n,"skills",a.skills);StateJson.put(n,"achievements",a.achievements);
            StateJson.put(n,"patrol",a.patrol.json(c));list.add(n);
        }
        return list;
    }
    public static void read(Core c,NbtList list) {
        for(int i=0;i<list.size();i++) {
            var n=list.getCompound(i);var data=n.getCompound("entity");String id=n.getString("actor"),species=n.getString("species");
            LivingEntity entity;
            if(species.startsWith("human_")) {
                var profile=new GameProfile(data.getUuid("UUID"),species+"_"+id.substring(0,6));
                var player=new HumanPlayer(c.server,c.server.getOverworld(),profile);
                c.server.getPlayerManager().onPlayerConnect(new LocalConnection(),player,ConnectedClientData.createDefault(profile,false));
                player.readNbt(data);player.simulationUpdates=n.getLong("updates");
                player.networkHandler.requestTeleport(player.getX(),player.getY(),player.getZ(),player.getYaw(),player.getPitch());entity=player;
            } else {
                entity=(LivingEntity)EntityType.getEntityFromNbt(data,c.server.getOverworld()).orElseThrow();
                if(entity.isAlive())c.server.getOverworld().spawnEntity(entity);
            }
            entity.age=n.getInt("age");ActorTransient.read(entity,n);
            var a=new ActorState(id,species,entity);a.life=n.getInt("life");
            a.source=n.getString("source").startsWith("EXTERNAL")?"EXTERNAL_WAIT":"BUILTIN";
            a.skills=StateJson.read(n,"skills",SkillState.class);a.skills.operation=null;a.skills.requestId="";
            a.achievements=StateJson.read(n,"achievements",AchievementJournal.class);c.actors.all.put(id,a);
        }
        for(int i=0;i<list.size();i++)PatrolCheckpoint.read(c,list.getCompound(i));
    }
}
