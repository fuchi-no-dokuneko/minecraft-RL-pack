package mc.camera;

import net.minecraft.client.MinecraftClient;

public final class DisplaySetup {
    private static boolean applied;
    public static void tick(MinecraftClient client) {
        if(applied||client.world==null)return;
        var window=client.getWindow();
        if(!System.getProperty("camera.id","uat").equals("uat")) {
            org.lwjgl.glfw.GLFW.glfwHideWindow(window.getHandle());applied=true;return;
        }
        if(!window.isFullscreen())window.toggleFullscreen();
        client.options.getFullscreen().setValue(window.isFullscreen());
        applied=true;
    }
}
