package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.util.Hand;

public final class PlayerHand {
    public static Hand read(JsonObject args) {
        if(!args.has("hand"))return Hand.MAIN_HAND;
        try{return Hand.valueOf(args.get("hand").getAsString());}
        catch(RuntimeException error){throw new IllegalArgumentException("CONFIG_INVALID");}
    }
}
