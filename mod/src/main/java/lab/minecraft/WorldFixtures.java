package lab.minecraft;

import com.google.gson.JsonObject;
import net.minecraft.world.GameMode;
import net.minecraft.world.GameRules;
import java.util.*;

public final class WorldFixtures {
    public static Object call(Hub h,JsonObject q){
        switch(Json.str(q,"op","")){
            case "natural_window" -> {
                if(h.world().getPlayers().isEmpty())throw new IllegalArgumentException("CLIENT_REQUIRED");
                h.world().setTimeOfDay(18000);
                h.world().getGameRules().get(GameRules.DO_MOB_SPAWNING).set(true,h.server);
                for(var p:h.world().getPlayers()){
                    p.changeGameMode(GameMode.SURVIVAL);p.setInvulnerable(true);
                    p.teleport(h.world(),-28,-60,16,Set.of(),0,0);
                }
                return Map.of("players",h.world().getPlayers().size(),"time_of_day",h.world().getTimeOfDay());
            }
            default -> throw new IllegalArgumentException("UNKNOWN_FIXTURE");
        }
    }
}
