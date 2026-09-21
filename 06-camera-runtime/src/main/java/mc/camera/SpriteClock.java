package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;

public final class SpriteClock {
    public static Long tick;
    public static void apply(MinecraftClient client,JsonObject view) {
        tick=view.get("tick").getAsLong();
        try {client.getTextureManager().tick();}
        finally {tick=null;}
    }
}
