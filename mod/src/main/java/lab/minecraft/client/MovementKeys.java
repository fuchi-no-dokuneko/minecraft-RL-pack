package lab.minecraft.client;

import lab.minecraft.Json;
import java.util.Map;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.option.KeyBinding;
import org.lwjgl.glfw.GLFW;

public final class MovementKeys {
    public static boolean event(int key,int scan,int action){
        var c=MinecraftClient.getInstance();
        if(c.player==null||c.currentScreen!=null||SyncState.current==null)return false;
        KeyBinding[] bindings={c.options.forwardKey,c.options.backKey,c.options.leftKey,c.options.rightKey,c.options.jumpKey};
        int[][] directions={{0,-1},{0,1},{-1,0},{1,0}};
        for(int i=0;i<bindings.length;i++)if(bindings[i].matchesKey(key,scan)){
            if(action==GLFW.GLFW_PRESS)NativeKeys.send(Json.object(i==4?Map.of("kind","jump"):
                Map.of("kind","move","dx",directions[i][0],"dz",directions[i][1])));
            return true;
        }
        return false;
    }
}
