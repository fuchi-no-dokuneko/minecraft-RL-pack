package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.block.AbstractBlock;
import net.minecraft.item.ItemStack;
import net.minecraft.loot.LootTable;
import net.minecraft.loot.context.LootContextParameterSet;
import it.unimi.dsi.fastutil.objects.ObjectArrayList;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(AbstractBlock.class)
public abstract class BlockLootRandom {
    @Redirect(method="getDroppedStacks",at=@At(value="INVOKE",target="Lnet/minecraft/loot/LootTable;generateLoot(Lnet/minecraft/loot/context/LootContextParameterSet;)Lit/unimi/dsi/fastutil/objects/ObjectArrayList;"))
    private ObjectArrayList<ItemStack> generate(LootTable table,LootContextParameterSet parameters) {
        var c=RuntimeMod.active;
        if(c==null||parameters.getWorld()!=c.server.getOverworld())return table.generateLoot(parameters);
        long seed=c.randoms.get("block_loot").nextLong();
        return table.generateLoot(parameters,seed==0?1:seed);
    }
}
