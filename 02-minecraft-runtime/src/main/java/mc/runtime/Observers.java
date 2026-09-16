package mc.runtime;

import net.fabricmc.fabric.api.networking.v1.ServerPlayConnectionEvents;
import net.minecraft.world.GameMode;
import net.minecraft.world.GameRules;

public final class Observers {
    public static void install() {
        ServerPlayConnectionEvents.JOIN.register((handler,sender,server)->{
            String name=handler.player.getGameProfile().getName();
            if(name.equals("Observer")||name.equals("Render_train")) {
                handler.player.changeGameMode(GameMode.SPECTATOR);
                handler.player.addCommandTag("mc_observer");
                handler.player.requestTeleport(.5,85,-14.5);
                server.getOverworld().getGameRules().get(GameRules.SPECTATORS_GENERATE_CHUNKS).set(false,server);
            }
        });
    }
}
