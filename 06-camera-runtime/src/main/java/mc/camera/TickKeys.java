package mc.camera;

import net.minecraft.client.MinecraftClient;
import net.minecraft.client.option.KeyBinding;
import net.minecraft.client.util.InputUtil;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import org.lwjgl.glfw.GLFW;

public final class TickKeys {
    static KeyBinding one,ten;
    public static void install() {
        one=bind("Step world (F7)",GLFW.GLFW_KEY_F7);
        ten=bind("Step ten ticks (F9)",GLFW.GLFW_KEY_F9);
    }
    static KeyBinding bind(String name,int key) {
        return KeyBindingHelper.registerKeyBinding(new KeyBinding(name,InputUtil.Type.KEYSYM,key,"World actors"));
    }
    public static void drain(){while(one.wasPressed()){}while(ten.wasPressed()){}}
    public static int take(MinecraftClient c,boolean usable) {
        int count=0;while(one.wasPressed())count=c.options.sneakKey.isPressed()?10:1;
        while(ten.wasPressed())count=10;return usable?count:0;
    }
    public static boolean screen(int key,boolean shift,InventoryActions actions) {
        if(key!=GLFW.GLFW_KEY_F7&&key!=GLFW.GLFW_KEY_F9)return false;
        actions.send(key==GLFW.GLFW_KEY_F9||shift?10:1);return true;
    }
}
