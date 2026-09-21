package mc.runtime;

import com.google.gson.JsonElement;
import com.google.gson.JsonNull;
import net.minecraft.screen.*;

public final class FurnaceView {
    public static JsonElement read(ScreenHandler handler) {
        if(!(handler instanceof AbstractFurnaceScreenHandler h))return JsonNull.INSTANCE;
        var p=((mc.runtime.mixin.FurnaceProperties)h).properties();
        return Events.fields("burning",h.isBurning(),"cook_progress",h.getCookProgress(),
            "fuel_progress",h.getFuelProgress(),"burn_ticks",p.get(0),"fuel_ticks",p.get(1),
            "cook_ticks",p.get(2),"total_cook_ticks",p.get(3));
    }
}
