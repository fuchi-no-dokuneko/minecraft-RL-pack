package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.util.math.random.Random;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(PlayerEntity.class)
public abstract class EnchantSeedRandom {
    @Redirect(method="applyEnchantmentCosts",at=@At(value="INVOKE",target="Lnet/minecraft/util/math/random/Random;nextInt()I"))
    private int seed(Random original) {
        var c=RuntimeMod.active;var a=c==null?null:c.actors.find((PlayerEntity)(Object)this);
        return a==null?original.nextInt():c.randoms.get("enchant_seed:"+a.id+":"+a.life).nextInt();
    }
}
