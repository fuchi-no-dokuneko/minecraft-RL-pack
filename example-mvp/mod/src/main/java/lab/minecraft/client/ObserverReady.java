package lab.minecraft.client;

import java.nio.file.*;
import java.util.Map;
import lab.minecraft.Json;
import net.minecraft.client.MinecraftClient;

public final class ObserverReady {
    private static boolean written;
    public static void publish(MinecraftClient client){
        if(client.world==null||client.player==null){written=false;return;}
        if(written||SyncState.current==null)return;
        String directory=System.getProperty("rl.capture");if(directory==null)return;
        try{
            var root=Path.of(directory);Files.createDirectories(root);
            Files.writeString(root.resolve("observer-ready.json"),Json.GSON.toJson(Map.of(
                "ready",true,"pid",ProcessHandle.current().pid(),"login_uuid",client.player.getUuidAsString(),
                "episode_id",SyncState.current.get("episode_id").getAsString(),"time_ms",System.currentTimeMillis())));
            written=true;
        }catch(Exception e){throw new RuntimeException(e);}
    }
}
