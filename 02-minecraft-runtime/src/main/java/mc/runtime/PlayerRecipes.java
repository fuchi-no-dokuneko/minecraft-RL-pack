package mc.runtime;

import com.google.gson.*;
import net.minecraft.recipe.*;
import net.minecraft.recipe.book.RecipeBookCategory;
import net.minecraft.screen.AbstractRecipeScreenHandler;

public final class PlayerRecipes {
    static AbstractRecipeScreenHandler<?,?> screen(HumanPlayer p) {
        if(p.currentScreenHandler instanceof AbstractRecipeScreenHandler<?,?> h&&h.getCategory()==RecipeBookCategory.CRAFTING)return h;
        throw new IllegalArgumentException("ACTION_UNSUPPORTED");
    }
    static RecipeMatcher matcher(HumanPlayer p,AbstractRecipeScreenHandler<?,?> h) {
        var m=new RecipeMatcher();p.getInventory().populateRecipeFinder(m);h.populateRecipeFinder(m);return m;
    }
    public static JsonArray read(Core c,HumanPlayer p) {
        var out=new JsonArray();
        if(!(p.currentScreenHandler instanceof AbstractRecipeScreenHandler<?,?> h)||h.getCategory()!=RecipeBookCategory.CRAFTING)return out;
        var m=matcher(p,h);
        c.server.getRecipeManager().listAllOfType(RecipeType.CRAFTING).stream()
            .filter(r->p.getRecipeBook().contains(r)&&r.value().fits(h.getCraftingWidth(),h.getCraftingHeight()))
            .sorted(java.util.Comparator.comparing(r->r.id().toString())).forEach(r->{
                var item=r.value().getResult(c.server.getRegistryManager());
                if(!item.isEmpty())out.add(Events.fields("recipe_id",r.id().toString(),"category",r.value().getCategory().asString(),"craftable",m.match(r.value(),null),"stack",ItemData.encode(c,item)));
            });
        return out;
    }
    static RecipeEntry<?> recipe(HumanPlayer p,JsonObject args) {
        var h=screen(p);var id=net.minecraft.util.Identifier.tryParse(args.get("recipe_id").getAsString());
        var r=id==null?null:p.getServer().getRecipeManager().get(id).orElse(null);
        if(r==null)throw new IllegalArgumentException("RECIPE_UNKNOWN");
        if(!p.getRecipeBook().contains(r))throw new IllegalArgumentException("RECIPE_LOCKED");
        if(r.value().getType()!=RecipeType.CRAFTING||!r.value().fits(h.getCraftingWidth(),h.getCraftingHeight()))
            throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        return r;
    }
    public static void validate(HumanPlayer p,JsonObject args) {
        var r=recipe(p,args);
        if(!args.getAsJsonPrimitive("craft_all").isBoolean())PlayerItems.bad();
        if(!matcher(p,screen(p)).match(r.value(),null))throw new IllegalArgumentException("INSUFFICIENT_RESOURCE");
        var access=(mc.runtime.mixin.RecipeInputsAccess)new InputSlotFiller<>(screen(p));
        access.inventory(p.getInventory());
        if(!access.canReturn())throw new IllegalArgumentException("NO_CAPACITY");
    }
    public static void fill(HumanPlayer p,JsonObject args) {
        screen(p).fillInputSlots(args.get("craft_all").getAsBoolean(),recipe(p,args),p);
    }
}
