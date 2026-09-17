package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.entity.ai.pathing.*;
import net.minecraft.entity.mob.MobEntity;
import net.minecraft.util.math.BlockPos;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(LandPathNodeMaker.class)
public abstract class PathBorder {
    @Inject(method="getNodeType(Lnet/minecraft/entity/ai/pathing/PathContext;IIILnet/minecraft/entity/mob/MobEntity;)Lnet/minecraft/entity/ai/pathing/PathNodeType;",at=@At("HEAD"),cancellable=true)
    private void border(PathContext context,int x,int y,int z,MobEntity mob,CallbackInfoReturnable<PathNodeType> ci) {
        var c=RuntimeMod.active;
        if(c!=null&&mob.getWorld()==c.server.getOverworld()
            &&!mob.getWorld().getWorldBorder().contains(new BlockPos(x,y,z)))ci.setReturnValue(PathNodeType.BLOCKED);
    }
}
