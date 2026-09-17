package mc.runtime.mixin;

import mc.runtime.*;
import net.minecraft.entity.projectile.FishingBobberEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.loot.LootTable;
import net.minecraft.loot.context.LootContextParameterSet;
import it.unimi.dsi.fastutil.objects.ObjectArrayList;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(FishingBobberEntity.class)
public abstract class ActorFishingRandom {
    private ActorState actor() {
        var c=RuntimeMod.active;
        return c==null?null:c.actors.find(((FishingBobberEntity)(Object)this).getPlayerOwner());
    }
    @ModifyArg(method="tick",at=@At(value="INVOKE",target="Lnet/minecraft/util/math/random/Random;setSeed(J)V"),index=0)
    private long motionSeed(long original) {
        var a=actor();
        return a==null?original:RuntimeMod.active.randoms.get("fishing_motion:"+a.id+":"+a.life).nextLong();
    }
    @Redirect(method="use",at=@At(value="INVOKE",target="Lnet/minecraft/loot/LootTable;generateLoot(Lnet/minecraft/loot/context/LootContextParameterSet;)Lit/unimi/dsi/fastutil/objects/ObjectArrayList;"))
    private ObjectArrayList<ItemStack> loot(LootTable table,LootContextParameterSet parameters) {
        var a=actor();if(a==null)return table.generateLoot(parameters);
        long seed=RuntimeMod.active.randoms.get("fishing_loot:"+a.id+":"+a.life).nextLong();
        return table.generateLoot(parameters,seed==0?1:seed);
    }
}
