package lab.minecraft;

import com.google.gson.JsonObject;
import net.minecraft.world.GameMode;
import net.minecraft.world.GameRules;
import java.util.*;

public final class WorldFixtures {
    public static Object call(Hub h,JsonObject q){
        switch(Json.str(q,"op","")){
            case "chunk_probe" -> {return ChunkProbe.run(h,q);}
            case "moving_probe" -> {
                int x=Json.num(q,"x",7);if(x!=7&&x!=8)throw new IllegalArgumentException("PROBE_OUT_OF_BOUNDS");
                Scene.put(h,7,-60,2,net.minecraft.block.Blocks.AIR);Scene.put(h,8,-60,2,net.minecraft.block.Blocks.AIR);
                Scene.put(h,x,-60,2,q.get("blue").getAsBoolean()?net.minecraft.block.Blocks.BLUE_CONCRETE:net.minecraft.block.Blocks.RED_CONCRETE);
                var value=BlockSnapshot.get(h,new net.minecraft.util.math.BlockPos(x,-60,2));h.event("probe_changed",value);return value;
            }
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
