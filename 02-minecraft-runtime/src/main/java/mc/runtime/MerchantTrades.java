package mc.runtime;

import com.google.gson.JsonObject;
import mc.runtime.mixin.MerchantAccess;
import net.minecraft.entity.Entity;
import net.minecraft.screen.MerchantScreenHandler;

public final class MerchantTrades {
    public static void validate(HumanPlayer p,JsonObject args) {
        if(!(p.currentScreenHandler instanceof MerchantScreenHandler h)||h.getRecipes().isEmpty())
            throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        PlayerItems.integer(args,"trade_index",0,h.getRecipes().size()-1);
        range(p,h);
    }
    public static void range(HumanPlayer p,MerchantScreenHandler h) {
        var merchant=((MerchantAccess)h).merchant();
        if(!h.canUse(p)||merchant instanceof Entity e&&(!p.canInteractWithEntity(e,0)||!p.canSee(e)))
            throw new IllegalArgumentException("OUT_OF_RANGE");
    }
    public static String select(HumanPlayer p,JsonObject args) {
        var h=(MerchantScreenHandler)p.currentScreenHandler;int index=args.get("trade_index").getAsInt();
        h.setRecipeIndex(index);h.switchTo(index);return "SUCCESS";
    }
}
