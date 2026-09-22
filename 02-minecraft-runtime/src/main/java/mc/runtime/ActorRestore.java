package mc.runtime;

import com.mojang.authlib.GameProfile;
import net.minecraft.entity.*;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.server.network.ConnectedClientData;
import net.minecraft.world.TeleportTarget;

final class ActorRestore {
    static LivingEntity entity(Core c,NbtCompound n) {
        var data=n.getCompound("entity");String species=n.getString("species"),id=n.getString("actor");
        var world=Dimensions.world(c,n.contains("dimension")?n.getString("dimension"):Dimensions.OVERWORLD);
        if(!species.startsWith("human_")) {
            var entity=(LivingEntity)EntityType.getEntityFromNbt(data,world).orElseThrow();
            world.getChunk(entity.getBlockPos());
            if(entity.isAlive())world.spawnEntity(entity);
            return entity;
        }
        var profile=new GameProfile(data.getUuid("UUID"),species+"_"+id.substring(0,6));
        var player=new HumanPlayer(c.server,world,profile);
        c.server.getPlayerManager().onPlayerConnect(new LocalConnection(),player,ConnectedClientData.createDefault(profile,false));
        player.readNbt(data);player.simulationUpdates=n.getLong("updates");
        if(player.getServerWorld()!=world)player.teleportTo(new TeleportTarget(world,player.getPos(),player.getVelocity(),
            player.getYaw(),player.getPitch(),TeleportTarget.NO_OP));
        player.networkHandler.requestTeleport(player.getX(),player.getY(),player.getZ(),player.getYaw(),player.getPitch());
        return player;
    }
}
