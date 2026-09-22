package mc.probe;

import mc.runtime.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.item.*;
import net.minecraft.screen.*;
import net.minecraft.screen.slot.SlotActionType;
import net.minecraft.village.*;

final class PlayerCommerceCases {
    static com.google.gson.JsonObject run(ServerPlayerEntity p,String kind) {
        return kind.equals("enchant")?enchant(p):trade(p);
    }
    static com.google.gson.JsonObject enchant(ServerPlayerEntity p) {
        var c=RuntimeMod.active;var a=c.actors.find(p);var w=p.getServerWorld();var pos=p.getBlockPos().south();
        w.setBlockState(pos,net.minecraft.block.Blocks.ENCHANTING_TABLE.getDefaultState());
        p.getRandom().setSeed(11);if(a!=null)c.randoms.get("enchant_seed:"+a.id+":"+a.life).setSeed(11);
        p.applyEnchantmentCosts(ItemStack.EMPTY,0);p.addExperienceLevels(30);
        p.openHandledScreen(new SimpleNamedScreenHandlerFactory((id,inv,player)->
            new EnchantmentScreenHandler(id,inv,ScreenHandlerContext.create(w,pos)),net.minecraft.text.Text.literal("Reference")));
        var h=(EnchantmentScreenHandler)p.currentScreenHandler;
        h.getSlot(0).setStack(Items.IRON_SWORD.getDefaultStack());h.getSlot(1).setStack(new ItemStack(Items.LAPIS_LAZULI,3));
        if(a==null)h.onButtonClick(p,0);else PlayerItems.run(c,a,Events.fields("operation_id","screen_button","button",0));
        if(!h.getSlot(0).getStack().hasEnchantments()||p.experienceLevel!=29)throw new IllegalStateException("ENCHANT_FAILED");
        return Events.fields("lapis",h.getLapisCount());
    }
    static com.google.gson.JsonObject trade(ServerPlayerEntity p) {
        var c=RuntimeMod.active;var a=c.actors.find(p);var w=p.getServerWorld();
        var villager=net.minecraft.entity.EntityType.VILLAGER.create(w);
        villager.refreshPositionAndAngles(p.getX(),64,p.getZ()+1,0,0);villager.setAiDisabled(true);w.spawnEntity(villager);
        var offers=new TradeOfferList();offers.add(new TradeOffer(new TradedItem(Items.EMERALD,2),new ItemStack(Items.BREAD,3),2,1,0));
        villager.getOffers().clear();villager.getOffers().addAll(offers);villager.setCustomer(p);
        p.getInventory().setStack(0,new ItemStack(Items.EMERALD,6));
        p.openHandledScreen(new SimpleNamedScreenHandlerFactory((id,inv,player)->new MerchantScreenHandler(id,inv,villager),villager.getName()));
        var h=(MerchantScreenHandler)p.currentScreenHandler;
        if(a==null){h.setRecipeIndex(0);h.switchTo(0);}else PlayerItems.run(c,a,Events.fields("operation_id","select_trade","trade_index",0));
        PlayerItemCases.click(p,2,0,SlotActionType.PICKUP);
        if(offers.get(0).getUses()!=1||h.getCursorStack().getCount()!=3)throw new IllegalStateException("TRADE_FAILED");
        return Events.fields("uses",offers.get(0).getUses(),"merchant_xp",villager.getExperience());
    }
}
