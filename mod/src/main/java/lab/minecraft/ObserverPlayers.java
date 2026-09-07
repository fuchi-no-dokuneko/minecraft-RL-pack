package lab.minecraft;

import net.fabricmc.fabric.api.networking.v1.ServerPlayConnectionEvents;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.world.GameMode;
import java.util.Set;

public final class ObserverPlayers {
    public static void init(){
        ServerPlayConnectionEvents.JOIN.register((handler,sender,server)->{
            if(Hub.active!=null)position(Hub.active,handler.player);
        });
        ServerPlayConnectionEvents.DISCONNECT.register((handler,server)->{
            if(Hub.active!=null)NativeControl.disconnect(Hub.active,handler.player);
        });
    }
    public static void prepare(Hub h){for(var p:h.world().getPlayers())position(h,p);}
    private static void position(Hub h,ServerPlayerEntity p){
        p.changeGameMode(GameMode.SPECTATOR);p.setInvulnerable(true);
        p.teleport(h.world(),7,-40,7,Set.of(),0,0);
    }
}
