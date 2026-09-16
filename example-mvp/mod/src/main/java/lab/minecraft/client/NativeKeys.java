package lab.minecraft.client;

import lab.minecraft.*;
import com.google.gson.JsonObject;
import java.util.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.option.KeyBinding;
import net.minecraft.client.util.InputUtil;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import org.lwjgl.glfw.GLFW;

public final class NativeKeys {
    private static final Map<KeyBinding,JsonObject> keys=new LinkedHashMap<>();
    private static float yaw;
    private static boolean taken;
    private static void bind(String name,int code,Object q){
        var key=KeyBindingHelper.registerKeyBinding(new KeyBinding("key.minecraft_rl."+name,InputUtil.Type.KEYSYM,code,"category.minecraft_rl"));
        keys.put(key,Json.object(q));
    }
    public static void init(){
        bind("take",GLFW.GLFW_KEY_R,Map.of("kind","take","actor_id","human"));
        bind("release",GLFW.GLFW_KEY_U,Map.of("kind","release"));
        bind("attack",GLFW.GLFW_KEY_J,Map.of("kind","attack"));
        bind("shoot",GLFW.GLFW_KEY_F,Map.of("kind","shoot"));
        bind("summon",GLFW.GLFW_KEY_K,Map.of("kind","ability","ability","summon"));
        bind("aim",GLFW.GLFW_KEY_RIGHT,Map.of("kind","aim","yaw",90));
        ClientTickEvents.END_CLIENT_TICK.register(NativeKeys::tick);
    }
    private static void tick(MinecraftClient c){
        if(c.player==null||SyncState.current==null)return;
        if(taken&&c.currentScreen==null&&Math.abs(c.player.getYaw()-yaw)>1){yaw=c.player.getYaw();send(Json.object(Map.of("kind","aim","yaw",yaw)));}
    }
    public static boolean key(int code,int scan,int action){
        var c=MinecraftClient.getInstance();
        if(c.player==null||c.currentScreen!=null||SyncState.current==null)return false;
        for(var e:keys.entrySet())if(e.getKey().matchesKey(code,scan)){
            if(action==GLFW.GLFW_PRESS){
                String kind=e.getValue().get("kind").getAsString();
                if(kind.equals("take")){taken=true;yaw=c.player.getYaw();}
                if(kind.equals("release"))taken=false;send(e.getValue());
            }
            return true;
        }
        return false;
    }
    public static void send(JsonObject q){
        q=q.deepCopy();q.addProperty("request_id",UUID.randomUUID().toString());
        q.addProperty("episode_id",SyncState.current.get("episode_id").getAsString());
        ClientPlayNetworking.send(new NativeInput(q.toString()));
    }
}
