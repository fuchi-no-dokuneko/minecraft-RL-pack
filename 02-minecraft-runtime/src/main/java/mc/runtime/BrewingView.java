package mc.runtime;

import com.google.gson.JsonElement;
import com.google.gson.JsonNull;
import net.minecraft.screen.*;

public final class BrewingView {
    public static JsonElement read(ScreenHandler handler) {
        if(!(handler instanceof BrewingStandScreenHandler h))return JsonNull.INSTANCE;
        return Events.fields("brew_ticks",h.getBrewTime(),"fuel",h.getFuel());
    }
}
