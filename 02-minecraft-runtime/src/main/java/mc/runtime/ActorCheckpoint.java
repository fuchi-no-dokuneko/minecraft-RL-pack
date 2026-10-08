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
            n.putString("dimension",a.entity.getWorld().getRegistryKey().getValue().toString());
            n.putLong("updates",a.entity instanceof HumanPlayer p?p.simulationUpdates:0);
            ActorTransient.write(a.entity,n);
            MobAiCheckpoint.write(a.entity,n);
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
            LivingEntity entity=ActorRestore.entity(c,n);
            entity.age=n.getInt("age");ActorTransient.read(entity,n);
            var a=new ActorState(id,species,entity);a.life=n.getInt("life");
            a.source=n.getString("source").startsWith("EXTERNAL")?"EXTERNAL_WAIT":"BUILTIN";
            a.skills=StateJson.read(n,"skills",SkillState.class);a.skills.operation=null;a.skills.requestId="";
            a.achievements=StateJson.read(n,"achievements",AchievementJournal.class);c.actors.all.put(id,a);
        }
        for(int i=0;i<list.size();i++)PatrolCheckpoint.read(c,list.getCompound(i));
        for(int i=0;i<list.size();i++) {
            var n=list.getCompound(i);MobAiCheckpoint.read(c,c.actors.require(n.getString("actor")).entity,n);
        }
    }
}
