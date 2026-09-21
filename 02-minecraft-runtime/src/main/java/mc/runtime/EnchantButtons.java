package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.screen.EnchantmentScreenHandler;

public final class EnchantButtons {
    public static String reason(HumanPlayer p,EnchantmentScreenHandler h,int button) {
        if(!h.canUse(p))return "OUT_OF_RANGE";
        if(h.getSlot(0).getStack().isEmpty()||h.enchantmentPower[button]<=0||h.enchantmentId[button]<0)
            return "ACTION_UNSUPPORTED";
        if(h.getLapisCount()<button+1||p.experienceLevel<Math.max(button+1,h.enchantmentPower[button]))
            return "INSUFFICIENT_RESOURCE";
        return "OK";
    }
    public static void validate(HumanPlayer p,JsonObject args) {
        PlayerItems.integer(args,"button",0,2);
        if(!(p.currentScreenHandler instanceof EnchantmentScreenHandler h))
            throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        String reason=reason(p,h,args.get("button").getAsInt());
        if(!reason.equals("OK"))throw new IllegalArgumentException(reason);
    }
    public static String click(HumanPlayer p,JsonObject args) {
        return p.currentScreenHandler.onButtonClick(p,args.get("button").getAsInt())?"SUCCESS":"REJECTED";
    }
}
