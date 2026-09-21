package mc.runtime;

import com.google.gson.JsonObject;

public final class PlayerOperations {
    static boolean wake(JsonObject args){return args.get("operation_id").getAsString().equals("wake_up");}
    public static void validate(HumanPlayer p,JsonObject args) {
        if(args.get("operation_id").getAsString().equals("start_gliding")){PlayerFlight.validate(p);return;}
        if(args.get("operation_id").getAsString().equals("select_trade")){MerchantTrades.validate(p,args);return;}
        if(wake(args)) {
            if(!p.isSleeping())throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        } else EnchantButtons.validate(p,args);
    }
    public static String run(HumanPlayer p,JsonObject args) {
        if(args.get("operation_id").getAsString().equals("start_gliding"))return p.checkFallFlying()?"SUCCESS":"REJECTED";
        if(args.get("operation_id").getAsString().equals("select_trade"))return MerchantTrades.select(p,args);
        if(!wake(args))return EnchantButtons.click(p,args);
        p.wakeUp(false,true);return "SUCCESS";
    }
}
