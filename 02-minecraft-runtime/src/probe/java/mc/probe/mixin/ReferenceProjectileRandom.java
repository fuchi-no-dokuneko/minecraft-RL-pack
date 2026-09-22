package mc.probe.mixin;

import mc.probe.MonsterFixture;
import net.minecraft.entity.*;
import net.minecraft.entity.projectile.ProjectileEntity;
import net.minecraft.world.World;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(ProjectileEntity.class)
public abstract class ReferenceProjectileRandom extends Entity {
    protected ReferenceProjectileRandom(EntityType<?> type,World world){super(type,world);}
    @Inject(method="setOwner",at=@At("TAIL"))
    private void sameFixtureSeed(Entity owner,CallbackInfo ci) {
        var seed=MonsterFixture.referenceSeed(owner);
        if(Boolean.getBoolean("mc.probe.player_timed")&&owner instanceof net.minecraft.server.network.ServerPlayerEntity
            &&mc.runtime.RuntimeMod.active.actors.find(owner)==null)seed=new java.util.Random(11).nextLong();
        if(seed!=null)random.setSeed(seed);
    }
}
