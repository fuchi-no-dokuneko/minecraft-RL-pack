package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.world.explosion.Explosion;
import net.minecraft.util.math.random.Random;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(Explosion.class)
public abstract class ExplosionRandom {
    @Shadow @Final private Random random;
    @Shadow @Final private net.minecraft.world.World world;
    @Unique private boolean mc$seeded;
    @Inject(method="collectBlocksAndDamageEntities",at=@At("HEAD"))
    private void seed(CallbackInfo ci) {
        if(mc$seeded)return;
        var c=RuntimeMod.active;var owner=((Explosion)(Object)this).getCausingEntity();
        var a=c==null?null:c.actors.find(owner);if(a==null)return;
        random.setSeed(c.randoms.get("explosion:"+a.id+":"+a.life).nextLong());
        world.random.setSeed(c.randoms.get("explosion_rays:"+a.id+":"+a.life).nextLong());mc$seeded=true;
    }
    @Inject(method="affectWorld",at=@At("HEAD"))
    private void blockEffects(boolean particles,CallbackInfo ci) {
        var c=RuntimeMod.active;var owner=((Explosion)(Object)this).getCausingEntity();
        var a=c==null?null:c.actors.find(owner);if(a==null)return;
        world.random.setSeed(c.randoms.get("explosion_blocks:"+a.id+":"+a.life).nextLong());
    }
}
