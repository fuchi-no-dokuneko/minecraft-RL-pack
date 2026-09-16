package mc.camera;

import net.minecraft.client.MinecraftClient;

public final class DisplaySetup {
    private static boolean applied;
    public static void tick(MinecraftClient client) {
        if(applied||client.world==null||!System.getProperty("camera.id","uat").equals("uat"))return;
        var window=client.getWindow();
        if(!window.isFullscreen())window.toggleFullscreen();
        client.options.getFullscreen().setValue(window.isFullscreen());
        applied=true;
    }
}
