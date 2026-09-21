package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;

public final class ViewEpoch {
    private static String key="";
    static JsonObject reset=new JsonObject();
    public static void clear(){key="";reset=new JsonObject();}
    public static void apply(MinecraftClient client,JsonObject view) {
        String next=view.get("world_uuid")+":"+view.get("incarnation")+":"+view.get("episode_id")+":"+view.get("dimension_id");
        if(next.equals(key))return;
        key=next;HumanAppearance.clear();reset=new JsonObject();
        reset.add("episode_id",view.get("episode_id"));
        reset.addProperty("before",client.particleManager.getDebugString());
        client.particleManager.setWorld(client.world);
        reset.addProperty("after",client.particleManager.getDebugString());
    }
}
