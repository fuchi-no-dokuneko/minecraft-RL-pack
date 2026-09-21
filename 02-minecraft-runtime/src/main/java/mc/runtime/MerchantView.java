package mc.runtime;

import com.google.gson.*;
import mc.runtime.mixin.MerchantAccess;
import net.minecraft.entity.Entity;
import net.minecraft.item.ItemStack;
import net.minecraft.screen.*;

public final class MerchantView {
    static JsonElement item(Core c,ItemStack stack){return stack.isEmpty()?JsonNull.INSTANCE:ItemData.encode(c,stack);}
    public static JsonObject read(Core c,ScreenHandler handler) {
        if(!(handler instanceof MerchantScreenHandler h))return null;
        var offers=new JsonArray();int index=0;
        for(var offer:h.getRecipes())offers.add(Events.fields("trade_index",index++,
            "buy",item(c,offer.getDisplayedFirstBuyItem()),"buy_second",item(c,offer.getDisplayedSecondBuyItem()),
            "sell",item(c,offer.getSellItem()),"uses",offer.getUses(),"max_uses",offer.getMaxUses(),
            "disabled",offer.isDisabled(),"merchant_xp",offer.getMerchantExperience()));
        var merchant=((MerchantAccess)h).merchant();
        int level=merchant instanceof net.minecraft.entity.passive.VillagerEntity v?v.getVillagerData().getLevel():0;
        return Events.fields("entity_uuid",merchant instanceof Entity e?e.getUuidAsString():null,
            "offers",offers,"experience",merchant.getExperience(),"level",level,
            "leveled",merchant.isLeveledMerchant(),"can_refresh",merchant.canRefreshTrades());
    }
}
