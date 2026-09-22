package mc.runtime;

import net.minecraft.nbt.*;
import net.minecraft.entity.Entity;
import net.minecraft.util.math.Vec3d;
import com.google.gson.JsonObject;

public final class CheckpointExtras {
    public static NbtList write(Core c) {
        var list=new NbtList();
        c.server.getWorlds().forEach(world->world.iterateEntities().forEach(e->{
            if(e.isRemoved())return;
            var n=new NbtCompound();
            if(e instanceof SoulOrb orb){n.putString("kind","soul");n.putInt("count",orb.count);}
            else if(e instanceof TrainingPotion p) {
                n.putString("kind","potion");n.putString("actor",p.actor.id);n.putString("potion",p.kind);n.putString("request",p.requestId);
            } else if(e instanceof TntShot t) {
                n.putString("kind","tnt");n.putString("actor",t.actorId);StateJson.put(n,"tnt",TntCheckpoint.write(t));
            } else return;
            var entity=new NbtCompound();e.writeNbt(entity);n.put("entity",entity);n.putInt("age",e.age);
            n.putString("dimension",world.getRegistryKey().getValue().toString());list.add(n);
        }));return list;
    }
    public static void read(Core c,NbtList list) {
        for(int i=0;i<list.size();i++) {
            var n=list.getCompound(i);Entity e=switch(n.getString("kind")) {
                case "soul" -> new SoulOrb(c,Dimensions.world(c,n.contains("dimension")?n.getString("dimension"):Dimensions.OVERWORLD),Vec3d.ZERO,n.getInt("count"));
                case "potion" -> new TrainingPotion(c,Dimensions.world(c,n.getString("dimension")),c.actors.require(n.getString("actor")),n.getString("potion"),n.getString("request"));
                case "tnt" -> TntCheckpoint.read(c,n.getString("actor"),StateJson.get(n,"tnt").getAsJsonObject());
                default -> throw new IllegalStateException("CHECKPOINT_ENTITY_UNSUPPORTED");
            };
            e.readNbt(n.getCompound("entity"));e.age=n.getInt("age");
            if(e instanceof TntShot shot)TntChunks.load(shot,e.getPos(),e.getPos());
            ((net.minecraft.server.world.ServerWorld)e.getWorld()).spawnEntity(e);
            if(e instanceof SoulOrb orb)c.souls.ground.add(orb);
        }
    }
}
