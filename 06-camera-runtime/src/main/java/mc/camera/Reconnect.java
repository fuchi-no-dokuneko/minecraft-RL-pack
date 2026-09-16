package mc.camera;

import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.screen.DisconnectedScreen;
import net.minecraft.client.gui.screen.TitleScreen;
import net.minecraft.client.gui.screen.multiplayer.ConnectScreen;
import net.minecraft.client.network.*;

public final class Reconnect {
    private static boolean connected;
    private static long nextAttempt;
    public static void tick(MinecraftClient client) {
        String address=System.getProperty("camera.server","127.0.0.1:25565");
        if(client.world!=null) {
            if(!connected)System.out.println("CAMERA_CONNECTED "+address);
            connected=true;return;
        }
        if(connected) {
            connected=false;ClientFence.pending=null;ClientFence.applied=false;ClientFence.hiddenEntity="";
            LiveView.clear();
        }
        if(!(client.currentScreen instanceof DisconnectedScreen)||System.nanoTime()<nextAttempt)return;
        nextAttempt=System.nanoTime()+5_000_000_000L;
        System.out.println("CAMERA_RECONNECT "+address);
        ConnectScreen.connect(new TitleScreen(),client,ServerAddress.parse(address),
            new ServerInfo("Render world",address,ServerInfo.ServerType.OTHER),false,null);
    }
}
