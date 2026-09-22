package mc.probe;

import mc.runtime.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.item.*;
import net.minecraft.block.*;
import net.minecraft.block.entity.BrewingStandBlockEntity;
import net.minecraft.component.*;
import net.minecraft.component.type.PotionContentsComponent;
import net.minecraft.potion.Potions;
import net.minecraft.screen.slot.SlotActionType;

final class PlayerBrewingCase {
    static com.google.gson.JsonObject run(ServerPlayerEntity p) {
        var w=p.getServerWorld();var pos=p.getBlockPos().south();
        w.setBlockState(pos,Blocks.BREWING_STAND.getDefaultState());
        var stand=(BrewingStandBlockEntity)w.getBlockEntity(pos);
        stand.clear();
        for(int i=0;i<3;i++) {
            var bottle=Items.POTION.getDefaultStack();bottle.set(DataComponentTypes.POTION_CONTENTS,new PotionContentsComponent(Potions.WATER));
            p.getInventory().setStack(i,bottle);
        }
        p.getInventory().setStack(3,Items.BLAZE_POWDER.getDefaultStack());p.getInventory().setStack(4,Items.NETHER_WART.getDefaultStack());
        p.openHandledScreen(stand);
        for(var item:new Item[]{Items.POTION,Items.POTION,Items.POTION,Items.BLAZE_POWDER,Items.NETHER_WART}) {
            int slot=p.currentScreenHandler.slots.stream().filter(s->s.id>=5&&s.getStack().isOf(item)).findFirst().orElseThrow().id;
            PlayerItemCases.click(p,slot,0,SlotActionType.QUICK_MOVE);
        }
        // Direct native block ticks isolate container input from world-clock qualification.
        for(int i=0;i<401;i++)BrewingStandBlockEntity.tick(w,pos,w.getBlockState(pos),stand);
        for(int i=0;i<3;i++)if(!stand.getStack(i).get(DataComponentTypes.POTION_CONTENTS).matches(Potions.AWKWARD))
            throw new IllegalStateException("BREW_FAILED");
        if(!stand.getStack(3).isEmpty())throw new IllegalStateException("INGREDIENT_NOT_CONSUMED");
        PlayerItemCases.click(p,0,0,SlotActionType.QUICK_MOVE);
        return Events.fields("native_block_updates",401,"ingredient_remaining",stand.getStack(3).getCount());
    }
}
