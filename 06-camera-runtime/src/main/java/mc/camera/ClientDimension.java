package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;

public final class ClientDimension {
    public static String current(MinecraftClient c) {
        return c.world==null?"":c.world.getRegistryKey().getValue().toString();
    }
    public static boolean matches(MinecraftClient c,JsonObject view) {
        return view.has("dimension_id")&&current(c).equals(view.get("dimension_id").getAsString());
    }
}
