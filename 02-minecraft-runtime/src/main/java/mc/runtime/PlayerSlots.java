package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.screen.slot.SlotActionType;

public final class PlayerSlots {
    public static void validate(HumanPlayer p,JsonObject args) {
        if(p.currentScreenHandler instanceof net.minecraft.screen.MerchantScreenHandler h)MerchantTrades.range(p,h);
        PlayerItems.integer(args,"slot",0,p.currentScreenHandler.slots.size()-1);
        PlayerItems.integer(args,"button",0,8);
        if(!java.util.Set.of("PICKUP","QUICK_MOVE","SWAP","THROW").contains(args.get("slot_action").getAsString()))PlayerItems.bad();
    }
    public static void click(HumanPlayer p,JsonObject args) {
        p.currentScreenHandler.onSlotClick(args.get("slot").getAsInt(),args.get("button").getAsInt(),
            SlotActionType.valueOf(args.get("slot_action").getAsString()),p);
    }
}
