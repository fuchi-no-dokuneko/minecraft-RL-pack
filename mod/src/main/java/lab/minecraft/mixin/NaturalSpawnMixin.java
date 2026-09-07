package lab.minecraft.mixin;

import lab.minecraft.NaturalSpawns;
import net.minecraft.world.SpawnHelper;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.entity.Entity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(SpawnHelper.class)
public abstract class NaturalSpawnMixin {
    @Redirect(method="spawnEntitiesInChunk(Lnet/minecraft/entity/SpawnGroup;Lnet/minecraft/server/world/ServerWorld;Lnet/minecraft/world/chunk/Chunk;Lnet/minecraft/util/math/BlockPos;Lnet/minecraft/world/SpawnHelper$Checker;Lnet/minecraft/world/SpawnHelper$Runner;)V",at=@At(value="INVOKE",
      target="Lnet/minecraft/server/world/ServerWorld;spawnEntityAndPassengers(Lnet/minecraft/entity/Entity;)V"))
    private static void managedNaturalSpawn(ServerWorld world,Entity entity){NaturalSpawns.accept(world,entity);}
}
