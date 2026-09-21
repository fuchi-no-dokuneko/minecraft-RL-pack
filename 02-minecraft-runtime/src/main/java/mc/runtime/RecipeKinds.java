package mc.runtime;

import net.minecraft.recipe.*;
import net.minecraft.screen.AbstractRecipeScreenHandler;

public final class RecipeKinds {
    public static java.util.List<? extends RecipeEntry<?>> list(RecipeManager m,AbstractRecipeScreenHandler<?,?> h) {
        return switch(h.getCategory()) {
            case CRAFTING -> m.listAllOfType(RecipeType.CRAFTING);
            case FURNACE -> m.listAllOfType(RecipeType.SMELTING);
            case BLAST_FURNACE -> m.listAllOfType(RecipeType.BLASTING);
            case SMOKER -> m.listAllOfType(RecipeType.SMOKING);
        };
    }
    public static RecipeType<?> type(AbstractRecipeScreenHandler<?,?> h) {
        return switch(h.getCategory()) {
            case CRAFTING -> RecipeType.CRAFTING;
            case FURNACE -> RecipeType.SMELTING;
            case BLAST_FURNACE -> RecipeType.BLASTING;
            case SMOKER -> RecipeType.SMOKING;
        };
    }
    public static String category(Recipe<?> recipe) {
        if(recipe instanceof CraftingRecipe r)return r.getCategory().asString();
        if(recipe instanceof AbstractCookingRecipe r)return r.getCategory().asString();
        throw new IllegalArgumentException("ACTION_UNSUPPORTED");
    }
}
