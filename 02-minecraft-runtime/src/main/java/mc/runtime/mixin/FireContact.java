package mc.runtime.mixin;

import mc.runtime.*;
import net.minecraft.block.*;
import net.minecraft.entity.*;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(AbstractFireBlock.class)
public abstract class FireContact {
    @Inject(method="onEntityCollision",at=@At("RETURN"))
    private void contact(BlockState state,World world,BlockPos pos,Entity entity,CallbackInfo ci) {
        var c=RuntimeMod.active;
        if(c!=null&&c.ready&&entity instanceof LivingEntity living&&c.actors.find(entity)!=null&&entity.getFireTicks()>0)
            FireOrigins.damage(c,living,"inFire");
    }
}
