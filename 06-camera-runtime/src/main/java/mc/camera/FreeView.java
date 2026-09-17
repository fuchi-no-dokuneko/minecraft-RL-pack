package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.option.KeyBinding;
import net.minecraft.client.util.InputUtil;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import org.lwjgl.glfw.GLFW;

public final class FreeView {
    public static boolean active;
    static KeyBinding toggle;
    static JsonObject pose,restore;
    static String episode="",first="",last="";
    public static void install() {
        toggle=KeyBindingHelper.registerKeyBinding(new KeyBinding("Free camera (F8)",InputUtil.Type.KEYSYM,GLFW.GLFW_KEY_F8,"World actors"));
    }
    public static boolean tick(MinecraftClient c) {
        if(!InputChannel.state.has("episode_id")||InputChannel.state.get("episode_id").isJsonNull()) {
            active=false;while(toggle.wasPressed()){}return false;
        }
        String current=InputChannel.state.get("world_uuid")+":"+InputChannel.state.get("incarnation")+":"+InputChannel.state.get("episode_id");
        while(toggle.wasPressed()) {
            if(active){active=false;send(restore);continue;}
            if(LiveView.latest==null||CameraMod.pose==null)continue;
            restore=LiveView.latest.getAsJsonObject("camera").deepCopy();pose=CameraMod.pose.deepCopy();
            c.player.setYaw(pose.get("yaw").getAsFloat());c.player.setPitch(pose.get("pitch").getAsFloat());
            episode=current;active=true;last=pose.toString();
            first=send(camera());
            if(InputChannel.active()&&InputChannel.state.get("mode").getAsString().equals("PLAY")) {
                var v=new JsonObject();v.add("actor_session_id",InputChannel.state.getAsJsonObject("lease").get("actor_session_id"));
                v.add("frame",new JsonObject());InputChannel.send("input",v);
            }
        }
        if(!active)return false;
        if(!episode.equals(current)){active=false;return false;}
        if(InputChannel.state.has("camera_receipt")) {
            var r=InputChannel.state.getAsJsonObject("camera_receipt");
            if(r.has("input_id")&&r.get("input_id").getAsString().compareTo(first)>=0&&!r.get("code").getAsString().equals("OK")){active=false;return false;}
        }
        if(c.currentScreen==null&&c.isWindowFocused()&&ClientFence.pending==null) {
            FreeMotion.update(c,pose);String next=pose.toString();
            if(!next.equals(last)){send(camera());last=next;}
        }
        return true;
    }
    static JsonObject camera() {
        var v=restore.deepCopy();v.addProperty("mode","free");v.remove("actor_uuid");v.add("pose",pose.deepCopy());return v;
    }
    static String send(JsonObject camera) {
        var v=new JsonObject();v.add("camera",camera.deepCopy());return InputChannel.send("camera",v);
    }
}
