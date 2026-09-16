package mc.camera;

import com.google.gson.*;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import java.nio.file.*;

public final class CameraMod implements ClientModInitializer {
    public static JsonObject pose;
    private long modified=-1;
    public void onInitializeClient() {
        var path=Path.of(System.getProperty("camera.data"),"camera.json");
        ClientTickEvents.END_CLIENT_TICK.register(client->{
            try {
                if(!Files.exists(path))return;
                long now=Files.getLastModifiedTime(path).toMillis();
                if(now==modified)return;
                var value=JsonParser.parseString(Files.readString(path)).getAsJsonObject();
                for(String key:new String[]{"x","y","z","yaw","pitch","fov"})
                    if(!Double.isFinite(value.get(key).getAsDouble()))throw new IllegalArgumentException(key);
                pose=value;modified=now;
                client.options.hudHidden=true;
                client.options.setPerspective(net.minecraft.client.option.Perspective.FIRST_PERSON);
            } catch(Exception error) { System.err.println("CAMERA_CONFIG_INVALID "+error); }
        });
    }
}
