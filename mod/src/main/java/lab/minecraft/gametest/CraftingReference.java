package lab.minecraft.gametest;

import net.minecraft.item.*;
import net.minecraft.recipe.RecipeType;
import net.minecraft.recipe.input.CraftingRecipeInput;
import net.minecraft.test.TestContext;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.entity.EntityType;
import java.util.*;

public final class CraftingReference {
    public static Map<String,Object> inspect(TestContext c,PlayerEntity p){
        var input=CraftingRecipeInput.create(2,2,List.of(new ItemStack(Items.IRON_INGOT),
            new ItemStack(Items.IRON_INGOT),ItemStack.EMPTY,new ItemStack(Items.STICK)));
        var recipe=c.getWorld().getRecipeManager().getFirstMatch(RecipeType.CRAFTING,input,c.getWorld()).orElseThrow();
        var result=recipe.value().craft(input,c.getWorld().getRegistryManager());
        p.getInventory().setStack(5,result);p.getInventory().setStack(6,p.getInventory().removeStack(5));
        var target=c.spawnMob(EntityType.COW,6,2,6);float health=target.getHealth();p.attack(target);
        return Map.of("recipe",recipe.id().toString(),"craft_result",result.getItem().toString(),
            "crafted_count",result.getCount(),"inventory_move",p.getInventory().getStack(5).isEmpty()&&p.getInventory().getStack(6)==result,
            "initial_cooldown_melee_damage",health-target.getHealth(),"base_melee_damage",p.getAttributeValue(net.minecraft.entity.attribute.EntityAttributes.GENERIC_ATTACK_DAMAGE));
    }
}
