package mc.runtime;

import com.mojang.authlib.GameProfile;
import net.minecraft.entity.*;
import net.minecraft.entity.mob.*;
import net.minecraft.server.network.ConnectedClientData;
import net.minecraft.world.GameMode;
import java.util.UUID;

public final class ActorFactory {
    public static ActorState create(Core core,String id,String species,double x,double z) {
        return createAt(core,id,species,new net.minecraft.util.math.Vec3d(x,WorldSettings.ground(core.rules),z),SpawnReason.COMMAND);
    }
    public static ActorState createAt(Core core,String id,String species,net.minecraft.util.math.Vec3d p,SpawnReason reason) {
        return createAt(core,core.server.getOverworld(),id,species,p,reason);
    }
    public static ActorState createAt(Core core,net.minecraft.server.world.ServerWorld world,String id,String species,net.minecraft.util.math.Vec3d p,SpawnReason reason) {
        LivingEntity entity;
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
        entity.refreshPositionAndAngles(p.x,p.y,p.z,180,0);
        entity.setHeadYaw(180);entity.bodyYaw=180;
        entity.getRandom().setSeed(core.seed^id.hashCode());
        if(entity instanceof MobEntity mob)ActorSpawn.initialize(core,id,mob,reason);
        entity.addCommandTag("mc_actor");
        if(entity instanceof MobEntity)world.spawnEntity(entity);
        var actor=new ActorState(id,species,entity);MonsterAttributes.apply(core,actor);
        ActorDefaults.initialize(core,actor);return actor;
    }
}
