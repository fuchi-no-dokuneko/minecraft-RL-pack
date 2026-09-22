package mc.runtime;

import net.minecraft.nbt.*;
import net.minecraft.entity.player.PlayerEntity;
import java.util.*;

public final class CheckpointData {
    public static NbtCompound write(Core c) {
        var n=new NbtCompound();CheckpointConfig.write(c,n);CheckpointMetrics.write(c,n);CheckpointLedgers.write(c,n);
        n.put("actors",ActorCheckpoint.write(c));n.put("extras",CheckpointExtras.write(c));
        n.put("terrain_reset",c.terrain.write());
        n.put("terrain_schedules",c.terrain.schedules.write());
        c.terrain.events.write(n);
        n.put("scene_edits",CheckpointScene.write());StateJson.put(n,"stock",c.storage.stock.json(c));
        StateJson.put(n,"required_chunks",Readiness.chunks());return n;
    }
    public static void read(Core c,NbtCompound n) {
        var remove=new ArrayList<net.minecraft.entity.Entity>();
        c.server.getWorlds().forEach(world->world.iterateEntities().forEach(e->{
            if(!(e instanceof PlayerEntity)&&e.getCommandTags().stream().anyMatch(Set.of("mc_actor","mc_soul","tnt_projectile","mc_training_potion")::contains))remove.add(e);
        }));remove.forEach(net.minecraft.entity.Entity::discard);
        ActorCheckpoint.read(c,n.getList("actors",NbtElement.COMPOUND_TYPE));
        CheckpointExtras.read(c,n.getList("extras",NbtElement.COMPOUND_TYPE));
        CheckpointMetrics.read(c,n);CheckpointLedgers.read(c,n);
        CheckpointScene.read(c,n.getList("scene_edits",NbtElement.COMPOUND_TYPE));
        c.terrain.read(n.getList("terrain_reset",NbtElement.COMPOUND_TYPE));
        c.terrain.schedules.read(n.getList("terrain_schedules",NbtElement.COMPOUND_TYPE));
        c.terrain.events.read(n);
        c.storage.stock=Stock.read(c,StateJson.get(n,"stock").getAsJsonArray());c.storage.begin();StoragePersistence.changed(c.storage);
    }
}
