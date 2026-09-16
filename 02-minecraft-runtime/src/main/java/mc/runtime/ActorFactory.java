package mc.runtime;

import com.mojang.authlib.GameProfile;
import net.minecraft.entity.*;
import net.minecraft.entity.mob.*;
import net.minecraft.server.network.ConnectedClientData;
import net.minecraft.world.GameMode;
import java.util.UUID;

public final class ActorFactory {
    public static ActorState create(Core core,String id,String species,double x,double z) {
        var world=core.server.getOverworld();LivingEntity entity;
        if(species.startsWith("human_")) {
            var profile=new GameProfile(UUID.randomUUID(),species+"_"+id.substring(0,6));
            var player=new HumanPlayer(core.server,world,profile);
            core.server.getPlayerManager().onPlayerConnect(new LocalConnection(),player,
                ConnectedClientData.createDefault(profile,false));
            player.changeGameMode(GameMode.SURVIVAL);player.getInventory().clear();
            entity=player;
        } else {
            entity=switch(species) {
                case "witch_r" -> new WitchEntity(EntityType.WITCH,world);
                case "skeleton_r" -> new SkeletonEntity(EntityType.SKELETON,world);
                case "zombie_r" -> new ZombieEntity(EntityType.ZOMBIE,world);
                case "creeper_r" -> new CreeperEntity(EntityType.CREEPER,world);
                default -> throw new IllegalArgumentException("ACTOR_KIND_UNSUPPORTED");
            };
            ((MobEntity)entity).setPersistent();
        }
        entity.refreshPositionAndAngles(x,64,z,180,0);
        entity.setHeadYaw(180);entity.bodyYaw=180;
        entity.getRandom().setSeed(core.seed^id.hashCode());
        if(entity instanceof MobEntity mob)mob.initialize(world,world.getLocalDifficulty(entity.getBlockPos()),SpawnReason.COMMAND,null);
        entity.addCommandTag("mc_actor");
        if(entity instanceof MobEntity)world.spawnEntity(entity);
        return new ActorState(id,species,entity);
    }
}
