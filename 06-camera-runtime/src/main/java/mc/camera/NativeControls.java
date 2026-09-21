package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.option.KeyBinding;
import net.minecraft.client.util.InputUtil;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import org.lwjgl.glfw.GLFW;

public final class NativeControls {
    static KeyBinding menu;
    static String lease="";
    static long sent;
    static JsonObject pending;
    public static void install() {
        if(!System.getProperty("camera.id","uat").equals("uat"))return;
        menu=KeyBindingHelper.registerKeyBinding(new KeyBinding("Actor control (F6)",InputUtil.Type.KEYSYM,GLFW.GLFW_KEY_F6,"World actors"));
        TickKeys.install();
        FreeView.install();ClientTickEvents.END_CLIENT_TICK.register(NativeControls::tick);ControlHud.install();
    }
    static void tick(MinecraftClient c) {
        InputChannel.refresh();if(c.player==null)return;
        while(menu.wasPressed())c.setScreen(new ControlScreen());
        if(FreeView.tick(c)){lease="";pending=null;TickKeys.drain();return;}
        var a=InputChannel.actor();if(a==null){lease="";pending=null;return;}
        if(c.currentScreen instanceof net.minecraft.client.gui.screen.ingame.InventoryScreen&&a.get("species").getAsString().equals("human_r"))c.setScreen(new ActorInventory());
        String current=InputChannel.state.getAsJsonObject("lease").get("actor_session_id").getAsString();
        String boundary=current+InputChannel.state.get("episode_id");
        if(!boundary.equals(lease)) {
            c.player.setYaw(a.get("yaw").getAsFloat());c.player.setPitch(a.get("pitch").getAsFloat());lease=boundary;pending=null;
        }
        ActorInventory.openContainer(c,a);
        if(StorageScreen.open(c,a)||c.currentScreen instanceof ActorInventory){TickKeys.drain();return;}
        boolean usable=c.currentScreen==null&&c.isWindowFocused();
        if(usable){var op=ControlOperations.sample(c);if(op!=null)pending=op;}
        if(c.currentScreen instanceof EconomyScreen){TickKeys.drain();return;}
        var frame=new JsonObject();frame.add("move",ControlMovement.sample(c,usable));
        var look=new JsonObject();look.addProperty("yaw",c.player.getYaw());look.addProperty("pitch",c.player.getPitch());frame.add("look",look);
        InputDiagnostics.record(c,usable,frame);
        var value=new JsonObject();value.addProperty("actor_session_id",current);
        int count=TickKeys.take(c,usable);boolean stepping=count>0;
        if(stepping)value.addProperty("step_ticks",count);
        boolean play=InputChannel.state.get("mode").getAsString().equals("PLAY");
        if(!play&&!stepping)return;
        if(play&&System.nanoTime()-sent<100000000&&pending==null)return;
        if(pending!=null&&usable)frame.add("operation",pending);
        value.add("frame",frame);InputChannel.send("input",value);pending=null;sent=System.nanoTime();
    }
}
