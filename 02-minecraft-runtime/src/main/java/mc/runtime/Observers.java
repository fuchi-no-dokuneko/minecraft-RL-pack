package mc.runtime;

import net.fabricmc.fabric.api.networking.v1.ServerPlayConnectionEvents;
import net.minecraft.world.GameMode;
import net.minecraft.world.GameRules;

public final class Observers {
    public static void install() {
        ServerPlayConnectionEvents.JOIN.register((handler,sender,server)->{
            if(handler.player.getGameProfile().getName().equals("Observer")) {
                handler.player.changeGameMode(GameMode.SPECTATOR);
                handler.player.addCommandTag("mc_observer");
                handler.player.requestTeleport(.5,85,-14.5);
                server.getOverworld().getGameRules().get(GameRules.SPECTATORS_GENERATE_CHUNKS).set(false,server);
            }
        });
    }
}
