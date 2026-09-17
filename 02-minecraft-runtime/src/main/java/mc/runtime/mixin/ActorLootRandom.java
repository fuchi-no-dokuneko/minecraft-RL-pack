package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.entity.LivingEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(LivingEntity.class)
public abstract class ActorLootRandom {
    @ModifyArg(method="dropLoot",at=@At(value="INVOKE",target="Lnet/minecraft/loot/LootTable;generateLoot(Lnet/minecraft/loot/context/LootContextParameterSet;JLjava/util/function/Consumer;)V"),index=1)
    private long seed(long original) {
        var c=RuntimeMod.active;var a=c==null?null:c.actors.find((LivingEntity)(Object)this);
        if(a==null||original!=0)return original;
        long seed=c.randoms.get("native_loot:"+a.id+":"+a.life).nextLong();
        return seed==0?1:seed;
    }
}
