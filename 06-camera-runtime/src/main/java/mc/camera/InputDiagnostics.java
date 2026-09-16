package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import java.nio.file.*;
import org.lwjgl.glfw.GLFW;

public final class InputDiagnostics {
    static String previous="";
    public static void record(MinecraftClient c,boolean usable,JsonObject frame) {
        var d=new JsonObject();d.addProperty("usable",usable);d.addProperty("focused",c.isWindowFocused());
        d.addProperty("mouse_locked",c.mouse.isCursorLocked());
        d.addProperty("screen",c.currentScreen==null?"NONE":c.currentScreen.getClass().getSimpleName());
        d.addProperty("raw_w",GLFW.glfwGetKey(c.getWindow().getHandle(),GLFW.GLFW_KEY_W));
        d.addProperty("forward",c.options.forwardKey.isPressed());d.add("frame",frame);
        String text=d.toString();if(text.equals(previous))return;previous=text;
        try{Files.writeString(InputChannel.folder.resolve("input-local.json"),text);}
        catch(Exception e){System.err.println("INPUT_DIAGNOSTIC_FAILED "+e);}
    }
}
