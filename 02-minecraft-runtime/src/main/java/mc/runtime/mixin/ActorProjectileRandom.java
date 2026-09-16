package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.entity.*;
import net.minecraft.entity.projectile.ProjectileEntity;
import net.minecraft.world.World;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(ProjectileEntity.class)
public abstract class ActorProjectileRandom extends Entity {
    @Unique private boolean mc$seeded;
    protected ActorProjectileRandom(EntityType<?> type,World world){super(type,world);}
    @Inject(method="setOwner",at=@At("TAIL"))
    private void actorRandom(Entity owner,CallbackInfo info) {
        if(mc$seeded)return;
        var c=RuntimeMod.active;var actor=c==null?null:c.actors.find(owner);
        if(actor==null)return;
        random.setSeed(c.randoms.get("projectile:"+actor.id+":"+actor.life).nextLong());
        mc$seeded=true;
    }
}
