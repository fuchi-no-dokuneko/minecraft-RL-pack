package mc.runtime.mixin;

import net.minecraft.entity.player.PlayerInventory;
import net.minecraft.recipe.InputSlotFiller;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;
import org.spongepowered.asm.mixin.gen.Invoker;

@Mixin(InputSlotFiller.class)
public interface RecipeInputsAccess {
    @Accessor("inventory") void inventory(PlayerInventory value);
    @Invoker("canReturnInputs") boolean canReturn();
}
