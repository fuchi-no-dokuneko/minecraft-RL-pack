package mc.runtime;

import com.google.gson.JsonObject;

public final class PlayerScreenActions {
    static boolean wake(JsonObject args){return args.get("operation_id").getAsString().equals("wake_up");}
    public static void validate(HumanPlayer p,JsonObject args) {
        if(wake(args)) {
            if(!p.isSleeping())throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        } else EnchantButtons.validate(p,args);
    }
    public static String run(HumanPlayer p,JsonObject args) {
        if(!wake(args))return EnchantButtons.click(p,args);
        p.wakeUp(false,true);return "SUCCESS";
    }
}
