package mc.debug;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;
import net.minecraft.client.gui.screen.Screen;
import net.minecraft.client.option.KeyBinding;
import net.minecraft.client.util.InputUtil;
import org.lwjgl.glfw.GLFW;

public final class DebugMod implements ClientModInitializer {
    public void onInitializeClient() {
        if(!System.getProperty("camera.id","").equals("uat"))return;
        var toggle=bind("Camera debug toggle",GLFW.GLFW_KEY_F10);
        var page=bind("Camera debug page / Shift: actor",GLFW.GLFW_KEY_F12);
        ClientTickEvents.END_CLIENT_TICK.register(client->{
            DebugState.refresh();
            while(toggle.wasPressed())DebugState.enabled=!DebugState.enabled;
            while(page.wasPressed()){
                if(Screen.hasShiftDown())DebugState.nextActor();else DebugState.page++;
            }
        });
        HudRenderCallback.EVENT.register((draw,ticks)->DebugHud.draw(draw));
        System.out.println("CAMERA_DEBUG_LOADED: read-only HUD; no entities or game actions");
    }
    private KeyBinding bind(String title,int key) {
        return KeyBindingHelper.registerKeyBinding(new KeyBinding(title,InputUtil.Type.KEYSYM,key,"Camera debug"));
    }
}
